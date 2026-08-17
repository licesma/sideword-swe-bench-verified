---
style: plain
---

## <module> {doc}
Highlight code blocks using Pygments.

## _LATEX_ADD_STYLES {lead}
used if Pygments is available
MEMO: no use of \protected here to avoid having to do hyperref extras,
(if in future code highlighting in sectioning titles is activated):
the definitions here use only robust, protected or chardef tokens,
which are all known to the hyperref re-encoding for bookmarks.
The " is troublesome because we would like to use \text\textquotedbl
but \textquotedbl is *defined to raise an error* (!) if the font
encoding is OT1.  This however could happen from 'fontenc' key.
MEMO: the Pygments escapes with \char`\<char> syntax, if the document
uses old OT1 font encoding, work correctly only in monospace font.
MEMO: the Pygmentize output mark-up is always with a {} after.

## PygmentsBridge.html_formatter {lead}
Set these attributes if you want to have different Pygments formatters
than the default ones.

## PygmentsBridge.get_lexer#if:lang in {'py', 'python', 'py3', 'python3', 'default'} {lead}
find out which lexer to use

## PygmentsBridge.get_lexer#if:lang in {'py', 'python', 'py3', 'python3', 'default'}/if:source.startswith('>>>')/assign:lang {lead}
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
