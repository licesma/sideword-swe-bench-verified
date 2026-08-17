---
style: plain
---

## <module> {doc}

    sphinx.builders.latex
    ~~~~~~~~~~~~~~~~~~~~~

    LaTeX builder.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#import:docutils {lead}
load docutils.nodes after loading sphinx.builders.latex.nodes

## XINDY_LANG_OPTIONS#key:sq {lead}
language codes from docutils.writers.latex2e.Babel
! xindy language names may differ from those in use by LaTeX/babel
! xindy does not support all Latin scripts as recognized by LaTeX/babel
! not all xindy-supported languages appear in Babel.language_codes
cd /usr/local/texlive/2018/texmf-dist/xindy/modules/lang
find . -name '*utf8.xdy'
LATIN

## XINDY_LANG_OPTIONS#key:ds {trail}
trick, no conflict

## XINDY_LANG_OPTIONS#key:no {trail}
and what about nynorsk?

## XINDY_LANG_OPTIONS#key:sk {trail}
there is also slovak-large

## XINDY_LANG_OPTIONS#key:es {trail}
there is also spanish-traditional

## XINDY_LANG_OPTIONS#key:hs {trail}
trick, no conflict

## XINDY_LANG_OPTIONS#key:be {lead}
CYRILLIC
for usage with pdflatex, needs also cyrLICRutf8.xdy module

## XINDY_LANG_OPTIONS#key:sh {trail}
trick, no conflict

## XINDY_LANG_OPTIONS#key:el {lead}
GREEK
can work only with xelatex/lualatex, not supported by texindy+pdflatex

## XINDY_LANG_OPTIONS#key:el-polyton {lead}
FIXME, not compatible with [:2] slice but does Sphinx support Greek ?

## LaTeXBuilder {doc}

    Builds LaTeX output to create PDF.
    

## LaTeXBuilder.get_outdated_docs#return {trail}
for now

## LaTeXBuilder.get_relative_uri#return {lead}
ignore source path

## LaTeXBuilder.titles {lead}
assign subdirs to titles

## LaTeXBuilder.init_context#call:self.context.update~1 {lead}
Add special settings for latex_engine

## LaTeXBuilder.init_context#if:self.config.language {lead}
Add special settings for (latex_engine, language_code)

## LaTeXBuilder.init_context#call:self.context.update~2 {lead}
Apply user settings to context

## LaTeXBuilder.init_context#assign:self.context['indexname'] {lead}
for compatibilities

## LaTeXBuilder.init_context#if:self.config.release/call:self.context.setdefault {lead}
Show the release label only if release value exists

## LaTeXBuilder.update_context {doc}
Update template variables for .tex file just before writing.

## LaTeXBuilder.update_context#assign:registry {lead}
Apply extension settings to context

## LaTeXBuilder.init_babel#if:self.config.language and not self.babel.is_supported_language()/call:logger.warning {lead}
emit warning if specified language is invalid
(only emitting, nothing changed to processing)

## LaTeXBuilder.init_multilingual#if:self.context['babel'] {lead}
'babel' key is public and user setting must be obeyed

## LaTeXBuilder.init_multilingual#if:self.context['babel']/assign:self.context['multilingual'] {lead}
this branch is not taken for xelatex/lualatex if default settings

## LaTeXBuilder.init_multilingual#if:self.context['babel']/if:self.config.language/if:self.babel.uses_cyrillic() and 'fontpkg' not in self.config.latex_elements {lead}
Times fonts don't work with Cyrillic languages

## LaTeXBuilder.assemble_doctree#if:toctree_only/assign:new_tree~1 {lead}
extract toctree nodes from the tree and put them in a
fresh document

## LaTeXBuilder.assemble_doctree#for:pendingnode in largetree.traverse(addnodes.pending_xref) {lead}
resolve :ref:s to distant tex files -- we can't add a cross-reference,
but append the document name

## LaTeXBuilder.copy_support_files {doc}
copy TeX support files from texinputs.

## LaTeXBuilder.copy_support_files#if:self.config.language {lead}
configure usage of xindy (impacts Makefile and latexmkrc)
FIXME: convert this rather to a confval with suitable default
       according to language ? but would require extra documentation

## LaTeXBuilder.copy_support_files#if:os.name == 'nt' {lead}
use pre-1.6.x Makefile for make latexpdf on Windows

## patch_settings {doc}
Make settings object to show deprecation messages.

## patch_settings#assign:settings.__class__ {lead}
dynamic subclassing

## install_packages_for_ja {doc}
Install packages for Japanese.

## default_latex_engine {doc}
 Better default latex_engine settings for specific languages. 

## default_latex_docclass {doc}
 Better default latex_docclass settings for specific languages. 

## default_latex_use_xindy {doc}
 Better default latex_use_xindy settings for specific engines. 

## default_latex_documents {doc}
 Better default latex_documents settings. 
