---
style: plain
---

## python_2_unicode_compatible {lead}
For backwards compatibility. (originally in Django, then added to six 1.9)

## smart_text {doc}

    Returns a text object representing 's' -- unicode on Python 2 and str on
    Python 3. Treats bytestrings using the 'encoding' codec.

    If strings_only is True, don't convert (some) non-string-like objects.
    

## smart_text#if:isinstance(s, Promise)/return {lead}
The input is the result of a gettext_lazy() call.

## is_protected_type {doc}
Determine if the object instance is of a protected type.

    Objects of protected types are preserved as-is when passed to
    force_text(strings_only=True).
    

## force_text {doc}

    Similar to smart_text, except that lazy instances are resolved to
    strings, rather than kept as lazy objects.

    If strings_only is True, don't convert (some) non-string-like objects.
    

## force_text#if:issubclass(type(s), six.text_type) {lead}
Handle the common case first for performance reasons.

## force_text#try/if:not issubclass(type(s), six.string_types)/else/assign:s {lead}
Note: We use .decode() here, instead of six.text_type(s, encoding,
errors), so that if s is a SafeBytes, it ends up being a
SafeText at the end.

## force_text#try/except:UnicodeDecodeError/if:not isinstance(s, Exception)/else/assign:s {lead}
If we get to here, the caller has passed in an Exception
subclass populated with non-ASCII bytestring data without a
working unicode method. Try to handle this without raising a
further exception by individually forcing the exception args
to unicode.

## smart_bytes {doc}

    Returns a bytestring version of 's', encoded as specified in 'encoding'.

    If strings_only is True, don't convert (some) non-string-like objects.
    

## smart_bytes#if:isinstance(s, Promise)/return {lead}
The input is the result of a gettext_lazy() call.

## force_bytes {doc}

    Similar to smart_bytes, except that lazy instances are resolved to
    strings, rather than kept as lazy objects.

    If strings_only is True, don't convert (some) non-string-like objects.
    

## force_bytes#if:isinstance(s, bytes) {lead}
Handle the common case first for performance reasons.

## force_bytes#if:not isinstance(s, six.string_types)/try/except:UnicodeEncodeError/if:isinstance(s, Exception)/return {lead}
An Exception subclass containing non-ASCII data that doesn't
know how to print itself properly. We shouldn't raise a
further exception.

## smart_unicode {lead}
backwards compatibility for Python 2

## iri_to_uri {doc}

    Convert an Internationalized Resource Identifier (IRI) portion to a URI
    portion that is suitable for inclusion in a URL.

    This is the algorithm from section 3.1 of RFC 3987.  However, since we are
    assuming input is either UTF-8 or unicode already, we can simplify things a
    little from the full method.

    Takes an IRI in UTF-8 bytes (e.g. '/I \xe2\x99\xa5 Django/') or unicode
    (e.g. '/I ♥ Django/') and returns ASCII bytes containing the encoded result
    (e.g. '/I%20%E2%99%A5%20Django/').
    

## iri_to_uri#if:iri is None {lead}
The list of safe characters here is constructed from the "reserved" and
"unreserved" characters specified in sections 2.2 and 2.3 of RFC 3986:
    reserved    = gen-delims / sub-delims
    gen-delims  = ":" / "/" / "?" / "#" / "[" / "]" / "@"
    sub-delims  = "!" / "$" / "&" / "'" / "(" / ")"
                  / "*" / "+" / "," / ";" / "="
    unreserved  = ALPHA / DIGIT / "-" / "." / "_" / "~"
Of the unreserved characters, urllib.quote already considers all but
the ~ safe.
The % character is also added to the list of safe characters here, as the
end of section 3.1 of RFC 3987 specifically mentions that % must not be
converted.

## uri_to_iri {doc}

    Converts a Uniform Resource Identifier(URI) into an Internationalized
    Resource Identifier(IRI).

    This is the algorithm from section 3.2 of RFC 3987.

    Takes an URI in ASCII bytes (e.g. '/I%20%E2%99%A5%20Django/') and returns
    unicode containing the encoded result (e.g. '/I \xe2\x99\xa5 Django/').
    

## escape_uri_path {doc}

    Escape the unsafe characters from the path portion of a Uniform Resource
    Identifier (URI).
    

## escape_uri_path#return {lead}
These are the "reserved" and "unreserved" characters specified in
sections 2.2 and 2.3 of RFC 2396:
  reserved    = ";" | "/" | "?" | ":" | "@" | "&" | "=" | "+" | "$" | ","
  unreserved  = alphanum | mark
  mark        = "-" | "_" | "." | "!" | "~" | "*" | "'" | "(" | ")"
The list of safe characters here is constructed subtracting ";", "=",
and "?" according to section 3.3 of RFC 2396.
The reason for not subtracting and escaping "/" is that we are escaping
the entire path, not a path segment.

## repercent_broken_unicode {doc}

    As per section 3.2 of RFC 3987, step three of converting a URI into an IRI,
    we need to re-percent-encode any octet produced that is not part of a
    strictly legal UTF-8 octet sequence.
    

## filepath_to_uri {doc}
Convert a file system path to a URI portion that is suitable for
    inclusion in a URL.

    We are assuming input is either UTF-8 or unicode already.

    This method will encode certain chars that would normally be recognized as
    special chars for URIs.  Note that this method does not encode the '
    character, as it is a valid character within URIs.  See
    encodeURIComponent() JavaScript function for more details.

    Returns an ASCII string containing the encoded result.
    

## filepath_to_uri#return {lead}
I know about `os.sep` and `os.altsep` but I want to leave
some flexibility for hardcoding separators.

## get_system_encoding {doc}

    The encoding of the default system locale but falls back to the given
    fallback encoding if the encoding is unsupported by python or could
    not be determined.  See tickets #10335 and #5846
    
