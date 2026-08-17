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

## extensions {lead~1}
If your extensions are in another directory, add it here.
sys.path.append('some/directory')

## extensions {lead~2}
General configuration
---------------------

## extensions {lead~3}
Add any Sphinx extension module names here, as strings. They can be extensions
coming with Sphinx (named 'sphinx.addons.*') or your custom ones.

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

## htmlhelp_basename {lead~1}
If true, SmartyPants will be used to convert quotes and dashes to
typographically correct entities.
html_use_smartypants = True

## htmlhelp_basename {lead~2}
Content template for the index page.
html_index = ''

## htmlhelp_basename {lead~3}
Custom sidebar templates, maps document names to template names.
html_sidebars = {}

## htmlhelp_basename {lead~4}
Additional templates that should be rendered to pages, maps page names to
template names.
html_additional_pages = {}

## htmlhelp_basename {lead~5}
If false, no module index is generated.
html_use_modindex = True

## htmlhelp_basename {lead~6}
If true, the reST sources are included in the HTML build as _sources/<name>.
html_copy_source = True

## htmlhelp_basename {lead~7}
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
(source start file, target name, title, author, document class [howto/manual]).

## latex_documents#item:('index', 'sympy.tex', 'SymPy Documentation', 'SymPy Development Team', 'manual') {post}
Additional stuff for the LaTeX preamble.
latex_preamble = ''

## <module> {post~1}
Documents to append as an appendix to all manuals.
latex_appendices = []

## <module> {post~2}
If false, no module index is generated.
latex_use_modindex = True
