---
style: plain
---

## <module> {doc}

    sphinx.directives.code
    ~~~~~~~~~~~~~~~~~~~~~~

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#if:False/import:sphinx.application {lead}
For type annotation

## Highlight {doc}

    Directive to set the highlighting language for code blocks, as well
    as the threshold for line numbers.
    

## HighlightLang {doc}
highlightlang directive (deprecated)

## dedent_lines#for:line in lines/if:line.endswith('\n') and not new_line/assign:new_line {trail}
keep CRLF

## container_wrapper#if:isinstance(parsed[0], nodes.system_message)/else/raise:RuntimeError {trail}
never reached

## CodeBlock {doc}

    Directive for a code block with special highlighting or line numbering
    settings.
    

## CodeBlock.run#if:self.arguments/assign:literal['language'] {lead}
highlight language specified

## CodeBlock.run#if:self.arguments/else/assign:literal['language'] {lead}
no highlight language specified.  Then this directive refers the current
highlight setting via ``highlight`` directive or ``highlight_language``
configuration.

## CodeBlock.run#call:self.add_name {lead}
literal will be note_implicit_target that is linked from caption and numref.
when options['name'] is provided, it should be primary ID.

## LiteralIncludeReader.lines_filter#if:linespec/if:'lineno-match' in self.options/assign:first {lead}
make sure the line list is not "disjoint".

## LiteralIncludeReader.end_filter#if:end/for:lineno, line in enumerate(lines)/if:end in line/if:inclusive/else/if:lineno == 0/pass {trail}
end-before ignores first line

## LiteralInclude {doc}

    Like ``.. include:: :literal:``, but only warns if the include file is
    not found, and does not raise errors.  Also has several options for
    selecting what to include.
    

## LiteralInclude.run#if:'diff' in self.options {lead}
convert options['diff'] to absolute path

## LiteralInclude.run#try/if:self.options.get('diff') {trail}
if diff is set, set udiff

## LiteralInclude.run#try/call:self.add_name {lead}
retnode will be note_implicit_target that is linked from caption and numref.
when options['name'] is provided, it should be primary ID.
