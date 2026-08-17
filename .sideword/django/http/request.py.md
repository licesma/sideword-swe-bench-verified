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

## HttpRequest.get_full_path#return {lead}
RFC 3986 requires query string arguments to be in the ASCII range.
Rather than crash if this doesn't happen, we encode defensively.

## HttpRequest.get_signed_cookie {doc}

        Attempts to return a signed cookie. If the signature fails or the
        cookie has expired, raises an exception... unless you provide the
        default argument in which case that value will be returned instead.
        

## HttpRequest.get_raw_uri {doc}

        Return an absolute URI from variables available in this request. Skip
        allowed hosts protection, so may return insecure URI.
        

## HttpRequest.build_absolute_uri {doc}

        Builds an absolute URI from the location and the variables available in
        this request. If no ``location`` is specified, the absolute URI is
        built on ``request.get_full_path()``. Anyway, if the location is
        absolute, it is simply converted to an RFC 3987 compliant URI and
        returned and if location is relative or is scheme-relative (i.e.,
        ``//example.com/``), it is urljoined to a base URL constructed from the
        request variables.
        

## HttpRequest.build_absolute_uri#if:location is None/assign:location {lead}
Make it an absolute url (but schemeless and domainless) for the
edge case that the path starts with '//'.

## HttpRequest.build_absolute_uri#if:not (bits.scheme and bits.netloc)/assign:location {lead}
Join the constructed URL with the provided location, which will
allow the provided ``location`` to apply query strings to the
base path as well as override the host, if it begins with //

## HttpRequest._get_scheme {doc}

        Hook for subclasses like WSGIRequest to implement. Returns 'http' by
        default.
        

## HttpRequest.encoding~2 {doc}

        Sets the encoding used for GET/POST accesses. If the GET or POST
        dictionary has already been created, it is removed and recreated on the
        next access (so that it is decoded correctly).
        

## HttpRequest.upload_handlers~1#if:not self._upload_handlers/call:self._initialize_handlers {lead}
If there are no upload handlers defined, initialize them from settings.

## HttpRequest.parse_file_upload {doc}
Returns a tuple of (POST QueryDict, FILES MultiValueDict).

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
Mark that an error occurred. This allows self.__repr__ to
be explicit about it instead of simply representing an
empty POST

## HttpRequest.read {lead}
File-like and iterator interface.

Expects self._stream to be set to an appropriate source of bytes by
a corresponding request subclass (e.g. WSGIRequest).
Also when request data has already been read by request.POST or
request.body, self._stream points to a BytesIO instance
containing that data.

## QueryDict {doc}

    A specialized MultiValueDict which represents a query string.

    A QueryDict can be used to represent GET or POST data. It subclasses
    MultiValueDict since keys in such data can be repeated, for instance
    in the data from a form with a <select multiple> field.

    By default QueryDicts are immutable, though the copy() method
    will always return a mutable copy.

    Both keys and values set on this class are converted from the given encoding
    (DEFAULT_CHARSET by default) to unicode.
    

## QueryDict._mutable {lead}
These are both reset in __init__, but is specified here at the class
level so that unpickling will have valid values

## QueryDict.__init__#if:six.PY3/if:isinstance(query_string, bytes)/try {lead}
query_string normally contains URL-encoded data, a subset of ASCII.

## QueryDict.__init__#if:six.PY3/if:isinstance(query_string, bytes)/try/except:UnicodeDecodeError/assign:query_string {lead}
... but some user agents are misbehaving :-(

## QueryDict.fromkeys {doc}

        Return a new QueryDict with keys (may be repeated) from an iterable and
        values from value.
        

## QueryDict.copy {doc}
Returns a mutable copy of this object.

## bytes_to_text {lead}
It's neither necessary nor appropriate to use
django.utils.encoding.force_text for parsing URLs and form inputs. Thus,
this slightly more restricted function, used by QueryDict.

## bytes_to_text {doc}

    Converts basestring objects to unicode, using the given encoding. Illegally
    encoded input characters are replaced with Unicode "unknown" codepoint
    (\ufffd).

    Returns any non-basestring objects without change.
    

## split_domain_port {doc}

    Return a (domain, port) tuple from a given host.

    Returned domain is lower-cased. If the host is invalid, the domain will be
    empty.
    

## split_domain_port#if:host[-1] == ']'/return {lead}
It's an IPv6 address without a port.

## validate_host {doc}

    Validate the given host for this site.

    Check that the host looks valid and matches a host or host pattern in the
    given list of ``allowed_hosts``. Any pattern beginning with a period
    matches a domain and all its subdomains (e.g. ``.example.com`` matches
    ``example.com`` and any subdomain), ``*`` matches anything, and anything
    else must match exactly.

    Note: This function assumes that the given host is lower-cased and has
    already had the port, if any, stripped off.

    Return ``True`` for a valid host, ``False`` otherwise.
    
