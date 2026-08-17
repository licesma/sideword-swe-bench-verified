---
style: plain
---

## <module> {lead}

SymPy documentation build configuration file, created by
sphinx-quickstart.py on Sat Mar 22 19:34:32 2008.

This file is execfile()d with the current directory set to its containing dir.

The contents of this file are pickled, so don't put values in the namespace
that aren't pickleable (module imports are okay, they're removed automatically).

All configuration values have a default value; values that are commented out
serve to show the default value.

## <module>#call:sys.path.insert {lead}
Make sure we import sympy from git

## <module>#assign:sys.path {lead}
If your extensions are in another directory, add it here.

## extensions {lead~1}
General configuration
---------------------

## extensions {lead~2}
Add any Sphinx extension module names here, as strings. They can be extensions
coming with Sphinx (named 'sphinx.addons.*') or your custom ones.

## nitpicky {lead~1}
Use this to use pngmath instead
extensions = ['sphinx.ext.autodoc', 'sphinx.ext.viewcode', 'sphinx.ext.pngmath', ]

## nitpicky {lead~2}
Enable warnings for all bad cross references. These are turned into errors
with the -W flag in the Makefile.

## autodoc_inherit_docstrings {lead}
To stop docstrings inheritance.

## mathjax3_config {lead}
See https://www.sympy.org/sphinx-math-dollar/

## myst_enable_extensions {lead}
Myst configuration (for .md files). See
https://myst-parser.readthedocs.io/en/latest/syntax/optional.html

## myst_heading_anchors {post}
myst_update_mathjax = False

## templates_path {lead}
Add any paths that contain templates here, relative to this directory.

## source_suffix {lead}
The suffix of source filenames.

## master_doc {lead}
The master toctree document.

## project {lead}
General substitutions.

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

## pygments_style {lead~1}
List of documents that shouldn't be included in the build.
unused_docs = []

## pygments_style {lead~2}
If true, '()' will be appended to :func: etc. cross-reference text.
add_function_parentheses = True

## pygments_style {lead~3}
If true, the current module name will be prepended to all description
unit titles (such as .. function::).
add_module_names = True

## pygments_style {lead~4}
If true, sectionauthor and moduleauthor directives will be shown in the
output. They are ignored by default.
show_authors = False

## pygments_style {lead~5}
The name of the Pygments (syntax highlighting) style to use.

## plot_html_show_source_link {lead}
Don't show the source code hyperlinks when using matplotlib plot directive.

## html_style {lead~1}
Options for HTML output
-----------------------

## html_style {lead~2}
The style sheet to use for HTML and HTML Help pages. A file of that name
must exist either in Sphinx' static/ path, or in one of the custom paths
given in html_static_path.

## html_static_path {lead}
Add any paths that contain custom static files (such as style sheets) here,
relative to this directory. They are copied after the builtin static files,
so a file named "default.css" will overwrite the builtin "default.css".

## html_last_updated_fmt {lead}
If not '', a 'Last updated on:' timestamp is inserted at every page bottom,
using the given strftime format.

## html_theme {lead}
was classic

## html_favicon {post}
See http://www.sphinx-doc.org/en/master/theming.html#builtin-themes

## html_domain_indices {lead~1}
If true, SmartyPants will be used to convert quotes and dashes to
typographically correct entities.
html_use_smartypants = True

## html_domain_indices {lead~2}
Content template for the index page.
html_index = ''

## html_domain_indices {lead~3}
Custom sidebar templates, maps document names to template names.
html_sidebars = {}

## html_domain_indices {lead~4}
Additional templates that should be rendered to pages, maps page names to
template names.
html_additional_pages = {}

## html_domain_indices {lead~5}
If false, no module index is generated.
html_use_modindex = True

## htmlhelp_basename {lead~1}
If true, the reST sources are included in the HTML build as _sources/<name>.
html_copy_source = True

## htmlhelp_basename {lead~2}
Output file base name for HTML help builder.

## latex_documents {lead~1}
Options for LaTeX output
------------------------

## latex_documents {lead~2}
The paper size ('letter' or 'a4').
latex_paper_size = 'letter'

## latex_documents {lead~3}
The font size ('10pt', '11pt' or '12pt').
latex_font_size = '10pt'

## latex_documents {lead~4}
Grouping the document tree into LaTeX files. List of tuples
(source start file, target name, title, author, document class [howto/manual], toctree_only).
toctree_only is set to True so that the start file document itself is not included in the
output, only the documents referenced by it via TOC trees.  The extra stuff in the master
document is intended to show up in the HTML, but doesn't really belong in the LaTeX output.

## latex_elements {lead}
Additional stuff for the LaTeX preamble.
Tweaked to work with XeTeX.

## <module>#assign:html_logo~2 {lead}
SymPy logo on title page

## latex_show_pagerefs {lead~1}
Documents to append as an appendix to all manuals.
latex_appendices = []

## latex_show_pagerefs {lead~2}
Show page numbers next to internal references

## latex_use_modindex {lead}
We use False otherwise the module index gets generated twice.

## pngmath_latex_preamble {lead}
Note, this is ignored by the mathjax extension
Any \newcommand should be defined in the file

## graphviz_output_format {lead}
Use svg for graphviz

## commit_hash_filepath {lead}
Requried for linkcode extension.
Get commit hash from the external file.

## <module>#if:not commit_hash {lead}
Get commit hash from the external file.

## linkcode_resolve {doc}
Determine the URL corresponding to Python object.

## linkcode_resolve#try~1 {lead}
strip decorators, which would resolve to the source of the decorator
possibly an upstream bug in getsourcefile, bpo-1764286
