---
style: plain
---

## <module> {lead}
Sphinx documentation build configuration file

## html_css_files#item:'sphinx13.css' {lead}
'basic.css',  # included through inheritance from the basic theme

## latex_elements#key:printindex {lead}
fix missing index entry due to RTD doing only once pdflatex after makeindex

## locale_dirs {lead}
Sphinx document translation with sphinx gettext feature uses these settings:

## nitpick_ignore#item:('py:class', 'Element')/item:'py:class' {trail}
sphinx.domains.Domain

## nitpick_ignore#item:('py:class', 'Node')/item:'py:class' {trail}
sphinx.domains.Domain

## nitpick_ignore#item:('py:class', 'RoleFunction')/item:'py:class' {trail}
sphinx.domains.Domain

## nitpick_ignore#item:('py:class', 'Theme')/item:'py:class' {trail}
sphinx.application.TemplateBridge

## nitpick_ignore#item:('py:class', 'TitleGetter')/item:'py:class' {trail}
sphinx.domains.Domain

## nitpick_ignore#item:('py:class', 'XRefRole')/item:'py:class' {trail}
sphinx.domains.Domain

## nitpick_ignore#item:('py:meth', 'get_comments') {lead}
Error in sphinxcontrib.websupport.core::WebSupport.add_comment

## <module>#import:sphinx~2 {lead}
-- Extension interface -------------------------------------------------------

## linkify_issues_in_changelog {doc}
 Linkify issue references like #123 in changelog to GitHub. 

## linkify_issues_in_changelog#if:docname == 'changes'/assign:changelog_path/arg:os.path.dirname(__file__)/arg:__file__ {post}
this path trickery is needed because this script can
be invoked with different working directories:
* running make in docs/
* running tox -e docs in the repo root dir
