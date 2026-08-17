---
style: plain
---

## <module> {doc}

    sphinx.util.rst
    ~~~~~~~~~~~~~~~

    reST helper functions.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## symbols_re#arg:r'([!-\-/:-@\[-`{-~])' {trail}
symbols without dot(0x2e)

## WIDECHARS {lead}
width of characters

## WIDECHARS#arg:lambda: "WF" {post}
WF: Wide + Full-width

## <module>#assign:WIDECHARS["ja"] {trail}
In Japanese, Ambiguous characters also have double width

## escape#assign:text~2/arg:r'^\.' {trail}
escape a dot at top

## textwidth {doc}
Get width of text.

## heading {doc}
Create a heading for *level*.

## prepend_prolog {doc}
Prepend a string to content body as prolog.

## prepend_prolog#if:prolog/if:pos > 0/call:content.insert {lead}
insert a blank line after docinfo

## prepend_prolog#if:prolog/for:lineno, line in enumerate(prolog.splitlines()) {lead}
insert prolog (after docinfo if exists)

## append_epilog {doc}
Append a string to content body as epilog.
