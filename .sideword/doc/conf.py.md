---
style: plain
---

## <module> {lead}
Matplotlib documentation build configuration file, created by
sphinx-quickstart on Fri May  2 12:33:25 2008.

This file is execfile()d with the current directory set to its containing dir.

The contents of this file are pickled, so don't put values in the namespace
that aren't pickleable (module imports are okay, they're removed automatically).

All configuration values have a default value; values that are commented out
serve to show the default value.

## <module>#call:sys.path.append~1 {lead}
If your extensions are in another directory, add it here. If the directory
is relative to the documentation root, use os.path.abspath to make it
absolute, like shown here.

## extensions {lead~1}
General configuration
---------------------

## extensions {lead~2}
Add any Sphinx extension module names here, as strings. They can be
extensions coming with Sphinx (named 'sphinx.ext.*') or your custom ones.

## extensions#item:'numpydoc' {trail}
Needs to be loaded *after* autodoc.

## <module>#import:sphinxext.gallery_order {lead}
Import only after checking for dependencies.
gallery_order.py from the sphinxext folder provides the classes that
allow custom ordering of sections and subsections of the gallery

## <module>#import:sphinx_gallery {lead}
The following import is only necessary to monkey patch the signature later on

## <module>#call:os.environ.pop {lead}
On Linux, prevent plt.show() from emitting a non-GUI backend warning.

## sphinx_gallery_conf {lead}
Sphinx gallery configuration

## <module>#assign:gen_rst.SPHX_GLR_SIG {lead}
Monkey-patching gallery signature to include search keywords

## templates_path {lead}
Add any paths that contain templates here, relative to this directory.

## source_suffix {lead}
The suffix of source filenames.

## source_encoding {lead}
This is the default encoding, but it doesn't hurt to be explicit

## master_doc {lead}
The master toctree document.

## <module>#try {lead}
General substitutions.

## <module>#try/except:(subprocess.CalledProcessError, FileNotFoundError) {lead}
Catch the case where git is not installed locally, and use the versioneer
version number instead

## version {lead}
The default replacements for |version| and |release|, also used in various
other places throughout the built documents.

The short X.Y version.

## release {lead}
The full version, including alpha/beta/rc tags.

## today_fmt {lead}
There are two options for replacing |today|: either, you set today to some
non-false value, then it is used:
today = ''
Else, today_fmt is used as the format for a strftime call.

## unused_docs {lead}
List of documents that shouldn't be included in the build.

## pygments_style {lead~1}
If true, '()' will be appended to :func: etc. cross-reference text.
add_function_parentheses = True

## pygments_style {lead~2}
If true, the current module name will be prepended to all description
unit titles (such as .. function::).
add_module_names = True

## pygments_style {lead~3}
If true, sectionauthor and moduleauthor directives will be shown in the
output. They are ignored by default.
show_authors = False

## pygments_style {lead~4}
The name of the Pygments (syntax highlighting) style to use.

## plot_formats {lead}
Plot directive configuration
----------------------------

## github_project_url {lead}
Github extension

## html_style {lead~1}
Options for HTML output
-----------------------

## html_style {lead~2}
The style sheet to use for HTML and HTML Help pages. A file of that name
must exist either in Sphinx' static/ path, or in one of the custom paths
given in html_static_path.
html_style = 'matplotlib.css'

## html_static_path {lead~1}
The name for this set of Sphinx documents.  If None, it defaults to
"<project> v<release> documentation".
html_title = None

## html_static_path {lead~2}
The name of an image file (within the static path) to place at the top of
the sidebar.
html_logo = 'logo.png'

## html_static_path {lead~3}
Add any paths that contain custom static files (such as style sheets) here,
relative to this directory. They are copied after the builtin static files,
so a file named "default.css" will overwrite the builtin "default.css".

## html_file_suffix {lead}
If nonempty, this is the file name suffix for generated HTML files.  The
default is ``".html"``.

## html_last_updated_fmt {lead}
If not '', a 'Last updated on:' timestamp is inserted at every page bottom,
using the given strftime format.

## html_index {lead}
Content template for the index page.

## html_sidebars {lead~1}
Custom sidebar templates, maps document names to template names.
html_sidebars = {}

## html_sidebars {lead~2}
Custom sidebar templates, maps page names to templates.

## html_domain_indices {lead}
If false, no module index is generated.
html_use_modindex = True

## html_use_opensearch {lead~1}
If true, the reST sources are included in the HTML build as _sources/<name>.
html_copy_source = True

## html_use_opensearch {lead~2}
If true, an OpenSearch description file will be output, and all pages will
contain a <link> tag referring to it.

## htmlhelp_basename {lead}
Output file base name for HTML help builder.

## smartquotes {lead}
Use typographic quote characters.

## html_favicon {lead}
Path to favicon

## latex_paper_size {lead~1}
Options for LaTeX output
------------------------

## latex_paper_size {lead~2}
The paper size ('letter' or 'a4').

## latex_documents {lead}
Grouping the document tree into LaTeX files. List of tuples
(source start file, target name, title, author, document class [howto/manual]).

## latex_logo {lead}
The name of an image file (relative to this directory) to place at the top of
the title page.

## <module>#assign:latex_elements['preamble'] {lead}
Additional stuff for the LaTeX preamble.

## latex_appendices {lead}
Documents to append as an appendix to all manuals.

## latex_use_modindex {lead}
If false, no module index is generated.

## autoclass_content {lead}
Show both class-level docstring and __init__ docstring in class
documentation

## numpydoc_show_class_members {lead}
numpydoc config

## latex_engine {trail}
or 'lualatex'
