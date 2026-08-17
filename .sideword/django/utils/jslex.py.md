---
style: plain
---

## <module> {doc}
JsLex: a lexer for Javascript

## <module>#import:__future__ {lead}
Originally from https://bitbucket.org/ned/jslex

## Tok {doc}

    A specification for a token class.
    

## literals {doc}

    Create a regex from a space-separated list of literal `choices`.

    If provided, `prefix` and `suffix` will be attached to each choice
    individually.
    

## Lexer {doc}

    A generic multi-state regex-based lexer.
    

## Lexer.lex {doc}

        Lexically analyze `text`.

        Yields pairs (`name`, `tokentext`).
        

## JsLexer.both_before {lead~1}
Because these tokens are matched as alternatives in a regex, longer
possibilities must appear in the list before shorter ones, for example,
'>>' before '>'.

Note that we don't have to detect malformed Javascript, only properly
lex correct Javascript, so much of this is simplified.

## JsLexer.both_before {lead~2}
Details of Javascript lexical structure are taken from
http://www.ecma-international.org/publications/files/ECMA-ST/ECMA-262.pdf

## JsLexer.both_before {lead~3}
A useful explanation of automatic semicolon insertion is at
http://inimino.org/~inimino/blog/javascript_semicolons

## JsLexer.states#key:div {lead}
slash will mean division

## JsLexer.states#key:reg {lead}
slash will mean regex

## prepare_js_for_gettext {doc}

    Convert the Javascript source `js` into something resembling C for
    xgettext.

    What actually happens is that all the regex literals are replaced with
    "REGEX".
    

## prepare_js_for_gettext.escape_quotes {doc}
Used in a regex to properly escape double quotes.

## prepare_js_for_gettext#for:name, tok in lexer.lex(js)/if:name == 'regex'/assign:tok {lead}
C doesn't grok regexes, and they aren't needed for gettext,
so just output a string instead.

## prepare_js_for_gettext#for:name, tok in lexer.lex(js)/if:name == 'regex'/elif:name == 'string'/if:tok.startswith("'") {lead}
C doesn't have single-quoted strings, so make all strings
double-quoted.

## prepare_js_for_gettext#for:name, tok in lexer.lex(js)/if:name == 'regex'/elif:name == 'id'/assign:tok {lead}
C can't deal with Unicode escapes in identifiers.  We don't
need them for gettext anyway, so replace them with something
innocuous
