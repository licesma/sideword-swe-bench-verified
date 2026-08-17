---
style: plain
---

## ETAG_MATCH {lead}
based on RFC 7232, Appendix C

## urlquote {doc}

    A version of Python's urllib.quote() function that can operate on unicode
    strings. The url is first UTF-8 encoded before quoting. The returned string
    can safely be used as part of an argument to a subsequent iri_to_uri() call
    without double-quoting occurring.
    

## urlquote_plus {doc}

    A version of Python's urllib.quote_plus() function that can operate on
    unicode strings. The url is first UTF-8 encoded before quoting. The
    returned string can safely be used as part of an argument to a subsequent
    iri_to_uri() call without double-quoting occurring.
    

## urlunquote {doc}

    A wrapper for Python's urllib.unquote() function that can operate on
    the result of django.utils.http.urlquote().
    

## urlunquote_plus {doc}

    A wrapper for Python's urllib.unquote_plus() function that can operate on
    the result of django.utils.http.urlquote_plus().
    

## urlencode {doc}

    A version of Python's urllib.urlencode() function that can operate on
    unicode strings. The parameters are first cast to UTF-8 encoded strings and
    then encoded as per normal.
    

## cookie_date {doc}

    Formats the time to ensure compatibility with Netscape's cookie standard.

    Accepts a floating point number expressed in seconds since the epoch, in
    UTC - such as that outputted by time.time(). If set to None, defaults to
    the current time.

    Outputs a string in the format 'Wdy, DD-Mon-YYYY HH:MM:SS GMT'.
    

## http_date {doc}

    Formats the time to match the RFC1123 date format as specified by HTTP
    RFC7231 section 7.1.1.1.

    Accepts a floating point number expressed in seconds since the epoch, in
    UTC - such as that outputted by time.time(). If set to None, defaults to
    the current time.

    Outputs a string in the format 'Wdy, DD Mon YYYY HH:MM:SS GMT'.
    

## parse_http_date {doc}

    Parses a date format as specified by HTTP RFC7231 section 7.1.1.1.

    The three formats allowed by the RFC are accepted, even if only the first
    one is still in widespread use.

    Returns an integer expressed in seconds since the epoch, in UTC.
    

## parse_http_date#for:regex in RFC1123_DATE, RFC850_DATE, ASCTIME_DATE {lead}
emails.Util.parsedate does the job for RFC1123 dates; unfortunately
RFC7231 makes it mandatory to support RFC850 dates too. So we roll
our own RFC-compliant parsing.

## parse_http_date_safe {doc}

    Same as parse_http_date, but returns None if the input is invalid.
    

## base36_to_int {lead}
Base 36 functions: useful for generating compact URLs

## base36_to_int {doc}

    Converts a base 36 string to an ``int``. Raises ``ValueError` if the
    input won't fit into an int.
    

## base36_to_int#if:len(s) > 13 {lead}
To prevent overconsumption of server resources, reject any
base36 string that is long than 13 base36 digits (13 digits
is sufficient to base36-encode any 64-bit integer)

## base36_to_int#if:six.PY2 and value > sys.maxint {lead}
... then do a final check that the value will fit into an int to avoid
returning a long (#15067). The long type was removed in Python 3.

## int_to_base36 {doc}

    Converts an integer to a base36 string
    

## urlsafe_base64_encode {doc}

    Encodes a bytestring in base64 for use in URLs, stripping any trailing
    equal signs.
    

## urlsafe_base64_decode {doc}

    Decodes a base64 encoded string, adding back any trailing equal signs that
    might have been stripped.
    

## parse_etags {doc}

    Parse a string of ETags given in an If-None-Match or If-Match header as
    defined by RFC 7232. Return a list of quoted ETags, or ['*'] if all ETags
    should be matched.
    

## parse_etags#if:etag_str.strip() == '*'/else/assign:etag_matches {lead}
Parse each ETag individually, and return any that are valid.

## quote_etag {doc}

    If the provided string is already a quoted ETag, return it. Otherwise, wrap
    the string in quotes, making it a strong ETag.
    

## is_same_domain {doc}

    Return ``True`` if the host is either an exact match or a match
    to the wildcard pattern.

    Any pattern beginning with a period matches a domain and all of its
    subdomains. (e.g. ``.example.com`` matches ``example.com`` and
    ``foo.example.com``). Anything else is an exact string match.
    

## is_safe_url {doc}

    Return ``True`` if the url is a safe redirection (i.e. it doesn't point to
    a different host and uses a safe scheme).

    Always returns ``False`` on an empty url.

    If ``require_https`` is ``True``, only 'https' will be considered a valid
    scheme, as opposed to 'http' and 'https' with the default, ``False``.
    

## is_safe_url#if:host/assign:allowed_hosts {lead}
Avoid mutating the passed in allowed_hosts.

## is_safe_url#return {lead}
Chrome treats \ completely as / in paths but it could be part of some
basic auth credentials so we need to check both URLs.

## _is_safe_url#if:url.startswith('///') {lead}
Chrome considers any URL with more than two slashes to be absolute, but
urlparse is not so flexible. Treat any url with three slashes as unsafe.

## _is_safe_url#if:not url_info.netloc and url_info.scheme {lead}
Forbid URLs like http:///example.com - with a scheme, but without a hostname.
In that URL, example.com is not the hostname but, a path component. However,
Chrome will still consider example.com to be the hostname, so we must not
allow this syntax.

## _is_safe_url#if:unicodedata.category(url[0])[0] == 'C' {lead}
Forbid URLs that start with control characters. Some browsers (like
Chrome) ignore quite a few control characters at the start of a
URL and might consider the URL as scheme relative.

## _is_safe_url#if:not url_info.scheme and url_info.netloc {lead}
Consider URLs without a scheme (e.g. //example.com/p) to be http.

## limited_parse_qsl {doc}

    Return a list of key/value tuples parsed from query string.

    Copied from urlparse with an additional "fields_limit" argument.
    Copyright (C) 2013 Python Software Foundation (see LICENSE.python).

    Arguments:

    qs: percent-encoded query string to be parsed

    keep_blank_values: flag indicating whether blank values in
        percent-encoded queries should be treated as blank strings. A
        true value indicates that blanks should be retained as blank
        strings. The default false value indicates that blank values
        are to be ignored and treated as if they were  not included.

    encoding and errors: specify how to decode percent-encoded sequences
        into Unicode characters, as accepted by the bytes.decode() method.

    fields_limit: maximum number of fields parsed or an exception
        is raised. None means no limit and is the default.
    

## limited_parse_qsl#for:name_value in pairs/if:len(nv) != 2/if:keep_blank_values {lead}
Handle case of a control-name with no equal sign
