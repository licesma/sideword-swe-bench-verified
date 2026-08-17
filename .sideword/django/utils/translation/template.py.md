---
style: plain
---

## blankout {doc}

    Change every non-whitespace character to the given char.
    Used in the templatize function.
    

## inline_re#arg:r"""^\s*trans\s+((?:"[^"]*?")|(?:'[^']*?'))""" r"""(?:\s*\|\s*[^\s:]+(?::(?:[^\s'":]+|(?:"[^"]*?")|(?:'[^']*?')))?)*""" r"""(\s+.*context\s+((?:"[^"]*?")|(?:'[^']*?')))?\s*""" {lead~1}
Match the trans 'some text' part

## inline_re#arg:r"""^\s*trans\s+((?:"[^"]*?")|(?:'[^']*?'))""" r"""(?:\s*\|\s*[^\s:]+(?::(?:[^\s'":]+|(?:"[^"]*?")|(?:'[^']*?')))?)*""" r"""(\s+.*context\s+((?:"[^"]*?")|(?:'[^']*?')))?\s*""" {lead~2}
Match and ignore optional filters

## inline_re#arg:r"""^\s*trans\s+((?:"[^"]*?")|(?:'[^']*?'))""" r"""(?:\s*\|\s*[^\s:]+(?::(?:[^\s'":]+|(?:"[^"]*?")|(?:'[^']*?')))?)*""" r"""(\s+.*context\s+((?:"[^"]*?")|(?:'[^']*?')))?\s*""" {lead~3}
Match the optional context part

## templatize {doc}

    Turn a Django template into something that is understood by xgettext. It
    does so by translating the Django translation tags into standard gettext
    function invocations.
    

## templatize#assign:raw_prefix {lead}
Adding the u prefix allows gettext to recognize the Unicode string
(#26093).

## templatize#for:t in Lexer(src).tokenize()/if:incomment/else/if:comment_lineno_cache is not None {lead}
Handle comment tokens (`{# ... #}`) plus other constructs on
the same line:

## templatize#for:t in Lexer(src).tokenize()/if:incomment/else/if:t.token_type == TOKEN_BLOCK/if:imatch/if:imatch.group(2)/assign:context_match {lead}
A context is provided

## templatize#for:t in Lexer(src).tokenize()/if:incomment/else/if:t.token_type == TOKEN_BLOCK/if:imatch/elif:bmatch/if:bmatch.group(1)/assign:context_match {lead}
A context is provided
