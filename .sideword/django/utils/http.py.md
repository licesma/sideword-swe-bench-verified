---
style: plain
---

## ETAG_MATCH {lead}
based on RFC 7232, Appendix C

## urlencode {doc}

    A version of Python's urllib.parse.urlencode() function that can operate on
    MultiValueDict and non-string values.
    

## urlencode#for:key, value in query/if:value is None/else/try/else/assign:query_val {lead}
Consume generators and iterators, when doseq=True, to
work around https://bugs.python.org/issue31706.

## http_date {doc}

    Format the time to match the RFC1123 date format as specified by HTTP
    RFC7231 section 7.1.1.1.

    `epoch_seconds` is a floating point number expressed in seconds since the
    epoch, in UTC - such as that outputted by time.time(). If set to None, it
    defaults to the current time.

    Output a string in the format 'Wdy, DD Mon YYYY HH:MM:SS GMT'.
    

## parse_http_date {doc}

    Parse a date format as specified by HTTP RFC7231 section 7.1.1.1.

    The three formats allowed by the RFC are accepted, even if only the first
    one is still in widespread use.

    Return an integer expressed in seconds since the epoch, in UTC.
    

## parse_http_date#for:regex in RFC1123_DATE, RFC850_DATE, ASCTIME_DATE {lead}
email.utils.parsedate() does the job for RFC1123 dates; unfortunately
RFC7231 makes it mandatory to support RFC850 dates too. So we roll
our own RFC-compliant parsing.

## parse_http_date#try/if:year < 100/if:year - (current_year % 100) > 50/assign:year {lead}
year that appears to be more than 50 years in the future are
interpreted as representing the past.

## parse_http_date_safe {doc}

    Same as parse_http_date, but return None if the input is invalid.
    

## base36_to_int {lead}
Base 36 functions: useful for generating compact URLs

## base36_to_int {doc}

    Convert a base 36 string to an int. Raise ValueError if the input won't fit
    into an int.
    

## base36_to_int#if:len(s) > 13 {lead}
To prevent overconsumption of server resources, reject any
base36 string that is longer than 13 base36 digits (13 digits
is sufficient to base36-encode any 64-bit integer)

## int_to_base36 {doc}
Convert an integer to a base36 string.

## urlsafe_base64_encode {doc}

    Encode a bytestring to a base64 string for use in URLs. Strip any trailing
    equal signs.
    

## urlsafe_base64_decode {doc}

    Decode a base64 encoded string. Add back any trailing equal signs that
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
    

## url_has_allowed_host_and_scheme {doc}

    Return ``True`` if the url uses an allowed host and a safe scheme.

    Always return ``False`` on an empty url.

    If ``require_https`` is ``True``, only 'https' will be considered a valid
    scheme, as opposed to 'http' and 'https' with the default, ``False``.

    Note: "True" doesn't entail that a URL is "safe". It may still be e.g.
    quoted incorrectly. Ensure to also use django.utils.encoding.iri_to_uri()
    on the path component of untrusted URLs.
    

## url_has_allowed_host_and_scheme#return {lead}
Chrome treats \ completely as / in paths but it could be part of some
basic auth credentials so we need to check both URLs.

## _urlparse {lead}
Copied from urllib.parse.urlparse() but uses fixed urlsplit() function.

## _urlparse {doc}
Parse a URL into 6 components:
    <scheme>://<netloc>/<path>;<params>?<query>#<fragment>
    Return a 6-tuple: (scheme, netloc, path, params, query, fragment).
    Note that we don't break the components up in smaller bits
    (e.g. netloc is a single string) and we don't expand % escapes.

## _urlsplit {lead}
Copied from urllib.parse.urlsplit() with
https://github.com/python/cpython/pull/661 applied.

## _urlsplit {doc}
Parse a URL into 5 components:
    <scheme>://<netloc>/<path>?<query>#<fragment>
    Return a 5-tuple: (scheme, netloc, path, query, fragment).
    Note that we don't break the components up in smaller bits
    (e.g. netloc is a single string) and we don't expand % escapes.

## _url_has_allowed_host_and_scheme#if:url.startswith('///') {lead}
Chrome considers any URL with more than two slashes to be absolute, but
urlparse is not so flexible. Treat any url with three slashes as unsafe.

## _url_has_allowed_host_and_scheme#try/except:ValueError {trail}
e.g. invalid IPv6 addresses

## _url_has_allowed_host_and_scheme#if:not url_info.netloc and url_info.scheme {lead}
Forbid URLs like http:///example.com - with a scheme, but without a hostname.
In that URL, example.com is not the hostname but, a path component. However,
Chrome will still consider example.com to be the hostname, so we must not
allow this syntax.

## _url_has_allowed_host_and_scheme#if:unicodedata.category(url[0])[0] == 'C' {lead}
Forbid URLs that start with control characters. Some browsers (like
Chrome) ignore quite a few control characters at the start of a
URL and might consider the URL as scheme relative.

## _url_has_allowed_host_and_scheme#if:not url_info.scheme and url_info.netloc {lead}
Consider URLs without a scheme (e.g. //example.com/p) to be http.

## escape_leading_slashes {doc}

    If redirecting to an absolute path (two leading slashes), a slash must be
    escaped to prevent browsers from handling the path as schemaless and
    redirecting to another host.
    
