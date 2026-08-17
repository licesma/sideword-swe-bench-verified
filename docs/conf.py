

import configparser
import doctest
import os
import sys
from datetime import datetime
from importlib import metadata

from packaging.requirements import Requirement
from packaging.specifiers import SpecifierSet

missing_requirements = {}
for line in metadata.requires("astropy"):
    if 'extra == "docs"' in line:
        req = Requirement(line.split(";")[0])
        req_package = req.name.lower()
        req_specifier = str(req.specifier)

        try:
            version = metadata.version(req_package)
        except metadata.PackageNotFoundError:
            missing_requirements[req_package] = req_specifier

        if version not in SpecifierSet(req_specifier, prereleases=True):
            missing_requirements[req_package] = req_specifier

if missing_requirements:
    print(
        "The following packages could not be found and are required to "
        "build the documentation:"
    )
    for key, val in missing_requirements.items():
        print(f"    * {key} {val}")
    print('Please install the "docs" requirements.')
    sys.exit(1)

from sphinx_astropy.conf.v1 import *  # noqa: E402
from sphinx_astropy.conf.v1 import (  # noqa: E402
    exclude_patterns,
    extensions,
    intersphinx_mapping,
    numpydoc_xref_aliases,
    numpydoc_xref_astropy_aliases,
    numpydoc_xref_ignore,
    rst_epilog,
)

plot_rcparams = {
    "axes.labelsize": "large",
    "figure.figsize": (6, 6),
    "figure.subplot.hspace": 0.5,
    "savefig.bbox": "tight",
    "savefig.facecolor": "none",
}
plot_apply_rcparams = True
plot_html_show_source_link = False
plot_formats = ["png", "svg", "pdf"]
plot_pre_code = ""


needs_sphinx = "3.0"

del intersphinx_mapping["astropy"]

intersphinx_mapping.update(
    {
        "astropy-dev": ("https://docs.astropy.org/en/latest/", None),
        "pyerfa": ("https://pyerfa.readthedocs.io/en/stable/", None),
        "pytest": ("https://docs.pytest.org/en/stable/", None),
        "ipython": ("https://ipython.readthedocs.io/en/stable/", None),
        "pandas": ("https://pandas.pydata.org/pandas-docs/stable/", None),
        "sphinx_automodapi": (
            "https://sphinx-automodapi.readthedocs.io/en/stable/",
            None,
        ),
        "packagetemplate": (
            "https://docs.astropy.org/projects/package-template/en/latest/",
            None,
        ),
        "asdf-astropy": ("https://asdf-astropy.readthedocs.io/en/latest/", None),
        "fsspec": ("https://filesystem-spec.readthedocs.io/en/latest/", None),
    }
)

exclude_patterns += ["_templates", "changes", "_pkgtemplate.rst", "**/*.inc.rst"]

if "templates_path" not in locals():
    templates_path = []
templates_path.append("_templates")

extensions += ["sphinx_changelog"]

setup_cfg = configparser.ConfigParser()
setup_cfg.read(os.path.join(os.path.pardir, "setup.cfg"))
__minimum_python_version__ = setup_cfg["options"]["python_requires"].replace(">=", "")

min_versions = {}
for line in metadata.requires("astropy"):
    req = Requirement(line.split(";")[0])
    min_versions[req.name.lower()] = str(req.specifier)


with open("common_links.txt") as cl:
    rst_epilog += cl.read().format(
        minimum_python=__minimum_python_version__, **min_versions
    )

IGNORE_OUTPUT = doctest.register_optionflag("IGNORE_OUTPUT")
REMOTE_DATA = doctest.register_optionflag("REMOTE_DATA")
FLOAT_CMP = doctest.register_optionflag("FLOAT_CMP")

numpydoc_xref_param_type = True

numpydoc_xref_ignore.update(
    {
        "mixin",
        "Any",
        "Arguments",
        "Path",
        "flag",
        "bits",
    }
)

numpydoc_xref_aliases.update(
    {
        "Any": "`~typing.Any`",
        "file-like": ":term:`python:file-like object`",
        "file": ":term:`python:file object`",
        "path-like": ":term:`python:path-like object`",
        "module": ":term:`python:module`",
        "buffer-like": ":term:buffer-like",
        "hashable": ":term:`python:hashable`",
        "color": ":term:`color`",
        "ints": ":class:`python:int`",
        "number": ":term:`number`",
        "Representation": ":class:`~astropy.coordinates.BaseRepresentation`",
        "writable": ":term:`writable file-like object`",
        "readable": ":term:`readable file-like object`",
        "BaseHDU": ":doc:`HDU </io/fits/api/hdus>`",
    }
)
numpydoc_xref_aliases.update(numpydoc_xref_astropy_aliases)

toc_object_entries = False


project = "Astropy"
author = "The Astropy Developers"
copyright = f"2011–{datetime.utcnow().year}, " + author


release = metadata.version(project)
version = ".".join(release.split(".")[:2])

dev = "dev" in release
if not dev:
    exclude_patterns += ["development/*", "testhelpers.rst"]


modindex_common_prefix = ["astropy."]



html_title = f"{project} v{release}"

htmlhelp_basename = project + "doc"

html_context = {"to_be_indexed": ["stable", "latest"], "is_development": dev}

html_extra_path = ["robots.txt"]


latex_documents = [
    ("index", project + ".tex", project + " Documentation", author, "manual")
]

latex_logo = "_static/astropy_logo.pdf"



man_pages = [("index", project.lower(), project + " Documentation", [author], 1)]

github_issues_url = "https://github.com/astropy/astropy/issues/"
edit_on_github_branch = "main"


nitpicky = True
nitpick_ignore = []
for line in open("nitpick-exceptions"):
    if line.strip() == "" or line.startswith("#"):
        continue
    dtype, target = line.split(None, 1)
    nitpick_ignore.append((dtype, target.strip()))


try:
    import warnings

    import sphinx_gallery

    extensions += ["sphinx_gallery.gen_gallery"]

    sphinx_gallery_conf = {
        "backreferences_dir": "generated/modules",
        "filename_pattern": "^((?!skip_).)*$",
        "examples_dirs": f"..{os.sep}examples",
        "gallery_dirs": "generated/examples",
        "reference_url": {
            "astropy": None,
            "matplotlib": "https://matplotlib.org/stable/",
            "numpy": "https://numpy.org/doc/stable/",
        },
        "abort_on_example_error": True,
    }

    warnings.filterwarnings(
        "ignore",
        category=UserWarning,
        message=(
            "Matplotlib is currently using agg, which is a"
            " non-GUI backend, so cannot show the figure."
        ),
    )

except ImportError:
    sphinx_gallery = None


linkcheck_retry = 5
linkcheck_ignore = [
    "https://journals.aas.org/manuscript-preparation/",
    "https://maia.usno.navy.mil/",
    "https://www.usno.navy.mil/USNO/time/gps/usno-gps-time-transfer",
    "https://aa.usno.navy.mil/publications/docs/Circular_179.php",
    "http://data.astropy.org",
    "https://doi.org/",
    "https://ui.adsabs.harvard.edu",
    "https://www.tandfonline.com/",
    "https://physics.nist.gov/",
    "https://pyfits.readthedocs.io/en/v3.2.1/",
    r"https://github\.com/astropy/astropy/(?:issues|pull)/\d+",
]
linkcheck_timeout = 180
linkcheck_anchors = False


def rstjinja(app, docname, source):
    if app.builder.format != "html":
        return
    files_to_render = ["index", "install"]
    if docname in files_to_render:
        print(f"Jinja rendering {docname}")
        rendered = app.builder.templates.render_string(
            source[0], app.config.html_context
        )
        source[0] = rendered


def resolve_astropy_and_dev_reference(app, env, node, contnode):
    reftarget = node.get("reftarget")
    if str(reftarget).startswith("astropy:"):
        process, replace = True, "astropy:"
    elif dev and str(reftarget).startswith("astropy-dev:"):
        process, replace = True, "astropy-dev:"
    else:
        process, replace = False, ""

    if process:
        reftype = node.get("reftype")
        refdoc = node.get("refdoc", app.env.docname)
        reftarget = reftarget.replace(replace, "")
        if reftype == "doc":
            node.replace_attr("reftarget", reftarget)
        try:
            domain = app.env.domains[node["refdomain"]]
            return domain.resolve_xref(
                app.env, refdoc, app.builder, reftype, reftarget, node, contnode
            )
        except Exception:
            pass



def setup(app):
    if sphinx_gallery is None:
        msg = (
            "The sphinx_gallery extension is not installed, so the "
            "gallery will not be built.  You will probably see "
            "additional warnings about undefined references due "
            "to this."
        )
        try:
            app.warn(msg)
        except AttributeError:
            from sphinx.util import logging

            logger = logging.getLogger(__name__)
            logger.warning(msg)

    app.connect("source-read", rstjinja)
    app.connect("missing-reference", resolve_astropy_and_dev_reference, priority=400)
