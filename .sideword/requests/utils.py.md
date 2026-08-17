---
style: sphinx
---

## <module> {doc}

requests.utils
~~~~~~~~~~~~~~

This module provides utility functions that are used within Requests
that are also useful for external consumption.



## dict_to_sequence {doc}
Returns an internal sequence dictionary update.

## super_len#if:hasattr(o, '__len__')/elif:hasattr(o, 'getvalue')/assign:total_length {lead}
e.g. BytesIO, cStringIO.StringIO

## super_len#if:hasattr(o, '__len__')/elif:hasattr(o, 'fileno')/try/else/if:'b' not in o.mode {lead}
Having used fstat to determine the file length, we need to
confirm that this file was opened up in binary mode.

## get_netrc_auth {doc}
Returns the Requests tuple auth for a given url from netrc.

## get_netrc_auth#try/for:f in NETRC_FILES/try/except:KeyError/return {lead}
os.path.expanduser can fail when $HOME is undefined and
getpwuid fails. See http://bugs.python.org/issue20164 &
https://github.com/kennethreitz/requests/issues/1846

## get_netrc_auth#try/if:netrc_path is None {lead}
Abort early if there isn't one.

## get_netrc_auth#try/assign:host {lead}
Strip port numbers from netloc

## get_netrc_auth#try/try/if:_netrc/assign:login_i {lead}
Return with login / password

## get_netrc_auth#try/try/except:(NetrcParseError, IOError)/if:raise_errors {lead}
If there was a parsing error or a permissions issue reading the file,
we'll just skip netrc auth unless explicitly asked to raise errors.

## get_netrc_auth#try/except:(ImportError, AttributeError) {lead}
AppEngine hackiness.

## guess_filename {doc}
Tries to guess the filename of the given object.

## parse_list_header {lead}
From mitsuhiko/werkzeug (used with permission).

## parse_dict_header {lead}
From mitsuhiko/werkzeug (used with permission).

## unquote_header_value {lead}
From mitsuhiko/werkzeug (used with permission).

## unquote_header_value {doc}
Unquotes a header value.  (Reversal of :func:`quote_header_value`).
    This does not use the real unquoting but what browsers are actually
    using for quoting.

    :param value: the header value to unquote.
    

## unquote_header_value#if:value and value[0] == value[-1] == '"'/assign:value {lead}
this is not the real unquoting, but fixing this so that the
RFC is met will result in bugs with internet explorer and
probably some other browsers as well.  IE for example is
uploading files with "C:\foo\bar.txt" as filename

## unquote_header_value#if:value and value[0] == value[-1] == '"'/if:not is_filename or value[:2] != '\\\\' {lead}
if this is a filename and the starting characters look like
a UNC path, then just return the value without quotes.  Using the
replace sequence below on a UNC path has the effect of turning
the leading double slash into a single slash and then
_fix_ie_filename() doesn't work correctly.  See #458.

## dict_from_cookiejar {doc}
Returns a key/value dictionary from a CookieJar.

    :param cj: CookieJar object to extract cookies from.
    

## add_dict_to_cookiejar {doc}
Returns a CookieJar from a key/value dictionary.

    :param cj: CookieJar to insert cookies into.
    :param cookie_dict: Dict of key/values to insert into CookieJar.
    

## get_encodings_from_content {doc}
Returns encodings from given content string.

    :param content: bytestring to extract encodings from.
    

## get_encoding_from_headers {doc}
Returns encodings from given HTTP Header Dict.

    :param headers: dictionary to extract encoding from.
    

## stream_decode_response_unicode {doc}
Stream decodes a iterator.

## iter_slices {doc}
Iterate over slices of a string.

## get_unicode_from_response {doc}
Returns the requested content back in unicode.

    :param r: Response object to get unicode content from.

    Tried:

    1. charset from content-type
    2. fall back and replace all unicode characters

    

## get_unicode_from_response#assign:encoding {lead}
Try charset from content-type

## get_unicode_from_response#try {lead}
Fall back:

## UNRESERVED_SET {lead}
The unreserved URI characters (RFC 3986)

## unquote_unreserved {doc}
Un-escape any percent-escape sequences in a URI that are unreserved
    characters. This leaves all reserved, illegal and non-ASCII bytes encoded.
    

## requote_uri {doc}
Re-quote the given URI.

    This function passes the given URI through an unquote/quote cycle to
    ensure that it is fully and consistently quoted.
    

## requote_uri#try/return {lead}
Unquote only the unreserved characters
Then quote only illegal characters (do not quote reserved,
unreserved, or '%')

## requote_uri#try/except:InvalidURL/return {lead}
We couldn't unquote the given URI, so let's try quoting it, but
there may be unquoted '%'s in the URI. We need to make sure they're
properly quoted so they do not cause issues elsewhere.

## address_in_network {doc}

    This function allows you to check if on IP belongs to a network subnet
    Example: returns True if ip = 192.168.1.1 and net = 192.168.1.0/24
             returns False if ip = 192.168.1.1 and net = 192.168.100.0/24
    

## dotted_netmask {doc}

    Converts mask from /xx format to xxx.xxx.xxx.xxx
    Example: if mask is 24 function returns 255.255.255.0
    

## is_valid_cidr {doc}
Very simple check of the cidr format in no_proxy variable

## should_bypass_proxies {doc}

    Returns whether we should bypass proxies or not.
    

## should_bypass_proxies#assign:no_proxy {lead}
First check whether no_proxy is defined. If it is, check that the URL
we're getting isn't in the no_proxy list.

## should_bypass_proxies#if:no_proxy/assign:no_proxy {lead}
We need to check whether we match here. We need to see if we match
the end of the netloc, both with and without the port.

## should_bypass_proxies#if:no_proxy/if:is_ipv4_address(ip)/else/for:host in no_proxy/if:netloc.endswith(host) or netloc.split(':')[0].endswith(host)/return {lead}
The URL does match something in no_proxy, so we don't want
to apply the proxies on this URL.

## should_bypass_proxies#try {lead}
If the system proxy settings indicate that this URL should be bypassed,
don't proxy.
The proxy_bypass function is incredibly buggy on OS X in early versions
of Python 2.6, so allow this call to fail. Only catch the specific
exceptions we've seen, though: this call failing in other ways can reveal
legitimate problems.

## get_environ_proxies {doc}
Return a dict of environment proxies.

## select_proxy {doc}
Select a proxy for the url, if applicable.

    :param url: The url being for the request
    :param proxies: A dictionary of schemes or schemes and hosts to proxy URLs
    

## default_user_agent {doc}
Return a string representing the default user agent.

## parse_header_links {doc}
Return a dict of parsed link headers proxies.

    i.e. Link: <http:/.../front.jpeg>; rel=front; type="image/jpeg",<http://.../back.jpeg>; rel=back;type="image/jpeg"

    

## _null {lead}
Null bytes; no need to recreate these on each call to guess_json_utf

## _null#arg:'ascii' {trail}
encoding to ASCII for Python 3

## guess_json_utf#assign:sample {lead}
JSON always starts with two ASCII characters, so detection is as
easy as counting the nulls and from their location and count
determine the encoding. Also detect a BOM, if present.

## guess_json_utf#if:sample in (codecs.BOM_UTF32_LE, codecs.BOM32_BE)/return {trail}
BOM included

## guess_json_utf#if:sample[:3] == codecs.BOM_UTF8/return {trail}
BOM included, MS style (discouraged)

## guess_json_utf#if:sample[:2] in (codecs.BOM_UTF16_LE, codecs.BOM_UTF16_BE)/return {trail}
BOM included

## guess_json_utf#if:nullcount == 2/if:sample[::2] == _null2 {trail}
1st and 3rd are null

## guess_json_utf#if:nullcount == 2/if:sample[1::2] == _null2 {trail}
2nd and 4th are null

## guess_json_utf#if:nullcount == 2/if:sample[1::2] == _null2 {post}
Did not detect 2 valid UTF-16 ascii-range characters

## guess_json_utf#if:nullcount == 3/if:sample[1:] == _null3 {post}
Did not detect a valid UTF-32 ascii-range character

## prepend_scheme_if_needed {doc}
Given a URL that may or may not have a scheme, prepend the given scheme.
    Does not replace a present scheme with the one provided as an argument.

## prepend_scheme_if_needed#if:not netloc {lead}
urlparse is a finicky beast, and sometimes decides that there isn't a
netloc present. Assume that it's being over-cautious, and switch netloc
and path if urlparse decided there was no netloc.

## get_auth_from_url {doc}
Given a url with authentication components, extract them into a tuple of
    username,password.

## to_native_string {doc}

    Given a string object, regardless of type, returns a representation of that
    string in the native string type, encoding and decoding where necessary.
    This assumes ASCII unless told otherwise.
    

## urldefragauth {doc}

    Given a url remove the fragment and the authentication part
    

## urldefragauth#if:not netloc {lead}
see func:`prepend_scheme_if_needed`
