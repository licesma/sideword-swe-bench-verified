---
style: plain
---

## smart_str {doc}

    Return a string representing 's'. Treat bytestrings using the 'encoding'
    codec.

    If strings_only is True, don't convert (some) non-string-like objects.
    

## smart_str#if:isinstance(s, Promise)/return {lead}
The input is the result of a gettext_lazy() call.

## is_protected_type {doc}
Determine if the object instance is of a protected type.

    Objects of protected types are preserved as-is when passed to
    force_str(strings_only=True).
    

## force_str {doc}

    Similar to smart_str(), except that lazy instances are resolved to
    strings, rather than kept as lazy objects.

    If strings_only is True, don't convert (some) non-string-like objects.
    

## force_str#if:issubclass(type(s), str) {lead}
Handle the common case first for performance reasons.

## smart_bytes {doc}

    Return a bytestring version of 's', encoded as specified in 'encoding'.

    If strings_only is True, don't convert (some) non-string-like objects.
    

## smart_bytes#if:isinstance(s, Promise)/return {lead}
The input is the result of a gettext_lazy() call.

## force_bytes {doc}

    Similar to smart_bytes, except that lazy instances are resolved to
    strings, rather than kept as lazy objects.

    If strings_only is True, don't convert (some) non-string-like objects.
    

## force_bytes#if:isinstance(s, bytes) {lead}
Handle the common case first for performance reasons.

## iri_to_uri {doc}

    Convert an Internationalized Resource Identifier (IRI) portion to a URI
    portion that is suitable for inclusion in a URL.

    This is the algorithm from section 3.1 of RFC 3987, slightly simplified
    since the input is assumed to be a string rather than an arbitrary byte
    stream.

    Take an IRI (string or UTF-8 bytes, e.g. '/I ♥ Django/' or
    b'/I \xe2\x99\xa5 Django/') and return a string containing the encoded
    result with ASCII chars only (e.g. '/I%20%E2%99%A5%20Django/').
    

## iri_to_uri#if:iri is None {lead}
The list of safe characters here is constructed from the "reserved" and
"unreserved" characters specified in sections 2.2 and 2.3 of RFC 3986:
    reserved    = gen-delims / sub-delims
    gen-delims  = ":" / "/" / "?" / "#" / "[" / "]" / "@"
    sub-delims  = "!" / "$" / "&" / "'" / "(" / ")"
                  / "*" / "+" / "," / ";" / "="
    unreserved  = ALPHA / DIGIT / "-" / "." / "_" / "~"
Of the unreserved characters, urllib.parse.quote() already considers all
but the ~ safe.
The % character is also added to the list of safe characters here, as the
end of section 3.1 of RFC 3987 specifically mentions that % must not be
converted.

## _ascii_ranges {lead}
List of byte values that uri_to_iri() decodes from percent encoding.
First, the unreserved characters from RFC 3986:

## _hexdig {lead}
And then everything above 128, because bytes ≥ 128 are part of multibyte
Unicode characters.

## uri_to_iri {doc}

    Convert a Uniform Resource Identifier(URI) into an Internationalized
    Resource Identifier(IRI).

    This is the algorithm from section 3.2 of RFC 3987, excluding step 4.

    Take an URI in ASCII bytes (e.g. '/I%20%E2%99%A5%20Django/') and return
    a string containing the encoded result (e.g. '/I%20♥%20Django/').
    

## uri_to_iri#assign:bits {lead}
Fast selective unquote: First, split on '%' and then starting with the
second block, decode the first 2 bytes if they represent a hex code to
decode. The rest of the block is the part after '%AB', not containing
any '%'. Add that to the output without further processing.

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

## punycode {doc}
Return the Punycode of the given domain if it's non-ASCII.

## repercent_broken_unicode {doc}

    As per section 3.2 of RFC 3987, step three of converting a URI into an IRI,
    repercent-encode any octet produced that is not part of a strictly legal
    UTF-8 octet sequence.
    

## repercent_broken_unicode#while:True/try/except:UnicodeDecodeError/assign:repercent {lead}
CVE-2019-14235: A recursion shouldn't be used since the exception
handling uses massive amounts of memory

## filepath_to_uri {doc}
Convert a file system path to a URI portion that is suitable for
    inclusion in a URL.

    Encode certain chars that would normally be recognized as special chars
    for URIs. Do not encode the ' character, as it is a valid character
    within URIs. See the encodeURIComponent() JavaScript function for details.
    

## filepath_to_uri#return {lead}
I know about `os.sep` and `os.altsep` but I want to leave
some flexibility for hardcoding separators.

## get_system_encoding {doc}

    The encoding of the default system locale. Fallback to 'ascii' if the
    #encoding is unsupported by Python or could not be determined. See tickets
    #10335 and #5846.
    
