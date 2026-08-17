---
style: plain
---

## <module> {doc}

    sphinx.highlighting
    ~~~~~~~~~~~~~~~~~~~

    Highlight code blocks using Pygments.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## _LATEX_ADD_STYLES {lead}
used if Pygments is available
use textcomp quote to get a true single quote

## PygmentsBridge.html_formatter {lead}
Set these attributes if you want to have different Pygments formatters
than the default ones.

## PygmentsBridge.get_lexer#if:lang in ('py', 'python') {lead}
find out which lexer to use

## PygmentsBridge.get_lexer#if:lang in ('py', 'python')/if:source.startswith('>>>')/assign:lang {lead}
interactive session

## PygmentsBridge.get_lexer#if:lang in lexers/return {lead}
just return custom lexers here (without installing raiseonerror filter)

## PygmentsBridge.highlight_block#assign:formatter {lead}
highlight via Pygments

## PygmentsBridge.highlight_block#try/except:ErrorToken/if:lang == 'default' {lead}
this is most probably not the selected language,
so let it pass unhighlighted

## PygmentsBridge.highlight_block#try/except:ErrorToken/if:lang == 'default'/pass {trail}
automatic highlighting failed.

## PygmentsBridge.highlight_block#if:self.dest == 'html'/else/return {lead}
MEMO: this is done to escape Unicode chars with non-Unicode engines
