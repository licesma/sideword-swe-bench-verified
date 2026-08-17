---
style: plain
---

## <module> {doc}
Misc. utility functions/classes for admin documentation generator.

## trim_docstring {doc}

    Uniformly trim leading/trailing whitespace from docstrings.

    Based on https://www.python.org/dev/peps/pep-0257/#handling-docstring-indentation
    

## trim_docstring#assign:lines {lead}
Convert tabs to spaces and split into lines

## parse_docstring {doc}

    Parse out the parts of a docstring.  Return (title, body, metadata).
    

## parse_rst {doc}

    Convert the string from reST to an XHTML fragment.
    

## parse_rst#assign:source {lead}
Wrap ``text`` in some reST that sets the default role to ``cmsreference``,
then restores it.

## ROLES {lead}

reST roles

