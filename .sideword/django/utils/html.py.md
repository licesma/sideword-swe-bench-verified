---
style: plain
---

## <module> {doc}
HTML utilities suitable for global use.

## TRAILING_PUNCTUATION_CHARS {lead}
Configuration for urlize() function.

## DOTS {lead}
List of possible strings used for bullets in bulleted lists.

## escape {doc}

    Return the given text with ampersands, quotes and angle brackets encoded
    for use in HTML.

    Always escape input, even if it's already escaped and marked as such.
    This may result in double-escaping. If this is a concern, use
    conditional_escape() instead.
    

## <module>#call:_js_escapes.update {lead}
Escape every ASCII character with a value less than 32.

## escapejs {doc}
Hex encode characters for use in JavaScript strings.

## json_script {doc}

    Escape all the HTML/XML special characters with their unicode escapes, so
    value is safe to be output anywhere except for inside a tag attribute. Wrap
    the escaped JSON in a script tag.
    

## conditional_escape {doc}

    Similar to escape(), except that it doesn't operate on pre-escaped strings.

    This function relies on the __html__ convention used both by Django's
    SafeData class and by third-party libraries like markupsafe.
    

## format_html {doc}

    Similar to str.format, but pass all arguments through conditional_escape(),
    and call mark_safe() on the result. This function should be used instead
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
Convert newlines into <p> and <br>s.

## _strip_once {doc}

    Internal tag stripping utility used by strip_tags.
    

## strip_tags {doc}
Return the given HTML with all tags stripped.

## strip_tags#assign:value {lead}
Note: in typical case this loop executes _strip_once once. Loop condition
is redundant, but helps to reduce number of executions of _strip_once.

## strip_tags#while:'<' in value and '>' in value/if:value.count('<') == new_value.count('<')/break {lead}
_strip_once wasn't able to detect more tags.

## strip_spaces_between_tags {doc}
Return the given HTML with spaces between tags removed.

## smart_urlquote {doc}
Quote a URL if it isn't already quoted.

## smart_urlquote.unquote_quote#return {lead}
Tilde is part of RFC3986 Unreserved Characters
https://tools.ietf.org/html/rfc3986#section-2.3
See also https://bugs.python.org/issue16285

## smart_urlquote#try~1 {lead}
Handle IDN before quoting.

## smart_urlquote#try~1/except:ValueError/return {lead}
invalid IPv6 URL (normally square brackets in hostname part).

## smart_urlquote#try~2/assign:netloc/arg:netloc {trail}
IDN -> ACE

## smart_urlquote#try~2/except:UnicodeError {trail}
invalid domain part

## smart_urlquote#if:query/assign:query_parts {lead}
Separately unquoting key/value, so as to not mix querystring separators
included in query values. See #22267.

## smart_urlquote#if:query/assign:query {lead}
urlencode will take care of quoting

## urlize {doc}

    Convert any URLs in text into clickable links.

    Works on http://, https://, www. links, and also on links ending in one of
    the original seven gTLDs (.com, .edu, .gov, .int, .mil, .net, and .org).
    Links can have trailing punctuation (periods, commas, close-parens) and
    leading punctuation (opening parens) and it'll still do the right thing.

    If trim_url_limit is not None, truncate the URLs in the link text longer
    than this limit to trim_url_limit - 1 characters and append an ellipsis.

    If nofollow is True, give the links a rel="nofollow" attribute.

    If autoescape is True, autoescape the link text and URLs.
    

## urlize.trim_punctuation {doc}

        Trim trailing and wrapping punctuation from `middle`. Return the items
        of the new state.
        

## urlize.trim_punctuation#assign:trimmed_something {lead}
Continue trimming until middle remains unchanged.

## urlize.trim_punctuation#while:trimmed_something/for:opening, closing in WRAPPING_PUNCTUATION {lead}
Trim wrapping punctuation.

## urlize.trim_punctuation#while:trimmed_something/for:opening, closing in WRAPPING_PUNCTUATION/if:middle.endswith(closing) and middle.count(closing) == middle.count(opening) + 1 {lead}
Keep parentheses at the end only if they're balanced.

## urlize.trim_punctuation#while:trimmed_something/assign:middle_unescaped {lead}
Trim trailing punctuation (after trimming wrapping punctuation,
as encoded entities contain ';'). Unescape entities to avoid
breaking them by removing ';'.

## urlize.is_email_simple {doc}
Return True if value looks like an email address.

## urlize.is_email_simple#if:'@' not in value or value.startswith('@') or value.endswith('@') {lead}
An @ must be in the middle of the value.

## urlize.is_email_simple#try/except:ValueError/return {lead}
value contains more than one @.

## urlize.is_email_simple#if:'.' not in p2 or p2.startswith('.') {lead}
Dot must be in p2 (e.g. example.com)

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
    templates to detect classes whose __str__ methods return SafeString.
    
