---
style: plain
---

## <module> {doc}

    sphinx.environment
    ~~~~~~~~~~~~~~~~~~

    Global creation environment.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#if:False/import:sphinx.application {lead}
For type annotation

## ENV_VERSION {lead}
This is increased every time an environment attribute is added
or changed to properly invalidate pickle files.

## CONFIG_OK {lead}
config status

## BuildEnvironment {doc}

    The environment in which the ReST files are translated.
    Stores an inventory of cross-file targets and provides doctree
    transformations to resolve links to them.
    

## BuildEnvironment.__init__ {lead}
--------- ENVIRONMENT INITIALIZATION -------------------------------------

## BuildEnvironment.versioning_condition {lead}
the method of doctree versioning; see set_versioning_method

## BuildEnvironment.__init__#assign:self.domains {lead}
all the registered domains, set by the application

## BuildEnvironment.settings {lead}
the docutils settings for building

## BuildEnvironment.all_docs {lead}
All "docnames" here are /-separated and relative and exclude
the source suffix.

## BuildEnvironment.all_docs {post}
docname -> mtime at the time of reading
contains all read docnames

## BuildEnvironment.dependencies#arg:set {post}
docname -> set of dependent file
names, relative to documentation root

## BuildEnvironment.included#arg:set {post}
docname -> set of included file
docnames included from other documents

## BuildEnvironment.reread_always {post}
docnames to re-read unconditionally on
next build

## BuildEnvironment.metadata {lead}
File metadata

## BuildEnvironment.metadata#arg:dict {post}
docname -> dict of metadata items

## BuildEnvironment.titles {lead}
TOC inventory

## BuildEnvironment.titles {post}
docname -> title node

## BuildEnvironment.longtitles {post}
docname -> title node; only different if
set differently with title directive

## BuildEnvironment.tocs {post}
docname -> table of contents nodetree

## BuildEnvironment.toc_num_entries {post}
docname -> number of real entries

## BuildEnvironment.toc_secnumbers {lead}
used to determine when to show the TOC
in a sidebar (don't show if it's only one item)

## BuildEnvironment.toc_secnumbers {post}
docname -> dict of sectionid -> number

## BuildEnvironment.toc_fignumbers {post}
docname -> dict of figtype ->
dict of figureid -> number

## BuildEnvironment.toctree_includes {post}
docname -> list of toctree includefiles

## BuildEnvironment.files_to_rebuild {post}
docname -> set of files
(containing its TOCs) to rebuild too

## BuildEnvironment.glob_toctrees {post}
docnames that have :glob: toctrees

## BuildEnvironment.numbered_toctrees {post}
docnames that have :numbered: toctrees

## BuildEnvironment.domaindata {lead}
domain-specific inventories, here to be pickled

## BuildEnvironment.domaindata {post}
domainname -> domain-specific dict

## BuildEnvironment.images {lead}
these map absolute path -> (docnames, unique filename)

## BuildEnvironment.dlfiles {post}
filename -> (set of docnames, destination)

## BuildEnvironment.original_image_uri {lead}
the original URI for images

## BuildEnvironment.temp_data {lead}
temporary data storage while reading a document

## BuildEnvironment.ref_context {lead}
context for cross-references (e.g. current module or class)
this is similar to temp_data, but will for example be copied to
attributes of "any" cross references

## BuildEnvironment.__init__#if:app {lead}
set up environment

## BuildEnvironment.__getstate__ {doc}
Obtains serializable data for pickling.

## BuildEnvironment.__getstate__#call:__dict__.update/arg:app {trail}
clear unpickable attributes

## BuildEnvironment.setup {doc}
Set up BuildEnvironment object.

## BuildEnvironment.setup#assign:self.domains {lead}
initialize domains

## BuildEnvironment.setup#for:domain in self.domains.values() {lead}
setup domains (must do after all initialization)

## BuildEnvironment.setup#call:self._update_config {lead}
initialize config

## BuildEnvironment.setup#call:self._update_settings {lead}
initialie settings

## BuildEnvironment._update_config {doc}
Update configurations by new one.

## BuildEnvironment._update_config#if:self.config is None/else/for:item in config.filter('env') {lead}
check if a config value was changed that affects how
doctrees are read

## BuildEnvironment._update_settings {doc}
Update settings by new config.

## BuildEnvironment._update_settings#call:self.settings.setdefault {lead}
Allow to disable by 3rd party extension (workaround)

## BuildEnvironment.set_versioning_method {doc}
This sets the doctree versioning method for this environment.

        Versioning methods are a builder property; only builders with the same
        versioning method can share the same doctree directory.  Therefore, we
        raise an exception if the user tries to use an environment with an
        incompatible versioning method.
        

## BuildEnvironment.clear_doc {doc}
Remove all traces of a source file in the inventory.

## BuildEnvironment.merge_info_from {doc}
Merge global information gathered about *docnames* while reading them
        from the *other* environment.

        This possibly comes from a parallel build process.
        

## BuildEnvironment.path2doc {doc}
Return the docname for the filename if the file is document.

        *filename* should be absolute or relative to the source directory.
        

## BuildEnvironment.doc2path {doc}
Return the filename for the document name.

        If *base* is True, return absolute path under self.srcdir.
        If *base* is None, return relative path to self.srcdir.
        If *base* is a path string, return absolute path under that.
        If *suffix* is not None, add it instead of config.source_suffix.
        

## BuildEnvironment.relfn2path {doc}
Return paths to a file referenced from a document, relative to
        documentation root and absolute.

        In the input "filename", absolute filenames are taken as relative to the
        source dir, while relative filenames are relative to the dir of the
        containing document.
        

## BuildEnvironment.relfn2path#return {lead}
the path.abspath() might seem redundant, but otherwise artifacts
such as ".." will remain in the path

## BuildEnvironment.found_docs {doc}
contains all existing docnames.

## BuildEnvironment.find_files {doc}
Find all source files in the source dir and put them in
        self.found_docs.
        

## BuildEnvironment.find_files#try/if:builder.use_message_catalog {lead}
Current implementation is applying translated messages in the reading
phase.Therefore, in order to apply the updated message catalog, it is
necessary to re-process from the reading phase. Here, if dependency
is set for the doc source and the mo file, it is processed again from
the reading phase when mo is updated. In the future, we would like to
move i18n process into the writing phase, and remove these lines.

## BuildEnvironment.find_files#try/if:builder.use_message_catalog/assign:repo {lead}
add catalog mo file dependency

## BuildEnvironment.get_outdated_files {doc}
Return (added, changed, removed) sets.

## BuildEnvironment.get_outdated_files#assign:removed {lead}
clear all files no longer present

## BuildEnvironment.get_outdated_files#if:config_changed/assign:added {lead}
config values affect e.g. substitutions

## BuildEnvironment.get_outdated_files#if:config_changed/else/for:docname in self.found_docs/assign:filename {lead}
if the doctree file is not there, rebuild

## BuildEnvironment.get_outdated_files#if:config_changed/else/for:docname in self.found_docs/if:docname in self.reread_always {lead}
check the "reread always" list

## BuildEnvironment.get_outdated_files#if:config_changed/else/for:docname in self.found_docs/assign:mtime {lead}
check the mtime of the document

## BuildEnvironment.get_outdated_files#if:config_changed/else/for:docname in self.found_docs/for:dep in self.dependencies[docname] {lead}
finally, check the mtime of dependencies

## BuildEnvironment.get_outdated_files#if:config_changed/else/for:docname in self.found_docs/for:dep in self.dependencies[docname]/try/assign:deppath {lead}
this will do the right thing when dep is absolute too

## BuildEnvironment.get_outdated_files#if:config_changed/else/for:docname in self.found_docs/for:dep in self.dependencies[docname]/try/except:OSError/call:changed.add {lead}
give it another chance

## BuildEnvironment.prepare_settings {lead}
--------- SINGLE FILE READING --------------------------------------------

## BuildEnvironment.prepare_settings {doc}
Prepare to set up environment for reading.

## BuildEnvironment.prepare_settings#assign:self.temp_data['default_role'] {lead}
defaults to the global default, but can be re-set in a document

## BuildEnvironment.docname#decorator:property {lead}
utilities to use while reading a document

## BuildEnvironment.docname {doc}
Returns the docname of the document currently being parsed.

## BuildEnvironment.new_serialno {doc}
Return a serial number, e.g. for index entry targets.

        The number is guaranteed to be unique in the current document.
        

## BuildEnvironment.note_dependency {doc}
Add *filename* as a dependency of the current document.

        This means that the document will be rebuilt if this file changes.

        *filename* should be absolute or relative to the source directory.
        

## BuildEnvironment.note_included {doc}
Add *filename* as a included from other document.

        This means the document is not orphaned.

        *filename* should be absolute or relative to the source directory.
        

## BuildEnvironment.note_reread {doc}
Add the current document to the list of documents that will
        automatically be re-read at the next build.
        

## BuildEnvironment.get_domain {doc}
Return the domain instance with the specified name.

        Raises an ExtensionError if the domain is not registered.
        

## BuildEnvironment.get_doctree {lead}
--------- RESOLVING REFERENCES AND TOCTREES ------------------------------

## BuildEnvironment.get_doctree {doc}
Read the doctree for a file from the pickle and return it.

## BuildEnvironment.get_and_resolve_doctree {doc}
Read the doctree from the pickle, resolve cross-references and
        toctrees and return it.
        

## BuildEnvironment.get_and_resolve_doctree#call:self.apply_post_transforms {lead}
resolve all pending cross-references

## BuildEnvironment.get_and_resolve_doctree#for:toctreenode in doctree.traverse(addnodes.toctree) {lead}
now, resolve all toctree nodes

## BuildEnvironment.resolve_toctree {doc}
Resolve a *toctree* node into individual bullet lists with titles
        as items, returning None (if no containing titles are found) or
        a new node.

        If *prune* is True, the tree is pruned to *maxdepth*, or if that is 0,
        to the value of the *maxdepth* option on the *toctree* node.
        If *titles_only* is True, only toplevel document titles will be in the
        resulting tree.
        If *collapse* is True, all branches not containing docname will
        be collapsed.
        

## BuildEnvironment.apply_post_transforms {doc}
Apply all post-transforms.

## BuildEnvironment.apply_post_transforms#try/assign:backup {lead}
set env.docname during applying post-transforms

## BuildEnvironment.apply_post_transforms#call:self.events.emit {lead}
allow custom references to be resolved

## BuildEnvironment.collect_relations.traverse_toctree#yield {lead}
traverse toctree by pre-order

## BuildEnvironment.check_consistency {doc}
Do consistency checks.

## BuildEnvironment.check_consistency#for:docname in sorted(self.all_docs)/if:docname not in self.files_to_rebuild/if:docname == self.config.master_doc/continue {lead}
the master file is not included anywhere ;)

## BuildEnvironment.check_consistency#for:docname in sorted(self.all_docs)/if:docname not in self.files_to_rebuild/if:docname in included/continue {lead}
the document is included from other documents

## BuildEnvironment.check_consistency#for:domain in self.domains.values() {lead}
call check-consistency for all extensions
