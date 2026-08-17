---
style: plain
---

## <module> {doc}

    utils.checks
    ~~~~~~~~~~~~

    Custom, Sphinx-only flake8 plugins.

    :copyright: Copyright 2007-2019 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## flake8ext {doc}
Decorate flake8_asserts functions

## sphinx_has_header {doc}
Check for correct headers.

    Make sure each Python file has a correct file header including
    copyright and license information.

    X101 invalid header found
    

## sphinx_has_header#if:line_number != 1 or len(lines) < 10 {lead}
we have a state machine of sorts so we need to start on line 1. Also,
there's no point checking really short files

## sphinx_has_header#if:os.path.samefile(filename, './sphinx/util/smartypants.py') {lead}
this file uses a funky license but unfortunately it's not possible to
ignore specific errors on a file-level basis yet [1]. Simply skip it.

[1] https://gitlab.com/pycqa/flake8/issues/347

## sphinx_has_header#assign:mod_name {lead}
if the top-level package or not inside the package, ignore

## sphinx_has_header#assign:offset~1 {lead}
line number correction

## sphinx_has_header#for:lno, line in enumerate(lines)/if:lno == 0/elif:doc_open/if:line == '"""\n'/if:lno <= 3 {lead}
end of docstring

## sphinx_has_header#assign:license {lead}
check for copyright and license fields
