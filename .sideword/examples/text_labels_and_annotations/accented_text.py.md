---
style: plain
---

## <module> {doc}

=================================
Using accented text in Matplotlib
=================================

Matplotlib supports accented characters via TeX mathtext or Unicode.

Using mathtext, the following accents are provided: \\hat, \\breve, \\grave,
\\bar, \\acute, \\tilde, \\vec, \\dot, \\ddot.  All of them have the same
syntax, e.g. \\bar{o} yields "o overbar", \\ddot{o} yields "o umlaut".
Shortcuts such as \\"o \\'e \\`e \\~n \\.x \\^y are also supported.


## <module>#assign:fig, ax~1 {lead}
Mathtext demo

## <module>#call:ax.set_xlabel~1 {lead}
Shorthand is also supported and curly braces are optional

## <module>#assign:fig, ax~2 {lead}
\############################################################################
You can also use Unicode characters directly in strings.
