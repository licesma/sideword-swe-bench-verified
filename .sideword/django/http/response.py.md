---
style: sphinx
---

## HttpResponseBase {doc}

    An HTTP response base class with dictionary-accessed headers.

    This class doesn't handle content. It should not be used directly.
    Use the HttpResponse and StreamingHttpResponse subclasses instead.
    

## HttpResponseBase._headers {lead}
_headers is a mapping of the lower-case name to the original case of
the header (required for working with legacy systems) and the header
value. Both the name of the header and its value are ASCII strings.

## HttpResponseBase._handler_class {lead}
This parameter is set by the handler. It's necessary to preserve the
historical behavior of request_finished.

## HttpResponseBase.reason_phrase~1#return {lead}
Leave self._reason_phrase unset in order to use the default
reason phrase for status code.

## HttpResponseBase.charset~1#if:matched/return {lead}
Extract the charset and strip its double quotes

## HttpResponseBase.serialize_headers {doc}
HTTP headers as a bytestring.

## HttpResponseBase._convert_to_charset {doc}
Converts headers key/value to ascii/latin-1 native strings.

        `charset` must be 'ascii' or 'latin-1'. If `mime_encode` is True and
        `value` can't be represented in the given charset, MIME-encoding
        is applied.
        

## HttpResponseBase._convert_to_charset#try/if:six.PY3/if:isinstance(value, str)/call:value.encode {lead}
Ensure string is valid in given charset

## HttpResponseBase._convert_to_charset#try/if:six.PY3/if:isinstance(value, str)/else/assign:value {lead}
Convert bytestring using given charset

## HttpResponseBase._convert_to_charset#try/if:six.PY3/else/if:isinstance(value, str)/call:value.decode {lead}
Ensure string is valid in given charset

## HttpResponseBase._convert_to_charset#try/if:six.PY3/else/if:isinstance(value, str)/else/assign:value {lead}
Convert unicode string to given charset

## HttpResponseBase._convert_to_charset#try/except:UnicodeError/if:mime_encode/assign:value {lead}
Wrapping in str() is a workaround for #12422 under Python 2.

## HttpResponseBase.has_header {doc}
Case-insensitive check for a header.

## HttpResponseBase.set_cookie {doc}

        Sets a cookie.

        ``expires`` can be:
        - a string in the correct format,
        - a naive ``datetime.datetime`` object in UTC,
        - an aware ``datetime.datetime`` object in any time zone.
        If it is a ``datetime.datetime`` object then ``max_age`` will be calculated.
        

## HttpResponseBase.set_cookie#if:expires is not None/if:isinstance(expires, datetime.datetime)/assign:delta~2 {lead}
Add one second so the date matches exactly (a fraction of
time gets lost between converting to a timedelta and
then the date string).

## HttpResponseBase.set_cookie#if:expires is not None/if:isinstance(expires, datetime.datetime)/assign:expires {lead}
Just set max_age - the max_age logic will set expires.

## HttpResponseBase.set_cookie#if:max_age is not None/if:not expires {lead}
IE requires expires, so set it if hasn't been already.

## HttpResponseBase.setdefault {doc}
Sets a header unless it has already been set.

## HttpResponseBase.make_bytes {lead}
Common methods used by subclasses

## HttpResponseBase.make_bytes {doc}
Turn a value into a bytestring encoded in the output charset.

## HttpResponseBase.make_bytes#param:self {post}
Per PEP 3333, this response body must be bytes. To avoid returning
an instance of a subclass, this function returns `bytes(value)`.
This doesn't make a copy when `value` already contains bytes.

## HttpResponseBase.make_bytes#if:isinstance(value, bytes) {lead}
Handle string types -- we can't rely on force_bytes here because:
- under Python 3 it attempts str conversion first
- when self._charset != 'utf-8' it re-encodes the content

## HttpResponseBase.make_bytes#return {lead}
Handle non-string types (#16494)

## HttpResponseBase.close {lead~1}
These methods partially implement the file-like object interface.
See https://docs.python.org/3/library/io.html#io.IOBase

## HttpResponseBase.close {lead~2}
The WSGI server must call this method upon completion of the request.
See http://blog.dscpl.com.au/2012/10/obligations-for-calling-close-on.html

## HttpResponseBase.readable {lead}
These methods partially implement a stream-like object interface.
See https://docs.python.org/library/io.html#io.IOBase

## HttpResponse {doc}

    An HTTP response class with a string as content.

    This content that can be read, appended to or replaced.
    

## HttpResponse.__init__#assign:self.content {lead}
Content is a bytestring. See the `content` property methods.

## HttpResponse.serialize {doc}
Full HTTP message, including headers, as a bytestring.

## HttpResponse.content~2#if:hasattr(value, '__iter__') and not isinstance(value, (bytes, six.string_types)) {lead}
Consume iterators upon assignment to allow repeated iteration.

## HttpResponse._container {lead}
Create a list of properly encoded bytestrings to support write().

## StreamingHttpResponse {doc}

    A streaming HTTP response class with an iterator as content.

    This should only be iterated once, when the response is streamed to the
    client. However, it can be appended to or replaced with a new iterator
    that wraps the original content (or yields entirely new content).
    

## StreamingHttpResponse.__init__#assign:self.streaming_content {lead}
`streaming_content` should be an iterable of bytestrings.
See the `streaming_content` property methods.

## StreamingHttpResponse._iterator {lead}
Ensure we can never iterate on "value" more than once.

## FileResponse {doc}

    A streaming HTTP response class optimized for files.
    

## JsonResponse {doc}

    An HTTP response class that consumes data to be serialized to JSON.

    :param data: Data to be dumped into json. By default only ``dict`` objects
      are allowed to be passed due to a security flaw before EcmaScript 5. See
      the ``safe`` parameter for more information.
    :param encoder: Should be an json encoder class. Defaults to
      ``django.core.serializers.json.DjangoJSONEncoder``.
    :param safe: Controls if only ``dict`` objects may be serialized. Defaults
      to ``True``.
    :param json_dumps_params: A dictionary of kwargs passed to json.dumps().
    
