---
style: plain
---

## <module> {doc}
Utilities for docstring processing.

## separate_metadata {doc}
Separate docstring into metadata and others.

## prepare_docstring {doc}
Convert a docstring into lines of parseable reST.  Remove common leading
    indentation, where the indentation of the first line is ignored.

    Return the docstring as a list of lines usable for inserting into a docutils
    ViewList (used as argument of nested_parse().)  An empty line is added to
    act as a separator between this docstring and following content.
    

## prepare_docstring#assign:margin {lead}
Find minimum indentation of any non-blank lines after ignored lines.

## prepare_docstring#if:len(lines) {lead}
Remove indentation from the first line.

## prepare_docstring#while:lines and not lines[0] {lead}
Remove any leading blank lines.

## prepare_docstring#if:lines and lines[-1] {lead}
make sure there is an empty line at the end

## prepare_commentdoc {doc}
Extract documentation comment lines (starting with #:) and return them
    as a list of lines.  Returns an empty list if there is no documentation.
    

## prepare_commentdoc#for:line in lines/if:line.startswith('#:')/if:line and line[0] == ' ' {lead}
the first space after the comment is ignored
