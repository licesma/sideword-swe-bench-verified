---
style: plain
---

## <module> {doc}

    sphinx.util.smartypants
    ~~~~~~~~~~~~~~~~~~~~~~~

    This is extracted (with minor adaptations for flake8 compliance) from
    docutils’ docutils/utils/smartquotes.py as of revision 8097 (30 May 2017),
    in order to backport for Sphinx usage with Docutils < 0.14 extra language
    configurations and fixes. Replaces earlier smartypants version as used up
    to Sphinx 1.5.6.

    :copyright: © 2010 Günter Milde,
                original `SmartyPants`_: © 2003 John Gruber
                smartypants.py:          © 2004, 2007 Chad Miller
    :license: Released under the terms of the `2-Clause BSD license`_, in short:

       Copying and distribution of this file, with or without modification,
       are permitted in any medium without royalty provided the copyright
       notices and this notice are preserved.
       This file is offered as-is, without any warranty.

    .. _SmartyPants: https://daringfireball.net/projects/smartypants/
    .. _2-Clause BSD license: https://spdx.org/licenses/BSD-2-Clause

    See the LICENSE file and the original docutils code for details.



## langquotes#key:bg {trail}
Bulgarian, https://bg.wikipedia.org/wiki/Кавички

## langquotes#key:de {lead}
'da-x-altquot2': '””’’',

## langquotes#key:en-uk-x-altquot {trail}
Attention: " → ‘ and ' → “ !

## langquotes#key:et {trail}
no secondary quote listed in

## langquotes#key:et-x-altquot {trail}
the sources above (wikipedia.org)

## langquotes#key:fr/item:'« ' {trail}
full no-break space

## langquotes#key:fr-x-altquot/item:'« ' {trail}
narrow no-break space

## langquotes#key:fr-ch-x-altquot/item:'« ' {trail}
narrow no-break space

## langquotes#key:gl {lead}
http://typoguide.ch/

## langquotes#key:he {trail}
Hebrew is RTL, test position:

## langquotes#key:he-x-altquot {trail}
low quotation marks are opening.

## langquotes#key:hr {lead}
'he-x-altquot': '“„‘‚',  # RTL: low quotation marks opening

## langquotes#key:hr {trail}
https://hrvatska-tipografija.com/polunavodnici/

## langquotes#key:ja {lead}
'it-x-altquot2': '“„‘‚',  # [7] in headlines

## langquotes#key:mk {trail}
Macedonian,

## langquotes#key:nl {lead}
https://mk.wikipedia.org/wiki/Правопис_и_правоговор_на_македонскиот_јазик

## langquotes#key:nb {lead}
'nl-x-altquot2': '””’’',

## langquotes#key:nb {trail}
Norsk bokmål (canonical form 'no')

## langquotes#key:nn {trail}
Nynorsk [10]

## langquotes#key:nn-x-altquot {trail}
[8], [10]

## langquotes#key:no {lead}
'nn-x-altquot2': '«»«»',  # [9], [10]
'nn-x-altquot3': '„“‚‘',  # [10]

## langquotes#key:no {trail}
Norsk bokmål [10]

## langquotes#key:no-x-altquot {trail}
[8], [10]

## langquotes#key:pl {lead}
'no-x-altquot2': '«»«»',  # [9], [10]
'no-x-altquot3': '„“‚‘',  # [10]

## langquotes#key:pt {lead}
'pl-x-altquot2': '„”‚’',
https://pl.wikipedia.org/wiki/Cudzys%C5%82%C3%B3w

## langquotes#key:sh {trail}
Serbo-Croatian

## langquotes#key:sk {trail}
Slovak

## langquotes#key:sl {trail}
Slovenian

## langquotes#key:sq {trail}
Albanian

## langquotes#key:uk {lead}
'tr-x-altquot2': '“„‘‚',  # [7] antiquated?

## educateQuotes {doc}

    Parameter:  - text string (unicode or bytes).
                - language (`BCP 47` language tag.)
    Returns:    The `text`, with "educated" curly quote characters.

    Example input:  "Isn't this fun?"
    Example output: “Isn’t this fun?“;
    

## educateQuotes#assign:punct_class {lead}
oldtext = text

## educateQuotes#assign:text~1 {lead}
Special case if the very first character is a quote
followed by punctuation at a non-word-break.
Close the quotes by brute force:

## educateQuotes#assign:text~3 {lead}
Special case for double sets of quotes, e.g.:
  <p>He said, "'Quoted' words in a larger quote."</p>

## educateQuotes#if:language.startswith('en') {lead}
Special case for decade abbreviations (the '80s):

## educateQuotes#if:language.startswith('en') {trail}
TODO similar cases in other languages?

## educateQuotes#assign:opening_single_quotes_regex {lead}
Get most opening single quotes:

## educateQuotes#if:smart.csquote != apostrophe {lead}
In many locales, single closing quotes are different from apostrophe:

## educateQuotes#if:smart.csquote != apostrophe {post}
TODO: keep track of quoting level to recognize apostrophe in, e.g.,
"Ich fass' es nicht."

## educateQuotes#assign:text~8 {lead}
Any remaining single quotes should be opening ones:

## educateQuotes#assign:opening_double_quotes_regex {lead}
Get most opening double quotes:

## educateQuotes#assign:closing_double_quotes_regex~1 {lead}
Double closing quotes:

## educateQuotes#assign:text~12 {lead}
Any remaining quotes should be opening ones.

## educate_tokens {doc}
Return iterator that "educates" the items of `text_tokens`.

    This is modified to intercept the ``attr='2'`` as it was used by the
    Docutils 0.13.1 SmartQuotes transform in a hard coded way. Docutils 0.14
    uses ``'qDe'``` and is configurable, and its choice is backported here
    for use by Sphinx with earlier Docutils releases. Similarly ``'1'`` is
    replaced by ``'qde'``.

    Use ``attr='qDbe'``, resp. ``'qdbe'`` to recover Docutils effect of ``'2'``,
    resp. ``'1'``.

    refs: https://sourceforge.net/p/docutils/mailman/message/35869025/
    

## educate_tokens#assign:convert_quot {lead}
Parse attributes:
0 : do nothing
1 : set all (but backticks)
2 : set all (but backticks), using old school en- and em- dash shortcuts
3 : set all, using inverted old school en and em- dash shortcuts

q : quotes
b : backtick quotes (``double'' only)
B : backtick quotes (``double'' and `single')
d : dashes
D : old school dashes
i : inverted old school dashes
e : ellipses
w : convert &quot; entities to " for Dreamweaver users

## educate_tokens#assign:convert_quot {trail}
translate &quot; entities into normal quotes?

## educate_tokens#if:attr == "1" {trail}
Do everything, turn all options on.

## educate_tokens#if:attr == "1"/assign:do_dashes {lead}
do_backticks = 1

## educate_tokens#if:attr == "1"/elif:attr == "2"/assign:do_quotes {lead}
Do everything, turn all options on, use old school dash shorthand.

## educate_tokens#if:attr == "1"/elif:attr == "2"/assign:do_dashes {lead}
do_backticks = 1

## educate_tokens#if:attr == "1"/elif:attr == "3"/assign:do_quotes {lead}
Do everything, use inverted old school dash shorthand.

## educate_tokens#if:attr == "1"/elif:attr == "-1" {trail}
Special "stupefy" mode.

## educate_tokens#assign:prev_token_last_char {post}
Last character of the previous text token. Used as
context to curl leading quote characters correctly.

## educate_tokens#for:(ttype, text) in text_tokens/if:ttype == 'tag' or not text {lead}
skip HTML and/or XML tags as well as emtpy text tokens
without updating the last character

## educate_tokens#for:(ttype, text) in text_tokens/if:ttype == 'literal' {lead}
skip literal text (math, literal, raw, ...)

## educate_tokens#for:(ttype, text) in text_tokens/assign:last_char {trail}
Remember last char before processing.

## educate_tokens#for:(ttype, text) in text_tokens/if:do_backticks {lead}
Note: backticks need to be processed before quotes.

## educate_tokens#for:(ttype, text) in text_tokens/if:do_quotes/assign:context {lead}
Replace plain quotes to prevent converstion to
2-character sequence in French.

## educate_tokens#for:(ttype, text) in text_tokens/assign:prev_token_last_char {lead}
Remember last char as context for the next token

## <module>#if:docutils_version < (0, 13, 2)/assign:smartquotes.educateQuotes {lead}
Monkey patch the old docutils versions to fix the issues mentioned
at https://sourceforge.net/p/docutils/bugs/313/
at https://sourceforge.net/p/docutils/bugs/317/
and more

## <module>#if:docutils_version < (0, 13, 2)/assign:smartquotes.smartchars.quotes {lead}
Fix the issue with French quotes mentioned at
https://sourceforge.net/p/docutils/mailman/message/35760696/
Add/fix other languages as well
