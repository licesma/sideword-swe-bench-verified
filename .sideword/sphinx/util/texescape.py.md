---
style: plain
---

## <module> {doc}

    sphinx.util.texescape
    ~~~~~~~~~~~~~~~~~~~~~

    TeX escaping helper.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## tex_replacements#item:('$', r'\$') {lead}
map TeX special chars

## tex_replacements#item:('[', r'{[}') {lead}
map chars to avoid mis-interpretation in LaTeX

## tex_replacements#item:('✓', r'\(\checkmark\)') {lead}
map special Unicode characters to TeX commands

## tex_replacements#item:('﻿', r'{}') {lead}
used to separate -- in options

## tex_replacements#item:('⎽', r'\_') {lead}
map some special Unicode characters to similar ASCII ones
(even for Unicode LaTeX as may not be supported by OpenType font)

## tex_replacements {lead}
Greek alphabet not escaped: pdflatex handles it via textalpha and inputenc
OHM SIGN U+2126 is handled by LaTeX textcomp package

## ascii_tex_replacements {lead}
A map to avoid TeX ligatures or character replacements in PDF output
xelatex/lualatex/uplatex are handled differently (#5790, #6888)

## ascii_tex_replacements#item:('-', r'\sphinxhyphen{}') {lead}
Note: the " renders curly in OT1 encoding but straight in T1, T2A, LY1...
      escaping it to \textquotedbl would break documents using OT1
      Sphinx does \shorthandoff{"} to avoid problems with some languages
There is no \text... LaTeX escape for the hyphen character -

## ascii_tex_replacements#item:('-', r'\sphinxhyphen{}')/item:'-' {trail}
-- and --- are TeX ligatures

## ascii_tex_replacements#item:("'", r'\textquotesingle{}') {lead}
,, is a TeX ligature in T1 encoding, but escaping the comma adds
complications (whether by {}, or a macro) and is not done
the next two require textcomp package

## ascii_tex_replacements#item:("'", r'\textquotesingle{}')/item:"'" {trail}
else ' renders curly, and '' is a ligature

## ascii_tex_replacements#item:('`', r'\textasciigrave{}')/item:'`' {trail}
else \` and \`\` render curly

## ascii_tex_replacements#item:('<', r'\textless{}')/item:'<' {trail}
< is inv. exclam in OT1, << is a T1-ligature

## ascii_tex_replacements#item:('>', r'\textgreater{}')/item:'>' {trail}
> is inv. quest. mark in 0T1, >> a T1-ligature

## unicode_tex_replacements {lead}
A map Unicode characters to LaTeX representation
(for LaTeX engines which don't support unicode)

## unicode_tex_replacements#item:('¶', r'\P{}') {lead}
map some more common Unicode characters to TeX commands

## unicode_tex_replacements#item:('⁰', r'\(\sp{\text{0}}\)') {lead}
superscript

## unicode_tex_replacements#item:('₀', r'\(\sb{\text{0}}\)') {lead}
subscript

## tex_replace_map {lead}
TODO: this should be called tex_idescape_map because its only use is in
      sphinx.writers.latex.LaTeXTranslator.idescape()
%, {, }, \, #, and ~ are the only ones which must be replaced by _ character
It would be simpler to define it entirely here rather than in init().
Unicode replacements are superfluous, as idescape() uses backslashreplace

## escape {doc}
Escape text for LaTeX output.

## escape#if:latex_engine in ('lualatex', 'xelatex')/return {lead}
unicode based LaTeX engine

## hlescape {doc}
Escape text for LaTeX highlighter.

## hlescape#if:latex_engine in ('lualatex', 'xelatex')/return {lead}
unicode based LaTeX engine

## escape_abbr {doc}
Adjust spacing after abbreviations. Works with @ letter or other.

## init#for:a, b in ascii_tex_replacements {lead}
no reason to do this for _tex_escape_map_without_unicode

## init#assign:_tex_escape_map_without_unicode[ord('-')] {lead}
but the hyphen has a specific PDF bookmark problem
https://github.com/latex3/hyperref/issues/112

## init#for:a, b in unicode_tex_replacements~1/assign:tex_replace_map[ord(a)] {lead}
 This is actually unneeded:
