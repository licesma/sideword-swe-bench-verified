---
style: plain
---

## <module> {lead}
Configuration file for the Sphinx documentation builder.

This file only contains a selection of the most common options. For a full
list see the documentation:
https://www.sphinx-doc.org/en/master/usage/configuration.html

## <module>#import:os {lead~1}
-- Path setup --------------------------------------------------------------

## <module>#import:os {lead~2}
If extensions (or modules to document with autodoc) are in another directory,
add these directories to sys.path here. If the directory is relative to the
documentation root, use os.path.abspath to make it absolute, like shown here.


## project {lead}
-- Project information -----------------------------------------------------

## extensions {lead~1}
-- General configuration ---------------------------------------------------

## extensions {lead~2}
Add any Sphinx extension module names here, as strings. They can be
extensions coming with Sphinx (amed 'sphinx.ext.*') or your custom
ones.

## templates_path {lead}
Add any paths that contain templates here, relative to this directory.

## root_doc {lead}
The root document.

## exclude_patterns {lead}
List of patterns, relative to source directory, that match files and
directories to ignore when looking for source files.
This pattern also affects html_static_path and html_extra_path.

## default_role {lead}
The reST default role (used for this markup: `text`) to use for all documents.

## autosummary_generate {lead}
Generate the API documentation when building

## issues_github_path {lead}
Sphinx-issues configuration

## plot_include_source {lead}
Include the example source for plots in API docs

## html_show_sourcelink {lead}
Don't add a source link in the sidebar

## autodoc_typehints {lead}
Control the appearance of type hints

## rst_prolog {lead}
Allow shorthand references for main function interface

## rst_epilog {lead}
Define replacements (used in whatsnew bullets)

## html_theme {lead~1}
-- Options for HTML output -------------------------------------------------

## html_theme {lead~2}
The theme to use for HTML and HTML Help pages.  See the documentation for
a list of builtin themes.


## html_static_path {lead}
Add any paths that contain custom static files (such as style sheets) here,
relative to this directory. They are copied after the builtin static files,
so a file named 'default.css' will overwrite the builtin 'default.css'.

## intersphinx_mapping {lead}
-- Intersphinx ------------------------------------------------
