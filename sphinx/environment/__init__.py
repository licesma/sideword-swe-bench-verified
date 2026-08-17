
import os
import pickle
import warnings
from collections import defaultdict
from copy import copy
from os import path
from typing import Any, Callable, Dict, Generator, Iterator, List, Set, Tuple, Union, cast

from docutils import nodes
from docutils.nodes import Node

from sphinx import addnodes
from sphinx.config import Config
from sphinx.deprecation import RemovedInSphinx40Warning
from sphinx.domains import Domain
from sphinx.environment.adapters.toctree import TocTree
from sphinx.errors import BuildEnvironmentError, DocumentError, ExtensionError, SphinxError
from sphinx.events import EventManager
from sphinx.locale import __
from sphinx.project import Project
from sphinx.transforms import SphinxTransformer
from sphinx.util import DownloadFiles, FilenameUniqDict, logging
from sphinx.util.docutils import LoggingReporter
from sphinx.util.i18n import CatalogRepository, docname_to_domain
from sphinx.util.nodes import is_translatable

if False:
    from sphinx.application import Sphinx
    from sphinx.builders import Builder


logger = logging.getLogger(__name__)

default_settings = {
    'embed_stylesheet': False,
    'cloak_email_addresses': True,
    'pep_base_url': 'https://www.python.org/dev/peps/',
    'pep_references': None,
    'rfc_base_url': 'https://tools.ietf.org/html/',
    'rfc_references': None,
    'input_encoding': 'utf-8-sig',
    'doctitle_xform': False,
    'sectsubtitle_xform': False,
    'halt_level': 5,
    'file_insertion_enabled': True,
    'smartquotes_locales': [],
}  # type: Dict[str, Any]

ENV_VERSION = 56

CONFIG_OK = 1
CONFIG_NEW = 2
CONFIG_CHANGED = 3
CONFIG_EXTENSIONS_CHANGED = 4

CONFIG_CHANGED_REASON = {
    CONFIG_NEW: __('new config'),
    CONFIG_CHANGED: __('config changed'),
    CONFIG_EXTENSIONS_CHANGED: __('extensions changed'),
}


versioning_conditions = {
    'none': False,
    'text': is_translatable,
}  # type: Dict[str, Union[bool, Callable]]


class BuildEnvironment:

    domains = None  # type: Dict[str, Domain]


    def __init__(self, app: "Sphinx" = None):
        self.app = None                  # type: Sphinx
        self.doctreedir = None           # type: str
        self.srcdir = None               # type: str
        self.config = None               # type: Config
        self.config_status = None        # type: int
        self.config_status_extra = None  # type: str
        self.events = None               # type: EventManager
        self.project = None              # type: Project
        self.version = None              # type: Dict[str, str]

        self.versioning_condition = None  # type: Union[bool, Callable]
        self.versioning_compare = None  # type: bool

        self.domains = {}

        self.settings = default_settings.copy()
        self.settings['env'] = self


        self.all_docs = {}          # type: Dict[str, float]
        self.dependencies = defaultdict(set)    # type: Dict[str, Set[str]]
        self.included = defaultdict(set)        # type: Dict[str, Set[str]]
        self.reread_always = set()  # type: Set[str]

        self.metadata = defaultdict(dict)       # type: Dict[str, Dict[str, Any]]

        self.titles = {}            # type: Dict[str, nodes.title]
        self.longtitles = {}        # type: Dict[str, nodes.title]
        self.tocs = {}              # type: Dict[str, nodes.bullet_list]
        self.toc_num_entries = {}   # type: Dict[str, int]

        self.toc_secnumbers = {}    # type: Dict[str, Dict[str, Tuple[int, ...]]]
        self.toc_fignumbers = {}    # type: Dict[str, Dict[str, Dict[str, Tuple[int, ...]]]]

        self.toctree_includes = {}  # type: Dict[str, List[str]]
        self.files_to_rebuild = {}  # type: Dict[str, Set[str]]
        self.glob_toctrees = set()  # type: Set[str]
        self.numbered_toctrees = set()  # type: Set[str]

        self.domaindata = {}        # type: Dict[str, Dict]

        self.images = FilenameUniqDict()    # type: FilenameUniqDict
        self.dlfiles = DownloadFiles()      # type: DownloadFiles

        self.original_image_uri = {}  # type: Dict[str, str]

        self.temp_data = {}         # type: Dict[str, Any]
        self.ref_context = {}       # type: Dict[str, Any]

        if app:
            self.setup(app)

    def __getstate__(self) -> Dict:
        __dict__ = self.__dict__.copy()
        __dict__.update(app=None, domains={}, events=None)
        return __dict__

    def __setstate__(self, state: Dict) -> None:
        self.__dict__.update(state)

    def setup(self, app: "Sphinx") -> None:
        if self.version and self.version != app.registry.get_envversion(app):
            raise BuildEnvironmentError(__('build environment version not current'))
        elif self.srcdir and self.srcdir != app.srcdir:
            raise BuildEnvironmentError(__('source directory has changed'))

        if self.project:
            app.project.restore(self.project)

        self.app = app
        self.doctreedir = app.doctreedir
        self.events = app.events
        self.srcdir = app.srcdir
        self.project = app.project
        self.version = app.registry.get_envversion(app)

        self.domains = {}
        for domain in app.registry.create_domains(self):
            self.domains[domain.name] = domain

        for domain in self.domains.values():
            domain.setup()

        self._update_config(app.config)

        self._update_settings(app.config)

    def _update_config(self, config: Config) -> None:
        self.config_status = CONFIG_OK
        self.config_status_extra = ''
        if self.config is None:
            self.config_status = CONFIG_NEW
        elif self.config.extensions != config.extensions:
            self.config_status = CONFIG_EXTENSIONS_CHANGED
            extensions = sorted(
                set(self.config.extensions) ^ set(config.extensions))
            if len(extensions) == 1:
                extension = extensions[0]
            else:
                extension = '%d' % (len(extensions),)
            self.config_status_extra = ' (%r)' % (extension,)
        else:
            for item in config.filter('env'):
                if self.config[item.name] != item.value:
                    self.config_status = CONFIG_CHANGED
                    self.config_status_extra = ' (%r)' % (item.name,)
                    break

        self.config = config

    def _update_settings(self, config: Config) -> None:
        self.settings['input_encoding'] = config.source_encoding
        self.settings['trim_footnote_reference_space'] = config.trim_footnote_reference_space
        self.settings['language_code'] = config.language or 'en'

        self.settings.setdefault('smart_quotes', True)

    def set_versioning_method(self, method: Union[str, Callable], compare: bool) -> None:
        condition = None  # type: Union[bool, Callable]
        if callable(method):
            condition = method
        else:
            if method not in versioning_conditions:
                raise ValueError('invalid versioning method: %r' % method)
            condition = versioning_conditions[method]

        if self.versioning_condition not in (None, condition):
            raise SphinxError(__('This environment is incompatible with the '
                                 'selected builder, please choose another '
                                 'doctree directory.'))
        self.versioning_condition = condition
        self.versioning_compare = compare

    def clear_doc(self, docname: str) -> None:
        if docname in self.all_docs:
            self.all_docs.pop(docname, None)
            self.included.pop(docname, None)
            self.reread_always.discard(docname)

        for domain in self.domains.values():
            domain.clear_doc(docname)

    def merge_info_from(self, docnames: List[str], other: "BuildEnvironment",
                        app: "Sphinx") -> None:
        docnames = set(docnames)  # type: ignore
        for docname in docnames:
            self.all_docs[docname] = other.all_docs[docname]
            self.included[docname] = other.included[docname]
            if docname in other.reread_always:
                self.reread_always.add(docname)

        for domainname, domain in self.domains.items():
            domain.merge_domaindata(docnames, other.domaindata[domainname])
        self.events.emit('env-merge-info', self, docnames, other)

    def path2doc(self, filename: str) -> str:
        return self.project.path2doc(filename)

    def doc2path(self, docname: str, base: Union[bool, str] = True, suffix: str = None) -> str:
        if suffix:
            warnings.warn('The suffix argument for doc2path() is deprecated.',
                          RemovedInSphinx40Warning, stacklevel=2)
        if base not in (True, False, None):
            warnings.warn('The string style base argument for doc2path() is deprecated.',
                          RemovedInSphinx40Warning, stacklevel=2)

        pathname = self.project.doc2path(docname, base is True)
        if suffix:
            filename, _ = path.splitext(pathname)
            pathname = filename + suffix
        if base and base is not True:
            pathname = path.join(base, pathname)  # type: ignore
        return pathname

    def relfn2path(self, filename: str, docname: str = None) -> Tuple[str, str]:
        if filename.startswith('/') or filename.startswith(os.sep):
            rel_fn = filename[1:]
        else:
            docdir = path.dirname(self.doc2path(docname or self.docname,
                                                base=None))
            rel_fn = path.join(docdir, filename)
        return rel_fn, path.abspath(path.join(self.srcdir, rel_fn))

    @property
    def found_docs(self) -> Set[str]:
        return self.project.docnames

    def find_files(self, config: Config, builder: "Builder") -> None:
        try:
            exclude_paths = (self.config.exclude_patterns +
                             self.config.templates_path +
                             builder.get_asset_paths())
            self.project.discover(exclude_paths)

            if builder.use_message_catalog:
                repo = CatalogRepository(self.srcdir, self.config.locale_dirs,
                                         self.config.language, self.config.source_encoding)
                mo_paths = {c.domain: c.mo_path for c in repo.catalogs}
                for docname in self.found_docs:
                    domain = docname_to_domain(docname, self.config.gettext_compact)
                    if domain in mo_paths:
                        self.dependencies[docname].add(mo_paths[domain])
        except OSError as exc:
            raise DocumentError(__('Failed to scan documents in %s: %r') %
                                (self.srcdir, exc)) from exc

    def get_outdated_files(self, config_changed: bool) -> Tuple[Set[str], Set[str], Set[str]]:
        removed = set(self.all_docs) - self.found_docs

        added = set()  # type: Set[str]
        changed = set()  # type: Set[str]

        if config_changed:
            added = self.found_docs
        else:
            for docname in self.found_docs:
                if docname not in self.all_docs:
                    added.add(docname)
                    continue
                filename = path.join(self.doctreedir, docname + '.doctree')
                if not path.isfile(filename):
                    changed.add(docname)
                    continue
                if docname in self.reread_always:
                    changed.add(docname)
                    continue
                mtime = self.all_docs[docname]
                newmtime = path.getmtime(self.doc2path(docname))
                if newmtime > mtime:
                    changed.add(docname)
                    continue
                for dep in self.dependencies[docname]:
                    try:
                        deppath = path.join(self.srcdir, dep)
                        if not path.isfile(deppath):
                            changed.add(docname)
                            break
                        depmtime = path.getmtime(deppath)
                        if depmtime > mtime:
                            changed.add(docname)
                            break
                    except OSError:
                        changed.add(docname)
                        break

        return added, changed, removed

    def check_dependents(self, app: "Sphinx", already: Set[str]) -> Generator[str, None, None]:
        to_rewrite = []  # type: List[str]
        for docnames in self.events.emit('env-get-updated', self):
            to_rewrite.extend(docnames)
        for docname in set(to_rewrite):
            if docname not in already:
                yield docname


    def prepare_settings(self, docname: str) -> None:
        self.temp_data['docname'] = docname
        self.temp_data['default_role'] = self.config.default_role
        self.temp_data['default_domain'] = \
            self.domains.get(self.config.primary_domain)


    @property
    def docname(self) -> str:
        return self.temp_data['docname']

    def new_serialno(self, category: str = '') -> int:
        key = category + 'serialno'
        cur = self.temp_data.get(key, 0)
        self.temp_data[key] = cur + 1
        return cur

    def note_dependency(self, filename: str) -> None:
        self.dependencies[self.docname].add(filename)

    def note_included(self, filename: str) -> None:
        self.included[self.docname].add(self.path2doc(filename))

    def note_reread(self) -> None:
        self.reread_always.add(self.docname)

    def get_domain(self, domainname: str) -> Domain:
        try:
            return self.domains[domainname]
        except KeyError as exc:
            raise ExtensionError(__('Domain %r is not registered') % domainname) from exc


    def get_doctree(self, docname: str) -> nodes.document:
        filename = path.join(self.doctreedir, docname + '.doctree')
        with open(filename, 'rb') as f:
            doctree = pickle.load(f)
        doctree.settings.env = self
        doctree.reporter = LoggingReporter(self.doc2path(docname))
        return doctree

    def get_and_resolve_doctree(self, docname: str, builder: "Builder",
                                doctree: nodes.document = None, prune_toctrees: bool = True,
                                includehidden: bool = False) -> nodes.document:
        if doctree is None:
            doctree = self.get_doctree(docname)

        self.apply_post_transforms(doctree, docname)

        for toctreenode in doctree.traverse(addnodes.toctree):
            result = TocTree(self).resolve(docname, builder, toctreenode,
                                           prune=prune_toctrees,
                                           includehidden=includehidden)
            if result is None:
                toctreenode.replace_self([])
            else:
                toctreenode.replace_self(result)

        return doctree

    def resolve_toctree(self, docname: str, builder: "Builder", toctree: addnodes.toctree,
                        prune: bool = True, maxdepth: int = 0, titles_only: bool = False,
                        collapse: bool = False, includehidden: bool = False) -> Node:
        return TocTree(self).resolve(docname, builder, toctree, prune,
                                     maxdepth, titles_only, collapse,
                                     includehidden)

    def resolve_references(self, doctree: nodes.document, fromdocname: str,
                           builder: "Builder") -> None:
        self.apply_post_transforms(doctree, fromdocname)

    def apply_post_transforms(self, doctree: nodes.document, docname: str) -> None:
        try:
            backup = copy(self.temp_data)
            self.temp_data['docname'] = docname

            transformer = SphinxTransformer(doctree)
            transformer.set_environment(self)
            transformer.add_transforms(self.app.registry.get_post_transforms())
            transformer.apply_transforms()
        finally:
            self.temp_data = backup

        self.events.emit('doctree-resolved', doctree, docname)

    def collect_relations(self) -> Dict[str, List[str]]:
        traversed = set()

        def traverse_toctree(parent: str, docname: str) -> Iterator[Tuple[str, str]]:
            if parent == docname:
                logger.warning(__('self referenced toctree found. Ignored.'),
                               location=docname, type='toc',
                               subtype='circular')
                return

            yield parent, docname
            traversed.add(docname)

            for child in (self.toctree_includes.get(docname) or []):
                for subparent, subdocname in traverse_toctree(docname, child):
                    if subdocname not in traversed:
                        yield subparent, subdocname
                        traversed.add(subdocname)

        relations = {}
        docnames = traverse_toctree(None, self.config.master_doc)
        prevdoc = None
        parent, docname = next(docnames)
        for nextparent, nextdoc in docnames:
            relations[docname] = [parent, prevdoc, nextdoc]
            prevdoc = docname
            docname = nextdoc
            parent = nextparent

        relations[docname] = [parent, prevdoc, None]

        return relations

    def check_consistency(self) -> None:
        included = set().union(*self.included.values())  # type: ignore
        for docname in sorted(self.all_docs):
            if docname not in self.files_to_rebuild:
                if docname == self.config.master_doc:
                    continue
                if docname in included:
                    continue
                if 'orphan' in self.metadata[docname]:
                    continue
                logger.warning(__('document isn\'t included in any toctree'),
                               location=docname)

        for domain in self.domains.values():
            domain.check_consistency()
        self.events.emit('env-check-consistency', self)

    @property
    def indexentries(self) -> Dict[str, List[Tuple[str, str, str, str, str]]]:
        warnings.warn('env.indexentries() is deprecated. Please use IndexDomain instead.',
                      RemovedInSphinx40Warning, stacklevel=2)
        from sphinx.domains.index import IndexDomain
        domain = cast(IndexDomain, self.get_domain('index'))
        return domain.entries

    @indexentries.setter
    def indexentries(self, entries: Dict[str, List[Tuple[str, str, str, str, str]]]) -> None:
        warnings.warn('env.indexentries() is deprecated. Please use IndexDomain instead.',
                      RemovedInSphinx40Warning, stacklevel=2)
        from sphinx.domains.index import IndexDomain
        domain = cast(IndexDomain, self.get_domain('index'))
        domain.data['entries'] = entries
