---
style: plain
---

## RawPostDataException {doc}

    You cannot access raw_post_data from a request that has
    multipart/* POST data if it has been accessed via POST,
    FILES, etc..
    

## HttpRequest {doc}
A basic HTTP request.

## HttpRequest._encoding {lead}
The encoding used in GET/POST dicts. None means use default setting.

## HttpRequest.__init__#param:self {post}
WARNING: The `WSGIRequest` subclass doesn't call `super`.
Any variable assignment made here should also happen in
`WSGIRequest.__init__()`.

## HttpRequest.accepted_types {doc}
Return a list of MediaType instances.

## HttpRequest._set_content_type_params {doc}
Set content_type, content_params, and encoding.

## HttpRequest._get_raw_host {doc}

        Return the HTTP host using the environment or request headers. Skip
        allowed hosts protection, so may return an insecure host.
        

## HttpRequest._get_raw_host#if:settings.USE_X_FORWARDED_HOST and ( 'HTTP_X_FORWARDED_HOST' in self.META) {lead}
We try three options, in order of decreasing preference.

## HttpRequest._get_raw_host#if:settings.USE_X_FORWARDED_HOST and ( 'HTTP_X_FORWARDED_HOST' in self.META)/else/assign:host {lead}
Reconstruct the host using the algorithm from PEP 333.

## HttpRequest.get_host {doc}
Return the HTTP host using the environment or request headers.

## HttpRequest.get_host#assign:allowed_hosts {lead}
Allow variants of localhost if ALLOWED_HOSTS is empty and DEBUG=True.

## HttpRequest.get_port {doc}
Return the port number for the request as a string.

## HttpRequest._get_full_path#return {lead}
RFC 3986 requires query string arguments to be in the ASCII range.
Rather than crash if this doesn't happen, we encode defensively.

## HttpRequest.get_signed_cookie {doc}

        Attempt to return a signed cookie. If the signature fails or the
        cookie has expired, raise an exception, unless the `default` argument
        is provided,  in which case return that value.
        

## HttpRequest.build_absolute_uri {doc}

        Build an absolute URI from the location and the variables available in
        this request. If no ``location`` is specified, build the absolute URI
        using request.get_full_path(). If the location is absolute, convert it
        to an RFC 3987 compliant URI and return it. If location is relative or
        is scheme-relative (i.e., ``//example.com/``), urljoin() it to a base
        URL constructed from the request variables.
        

## HttpRequest.build_absolute_uri#if:location is None/assign:location {lead}
Make it an absolute url (but schemeless and domainless) for the
edge case that the path starts with '//'.

## HttpRequest.build_absolute_uri#if:location is None/else/assign:location {lead}
Coerce lazy locations.

## HttpRequest.build_absolute_uri#if:not (bits.scheme and bits.netloc)/if:bits.path.startswith('/') and not bits.scheme and not bits.netloc and '/./' not in bits.path and '/../' not in bits.path {lead}
Handle the simple, most common case. If the location is absolute
and a scheme or host (netloc) isn't provided, skip an expensive
urljoin() as long as no path segments are '.' or '..'.

## HttpRequest.build_absolute_uri#if:not (bits.scheme and bits.netloc)/if:bits.path.startswith('/') and not bits.scheme and not bits.netloc and '/./' not in bits.path and '/../' not in bits.path/if:location.startswith('//') {lead}
If location starts with '//' but has no netloc, reuse the
schema and netloc from the current request. Strip the double
slashes and continue as if it wasn't specified.

## HttpRequest.build_absolute_uri#if:not (bits.scheme and bits.netloc)/if:bits.path.startswith('/') and not bits.scheme and not bits.netloc and '/./' not in bits.path and '/../' not in bits.path/else/assign:location {lead}
Join the constructed URL with the provided location, which
allows the provided location to apply query strings to the
base path.

## HttpRequest._get_scheme {doc}

        Hook for subclasses like WSGIRequest to implement. Return 'http' by
        default.
        

## HttpRequest.encoding~2 {doc}

        Set the encoding used for GET/POST accesses. If the GET or POST
        dictionary has already been created, remove and recreate it on the
        next access (so that it is decoded correctly).
        

## HttpRequest.upload_handlers~1#if:not self._upload_handlers/call:self._initialize_handlers {lead}
If there are no upload handlers defined, initialize them from settings.

## HttpRequest.parse_file_upload {doc}
Return a tuple of (POST QueryDict, FILES MultiValueDict).

## HttpRequest.body#if:not hasattr(self, '_body')/if:settings.DATA_UPLOAD_MAX_MEMORY_SIZE is not None and int(self.META.get('CONTENT_LENGTH') or 0) > settings.DATA_UPLOAD_MAX_MEMORY_SIZE {lead}
Limit the maximum request data size that will be handled in-memory.

## HttpRequest._load_post_and_files {doc}
Populate self._post and self._files if the content-type is a form type

## HttpRequest._load_post_and_files#if:self.content_type == 'multipart/form-data'/if:hasattr(self, '_body')/assign:data {lead}
Use already read data

## HttpRequest._load_post_and_files#if:self.content_type == 'multipart/form-data'/try/except:MultiPartParserError/call:self._mark_post_parse_error {lead}
An error occurred while parsing POST data. Since when
formatting the error the request handler might access
self.POST, set self._post and self._file to prevent
attempts to parse POST data again.

## HttpRequest.read {lead}
File-like and iterator interface.

Expects self._stream to be set to an appropriate source of bytes by
a corresponding request subclass (e.g. WSGIRequest).
Also when request data has already been read by request.POST or
request.body, self._stream points to a BytesIO instance
containing that data.

## HttpHeaders.UNPREFIXED_HEADERS {lead}
PEP 333 gives two headers which aren't prepended with HTTP_.

## HttpHeaders.__getitem__ {doc}
Allow header lookup using underscores in place of hyphens.

## QueryDict {doc}

    A specialized MultiValueDict which represents a query string.

    A QueryDict can be used to represent GET or POST data. It subclasses
    MultiValueDict since keys in such data can be repeated, for instance
    in the data from a form with a <select multiple> field.

    By default QueryDicts are immutable, though the copy() method
    will always return a mutable copy.

    Both keys and values set on this class are converted from the given encoding
    (DEFAULT_CHARSET by default) to str.
    

## QueryDict._mutable {lead}
These are both reset in __init__, but is specified here at the class
level so that unpickling will have valid values

## QueryDict.__init__#if:isinstance(query_string, bytes)/try {lead}
query_string normally contains URL-encoded data, a subset of ASCII.

## QueryDict.__init__#if:isinstance(query_string, bytes)/try/except:UnicodeDecodeError/assign:query_string {lead}
... but some user agents are misbehaving :-(

## QueryDict.__init__#try/except:ValueError/raise:TooManyFieldsSent {lead}
ValueError can also be raised if the strict_parsing argument to
parse_qsl() is True. As that is not used by Django, assume that
the exception was raised by exceeding the value of max_num_fields
instead of fragile checks of exception message strings.

## QueryDict.fromkeys {doc}

        Return a new QueryDict with keys (may be repeated) from an iterable and
        values from value.
        

## QueryDict.copy {doc}
Return a mutable copy of this object.

## bytes_to_text {lead}
It's neither necessary nor appropriate to use
django.utils.encoding.force_str() for parsing URLs and form inputs. Thus,
this slightly more restricted function, used by QueryDict.

## bytes_to_text {doc}

    Convert bytes objects to strings, using the given encoding. Illegally
    encoded input characters are replaced with Unicode "unknown" codepoint
    (\ufffd).

    Return any non-bytes objects without change.
    

## split_domain_port {doc}

    Return a (domain, port) tuple from a given host.

    Returned domain is lowercased. If the host is invalid, the domain will be
    empty.
    

## split_domain_port#if:host[-1] == ']'/return {lead}
It's an IPv6 address without a port.

## split_domain_port#assign:domain {lead}
Remove a trailing dot (if present) from the domain.

## validate_host {doc}

    Validate the given host for this site.

    Check that the host looks valid and matches a host or host pattern in the
    given list of ``allowed_hosts``. Any pattern beginning with a period
    matches a domain and all its subdomains (e.g. ``.example.com`` matches
    ``example.com`` and any subdomain), ``*`` matches anything, and anything
    else must match exactly.

    Note: This function assumes that the given host is lowercased and has
    already had the port, if any, stripped off.

    Return ``True`` for a valid host, ``False`` otherwise.
    
