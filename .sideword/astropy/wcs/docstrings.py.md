---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module>#import:. {lead}
It gets to be really tedious to type long docstrings in ANSI C
syntax (since multi-line string literals are not valid).
Therefore, the docstrings are written here in doc/docstrings.py,
which are then converted by setup.py into docstrings.h, which is
included by pywcs.c
