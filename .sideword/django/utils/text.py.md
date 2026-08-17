---
style: plain
---

## capfirst {doc}
Capitalize the first letter of a string.

## re_words {lead}
Set up regular expressions

## re_newlines#arg:r'\r\n|\r' {trail}
Used in normalize_newlines

## wrap {doc}

    A word-wrap function that preserves existing line breaks. Expects that
    existing line breaks are posix newlines.

    Preserve all white space except added line breaks consume the space on
    which they break the line.

    Don't wrap long words, thus the output text may have lines longer than
    ``width``.
    

## wrap._generator#for:line in text.splitlines(True) {trail}
True keeps trailing linebreaks

## Truncator {doc}

    An object used to truncate text, either by characters or words.
    

## Truncator.add_truncation_text#if:text.endswith(truncate) {lead}
The truncation text didn't contain the %(truncated_text)s string
replacement argument so just append it to the text.

## Truncator.add_truncation_text#if:text.endswith(truncate)/return {lead}
But don't append the truncation text if the current text already
ends in this.

## Truncator.chars {doc}

        Return the text truncated to be no longer than the specified number
        of characters.

        `truncate` specifies what should be used to notify that the string has
        been truncated, defaulting to a translatable string of an ellipsis.
        

## Truncator.chars#assign:truncate_len {lead}
Calculate the length to truncate to (max length - end_text length)

## Truncator._text_chars {doc}
Truncate a string after a certain number of chars.

## Truncator._text_chars#for:i, char in enumerate(text)/if:unicodedata.combining(char)/continue {lead}
Don't consider combining characters
as adding to the string length

## Truncator._text_chars#for:i, char in enumerate(text)/if:s_len > length/return {lead}
Return the truncated string

## Truncator._text_chars#return {lead}
Return the original string since no truncation was necessary

## Truncator.words {doc}

        Truncate a string after a certain number of words. `truncate` specifies
        what should be used to notify that the string has been truncated,
        defaulting to ellipsis.
        

## Truncator._text_words {doc}

        Truncate a string after a certain number of words.

        Strip newlines in the string.
        

## Truncator._truncate_html {doc}

        Truncate HTML to a certain number of chars (not counting tags and
        comments), or, if words is True, then to a certain number of words.
        Close opened tags if they were correctly closed in the given HTML.

        Preserve newlines in the HTML.
        

## Truncator._truncate_html#assign:pos {lead}
Count non-HTML chars/words and keep note of open tags

## Truncator._truncate_html#while:current_len <= length/if:not m/break {lead}
Checked through whole string

## Truncator._truncate_html#while:current_len <= length/if:m[1]/assign:current_len {lead}
It's an actual non-HTML word or char

## Truncator._truncate_html#while:current_len <= length/assign:tag {lead}
Check for tag

## Truncator._truncate_html#while:current_len <= length/if:not tag or current_len >= truncate_len/continue {lead}
Don't worry about non tags or tags after our truncate point

## Truncator._truncate_html#while:current_len <= length/assign:tagname {lead}
Element names are always case-insensitive

## Truncator._truncate_html#while:current_len <= length/if:self_closing or tagname in html4_singlets/elif:closing_tag/try {lead}
Check for match in open tags list

## Truncator._truncate_html#while:current_len <= length/if:self_closing or tagname in html4_singlets/elif:closing_tag/try/else/assign:open_tags {lead}
SGML: An end tag closes, back to the matching start tag,
all unclosed intervening start tags with omitted end tags

## Truncator._truncate_html#while:current_len <= length/if:self_closing or tagname in html4_singlets/else/call:open_tags.insert {lead}
Add it to the start of the open tags list

## Truncator._truncate_html#for:tag in open_tags {lead}
Close any tags still open

## Truncator._truncate_html#return {lead}
Return string

## normalize_newlines {doc}
Normalize CRLF and CR newlines to just LF.

## phone2numeric {doc}
Convert a phone number with letters into its numeric equivalent.

## compress_sequence {lead}
Like compress_string, but for iterators of strings.

## compress_sequence#with:GzipFile(mode='wb', compresslevel=6, fileobj=buf, mtime=0)/yield {lead}
Output headers...

## smart_split_re {lead}
Expression to match some_token and some_token="with spaces" (and similarly
for single-quoted strings).

## slugify {doc}

    Convert to ASCII if 'allow_unicode' is False. Convert spaces or repeated
    dashes to single dashes. Remove characters that aren't alphanumerics,
    underscores, or hyphens. Convert to lowercase. Also strip leading and
    trailing whitespace, dashes, and underscores.
    

## camel_case_to_spaces {doc}

    Split CamelCase and convert to lowercase. Strip surrounding whitespace.
    

## _format_lazy {doc}

    Apply str.format() on 'format_string' where format_string, args,
    and/or kwargs might be lazy.
    
