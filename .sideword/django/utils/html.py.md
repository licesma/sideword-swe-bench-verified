---
style: plain
---

## <module> {doc}
HTML utilities suitable for global use.

## TRAILING_PUNCTUATION_RE {lead}
Configuration for urlize() function.

## TRAILING_PUNCTUATION_RE#arg:'^' '(.*?)' '([.,:;!]+)' '$' {lead~1}
Beginning of word

## TRAILING_PUNCTUATION_RE#arg:'^' '(.*?)' '([.,:;!]+)' '$' {lead~2}
The URL in word

## TRAILING_PUNCTUATION_RE#arg:'^' '(.*?)' '([.,:;!]+)' '$' {lead~3}
Allowed non-wrapping, trailing punctuation

## TRAILING_PUNCTUATION_RE#arg:'^' '(.*?)' '([.,:;!]+)' '$' {trail}
End of word

## DOTS {lead}
List of possible strings used for bullets in bulleted lists.

## escape {doc}

    Returns the given text with ampersands, quotes and angle brackets encoded
    for use in HTML.

    This function always escapes its input, even if it's already escaped and
    marked as such. This may result in double-escaping. If this is a concern,
    use conditional_escape() instead.
    

## <module>#call:_js_escapes.update {lead}
Escape every ASCII character with a value less than 32.

## escapejs {doc}
Hex encodes characters for use in JavaScript strings.

## conditional_escape {doc}

    Similar to escape(), except that it doesn't operate on pre-escaped strings.

    This function relies on the __html__ convention used both by Django's
    SafeData class and by third-party libraries like markupsafe.
    

## format_html {doc}

    Similar to str.format, but passes all arguments through conditional_escape,
    and calls 'mark_safe' on the result. This function should be used instead
    of str.format or % interpolation to build up small HTML fragments.
    

## format_html_join {doc}

    A wrapper of format_html, for the common case of a group of arguments that
    need to be formatted using the same format string, and then joined using
    'sep'. 'sep' is also passed through conditional_escape.

    'args_generator' should be an iterator that returns the sequence of 'args'
    that will be passed to format_html.

    Example:

      format_html_join('\n', "<li>{} {}</li>", ((u.first_name, u.last_name)
                                                  for u in users))
    

## linebreaks {doc}
Converts newlines into <p> and <br />s.

## _strip_once {doc}

    Internal tag stripping utility used by strip_tags.
    

## strip_tags {doc}
Returns the given HTML with all tags stripped.

## strip_tags#assign:value {lead}
Note: in typical case this loop executes _strip_once once. Loop condition
is redundant, but helps to reduce number of executions of _strip_once.

## strip_tags#while:'<' in value and '>' in value/if:len(new_value) >= len(value)/break {lead}
_strip_once was not able to detect more tags or length increased
due to http://bugs.python.org/issue20288
(affects Python 2 < 2.7.7 and Python 3 < 3.3.5)

## strip_spaces_between_tags {doc}
Returns the given HTML with spaces between tags removed.

## smart_urlquote {doc}
Quotes a URL if it isn't already quoted.

## smart_urlquote.unquote_quote#assign:segment~2 {lead}
Tilde is part of RFC3986 Unreserved Characters
http://tools.ietf.org/html/rfc3986#section-2.3
See also http://bugs.python.org/issue16285

## smart_urlquote#try~1 {lead}
Handle IDN before quoting.

## smart_urlquote#try~1/except:ValueError/return {lead}
invalid IPv6 URL (normally square brackets in hostname part).

## smart_urlquote#try~2/assign:netloc/arg:'idna' {trail}
IDN -> ACE

## smart_urlquote#try~2/except:UnicodeError {trail}
invalid domain part

## smart_urlquote#if:query/assign:query_parts {lead}
Separately unquoting key/value, so as to not mix querystring separators
included in query values. See #22267.

## smart_urlquote#if:query/assign:query {lead}
urlencode will take care of quoting

## urlize {doc}

    Converts any URLs in text into clickable links.

    Works on http://, https://, www. links, and also on links ending in one of
    the original seven gTLDs (.com, .edu, .gov, .int, .mil, .net, and .org).
    Links can have trailing punctuation (periods, commas, close-parens) and
    leading punctuation (opening parens) and it'll still do the right thing.

    If trim_url_limit is not None, the URLs in the link text longer than this
    limit will be truncated to trim_url_limit-3 characters and appended with
    an ellipsis.

    If nofollow is True, the links will get a rel="nofollow" attribute.

    If autoescape is True, the link text and URLs will be autoescaped.
    

## urlize.unescape {doc}

        If input URL is HTML-escaped, unescape it so as we can safely feed it to
        smart_urlquote. For example:
        http://example.com?x=1&amp;y=&lt;2&gt; => http://example.com?x=1&y=<2>
        

## urlize.unescape#if:trail and unescaped.endswith(trail)/assign:unescaped {lead}
Remove trail for unescaped if it was not consumed by unescape

## urlize.unescape#if:trail and unescaped.endswith(trail)/elif:trail == ';'/assign:text {lead}
Trail was consumed by unescape (as end-of-entity marker), move it to text

## urlize.trim_punctuation {doc}

        Trim trailing and wrapping punctuation from `middle`. Return the items
        of the new state.
        

## urlize.trim_punctuation#assign:trimmed_something {lead}
Continue trimming until middle remains unchanged.

## urlize.trim_punctuation#while:trimmed_something/assign:match {lead}
Trim trailing punctuation.

## urlize.trim_punctuation#while:trimmed_something/for:opening, closing in WRAPPING_PUNCTUATION {lead}
Trim wrapping punctuation.

## urlize.trim_punctuation#while:trimmed_something/for:opening, closing in WRAPPING_PUNCTUATION/if:middle.endswith(closing) and middle.count(closing) == middle.count(opening) + 1 {lead}
Keep parentheses at the end only if they're balanced.

## urlize#for:i, word in enumerate(words)/if:'.' in word or '@' in word or ':' in word/assign:lead, middle, trail~1 {lead}
lead: Current punctuation trimmed from the beginning of the word.
middle: Current state of the word.
trail: Current punctuation trimmed from the end of the word.

## urlize#for:i, word in enumerate(words)/if:'.' in word or '@' in word or ':' in word/assign:lead, middle, trail~2 {lead}
Deal with punctuation.

## urlize#for:i, word in enumerate(words)/if:'.' in word or '@' in word or ':' in word/assign:url {lead}
Make URL we want to point to.

## urlize#for:i, word in enumerate(words)/if:'.' in word or '@' in word or ':' in word/if:url {lead}
Make link.

## avoid_wrapping {doc}

    Avoid text wrapping in the middle of a phrase by adding non-breaking
    spaces where there previously were normal spaces.
    

## html_safe {doc}

    A decorator that defines the __html__ method. This helps non-Django
    templates to detect classes whose __str__ methods return SafeText.
    
