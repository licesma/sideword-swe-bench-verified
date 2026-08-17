---
style: plain
---

## <module> {lead}
Matplotlib documentation build configuration file, created by
sphinx-quickstart on Fri May  2 12:33:25 2008.

This file is execfile()d with the current directory set to its containing
dir.

The contents of this file are pickled, so don't put values in the namespace
that aren't picklable (module imports are okay, they're removed
automatically).

All configuration values have a default value; values that are commented out
serve to show the default value.

## <module>#call:print {lead}
debug that building expected version

## is_release_build {lead}
Release mode enables optimizations and other related options.

## CIRCLECI {lead}
are we running circle CI?

## _parse_skip_subdirs_file {doc}

    Read .mpl_skip_subdirs.yaml for subdirectories to not
    build if we do `make html-skip-subdirs`.  Subdirectories
    are relative to the toplevel directory.  Note that you
    cannot skip 'users' as it contains the table of contents,
    but you can skip subdirectories of 'users'.  Doing this
    can make partial builds very fast.
    

## _parse_skip_subdirs_file#try/except:FileNotFoundError/with:open(".mpl_skip_subdirs.yaml", 'w') {lead}
make a default:

## <module>#if:'skip_sub_dirs=1' in sys.argv {lead}
triggered via make html-skip-subdirs

## sourceyear {lead}
Parse year using SOURCE_DATE_EPOCH, falling back to current time.
https://reproducible-builds.org/specs/source-date-epoch/

## <module>#call:sys.path.append~1 {lead}
If your extensions are in another directory, add it here. If the directory
is relative to the documentation root, use os.path.abspath to make it
absolute, like shown here.

## <module>#call:warnings.filterwarnings~1 {lead~1}
General configuration
---------------------

## <module>#call:warnings.filterwarnings~1 {lead~2}
Unless we catch the warning explicitly somewhere, a warning should cause the
docs build to fail. This is especially useful for getting rid of deprecated
usage in the gallery.

## extensions {lead}
Add any Sphinx extension module names here, as strings. They can be
extensions coming with Sphinx (named 'sphinx.ext.*') or your custom ones.

## extensions#item:'numpydoc' {trail}
Needs to be loaded *after* autodoc.

## _check_dependencies#assign:names/key:colorspacious {lead}
Explicitly list deps that are not extensions, or whose PyPI package
name does not match the (toplevel) module name.

## <module>#import:sphinxext.gallery_order {lead}
Import only after checking for dependencies.
gallery_order.py from the sphinxext folder provides the classes that
allow custom ordering of sections and subsections of the gallery

## <module>#import:sphinx_gallery {lead}
The following import is only necessary to monkey patch the signature later on

## <module>#call:os.environ.pop {lead}
On Linux, prevent plt.show() from emitting a non-GUI backend warning.

## <module>#call:warnings.filterwarnings~2 {lead}
we should ignore warnings coming from importing deprecated modules for
autodoc purposes, as this will disappear automatically when they are removed

## <module>#call:warnings.filterwarnings~2/arg:module {trail}
used by sphinx.autodoc.importer

## <module>#call:warnings.filterwarnings~3 {lead}
make sure to ignore warnings that stem from simply inspecting deprecated
class-level attributes

## missing_references_write_json {lead}
change this to True to update the allowed failures

## matplotlib_reduced_latex_scraper {lead}
Sphinx gallery configuration

## matplotlib_reduced_latex_scraper {doc}

    Reduce srcset when creating a PDF.

    Because sphinx-gallery runs *very* early, we cannot modify this even in the
    earliest builder-inited signal. Thus we do it at scraping time.
    

## sphinx_gallery_conf#key:compress_images {lead}
Compression is a significant effort that we skip for local and CI builds.

## sphinx_gallery_conf#key:plot_gallery {trail}
sphinx-gallery/913

## sphinx_gallery_conf#key:reset_modules/item:lambda gallery_conf, fname: sys.modules.pop('basic_units', None) {lead}
clear basic_units module to re-register with unit registry on import

## gallery_image_warning_filter {lead}
Gallery images are not created.  Suppress warnings triggered where other
parts of the documentation link to these images.

## <module>#assign:gen_rst.EXAMPLE_HEADER {lead}
Monkey-patching gallery header to include search keywords

## templates_path {lead}
Add any paths that contain templates here, relative to this directory.

## source_suffix {lead}
The suffix of source filenames.

## source_encoding {lead}
This is the default encoding, but it doesn't hurt to be explicit

## <module>#assign:root_doc {lead}
The toplevel toctree document (renamed to root_doc in Sphinx 4.0)

## <module>#try {lead}
General substitutions.

## <module>#try/except:(subprocess.CalledProcessError, FileNotFoundError) {lead}
Catch the case where git is not installed locally, and use the setuptools_scm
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

## formats {lead~1}
Plot directive configuration
----------------------------

## formats {lead~2}
For speedup, decide which plot_formats to build based on build targets:
    html only -> png
    latex only -> pdf
    all other cases, including html + latex -> png, pdf
For simplicity, we assume that the build targets appear in the command line.
We're falling back on using all formats in case that assumption fails.

## github_project_url {lead}
GitHub extension

## add_html_cache_busting {lead}
Options for HTML output
-----------------------

## add_html_cache_busting {doc}

    Add cache busting query on CSS and JavaScript assets.

    This adds the Matplotlib version as a query to the link reference in the
    HTML, if the path is not absolute (i.e., it comes from the `_static`
    directory) and doesn't already have a query.
    

## html_css_files {lead}
The style sheet to use for HTML and HTML Help pages. A file of that name
must exist either in Sphinx' static/ path, or in one of the custom paths
given in html_static_path.

## html_logo {lead~1}
The name for this set of Sphinx documents.  If None, it defaults to
"<project> v<release> documentation".
html_title = None

## html_logo {lead~2}
The name of an image file (within the static path) to place at the top of
the sidebar.

## html_theme_options#key:collapse_navigation {lead}
collapse_navigation in pydata-sphinx-theme is slow, so skipped for local
and CI builds https://github.com/pydata/pydata-sphinx-theme/pull/386

## html_theme_options#key:switcher/key:json_url {lead}
Add a unique query to the switcher.json url.  This will be ignored by
the server, but will be used as part of the key for caching by browsers
so when we do a new minor release the switcher will update "promptly" on
the stable and devdocs.

## html_theme_options#key:switcher/key:version_match {post}
The start version to show. This must be in switcher.json.
We either go to 'stable' or to 'devdocs'

## html_static_path {lead}
Add any paths that contain custom static files (such as style sheets) here,
relative to this directory. They are copied after the builtin static files,
so a file named "default.css" will overwrite the builtin "default.css".

## html_file_suffix {lead}
If nonempty, this is the file name suffix for generated HTML files.  The
default is ``".html"``.

## html_baseurl {lead}
this makes this the canonical link for all the pages on the site...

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

## html_sidebars#key:index/item:"sidebar_versions.html" {lead}
'sidebar_announcement.html',

## html_sidebars {lead~3}
'**': ['localtoc.html', 'pagesource.html']

## copybutton_prompt_text {lead}
Copies only relevant code, not the '>>>' prompt

## html_use_index {lead}
If true, add an index to the HTML documents.

## html_domain_index {lead}
If true, generate domain-specific indices in addition to the general index.
For e.g. the Python domain, this is the global module index.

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
Grouping the document tree into LaTeX files.
List of tuples:
  (source start file, target name, title, author,
   document class [howto/manual])

## latex_logo {lead}
The name of an image file (relative to this directory) to place at the top of
the title page.

## latex_engine {lead}
Use Unicode aware LaTeX engine

## latex_engine {trail}
or 'lualatex'

## <module>#assign:latex_elements['babel'] {lead}
Keep babel usage also with xelatex (Sphinx default is polyglossia)
If this key is removed or changed, latex build directory must be cleaned

## <module>#assign:latex_elements['fontenc'] {lead}
Font configuration
Fix fontspec converting " into right curly quotes in PDF
cf https://github.com/sphinx-doc/sphinx/pull/6888/

## <module>#assign:latex_elements['fontpkg'] {lead}
Sphinx 2.0 adopts GNU FreeFont by default, but it does not have all
the Unicode codepoints needed for the section about Mathtext
"Writing mathematical expressions"

## <module>#assign:latex_elements['passoptionstopackages'] {lead}
Fix fancyhdr complaining about \headheight being too small

## <module>#assign:latex_elements['preamble'] {lead}
Additional stuff for the LaTeX preamble.

## <module>#assign:latex_elements['maxlistdepth'] {lead}
Sphinx 1.5 provides this to avoid "too deeply nested" LaTeX error
and usage of "enumitem" LaTeX package is unneeded.
Value can be increased but do not set it to something such as 2048
which needlessly would trigger creation of thousands of TeX macros

## <module>#assign:latex_elements['printindex'] {lead}
Better looking general index in PDF

## latex_appendices {lead}
Documents to append as an appendix to all manuals.

## latex_use_modindex {lead}
If false, no module index is generated.

## autoclass_content {lead}
Show both class-level docstring and __init__ docstring in class
documentation

## numpydoc_show_class_members {lead}
numpydoc config

## inheritance_graph_attrs {lead}
We want to prevent any size limit, as we'll add scroll bars with CSS.

## inheritance_node_attrs {lead}
Also remove minimum node dimensions, and increase line size a bit.

## graphviz_dot#arg:'dot' {post}
Still use PNG until SVG linking is fixed
https://github.com/sphinx-doc/sphinx/issues/3176
graphviz_output_format = 'svg'

## link_github {lead}
-----------------------------------------------------------------------------
Source code links
-----------------------------------------------------------------------------

## link_github {post}
You can add build old with link_github = False

## linkcode_resolve {doc}

        Determine the URL corresponding to Python object
        

## setup {lead}
-----------------------------------------------------------------------------
Sphinx setup
-----------------------------------------------------------------------------
