---
style: sphinx
---

## HTTPResponse {doc}

    HTTP Response container.

    Backwards-compatible to httplib's HTTPResponse but the response ``body`` is
    loaded and decoded on-demand when the ``data`` property is accessed.  This
    class is also compatible with the Python standard library's :mod:`io`
    module, and can hence be treated as a readable object in the context of that
    framework.

    Extra parameters for behaviour not present in httplib.HTTPResponse:

    :param preload_content:
        If True, the response's body will be preloaded during construction.

    :param decode_content:
        If True, attempts to decode specific content-encoding's based on headers
        (like 'gzip' and 'deflate') will be skipped and raw data will be used
        instead.

    :param original_response:
        When this HTTPResponse wrapper is generated from an httplib.HTTPResponse
        object, it's convenient to include the original for debug purposes. It's
        otherwise unused.
    

## HTTPResponse.chunked {lead}
Are we using the chunked-style of transfer encoding?

## HTTPResponse.__init__#assign:encodings {lead}
Don't incur the penalty of creating a list and then discarding it

## HTTPResponse.__init__#if:preload_content and not self._body {lead}
If requested, preload the body.

## HTTPResponse.get_redirect_location {doc}

        Should we redirect and where to?

        :returns: Truthy redirect location string if we got a redirect status
            code and valid location. ``None`` if redirect status and no
            location. ``False`` if not a redirect status code.
        

## HTTPResponse.data#if:self._body {lead}
For backwords-compat with earlier urllib3 0.4 and earlier.

## HTTPResponse.tell {doc}

        Obtain the number of bytes pulled over the wire so far. May differ from
        the amount of content returned by :meth:``HTTPResponse.read`` if bytes
        are encoded on the wire (e.g, compressed).
        

## HTTPResponse._init_decoder {doc}

        Set-up the _decoder attribute if necessar.
        

## HTTPResponse._init_decoder#assign:content_encoding {lead}
Note: content-encoding value should be case-insensitive, per RFC 7230
Section 3.2

## HTTPResponse._decode {doc}

        Decode the data passed in and potentially flush the decoder.
        

## HTTPResponse._flush_decoder {doc}

        Flushes the decoder. Should only be called if the decoder is actually
        being used.
        

## HTTPResponse._error_catcher {doc}

        Catch low-level python exceptions, instead re-raising urllib3
        variants, so that low-level exceptions are not leaked in the
        high-level api.

        On exit, release the connection back to the pool.
        

## HTTPResponse._error_catcher#try/try/except:SocketTimeout/raise:ReadTimeoutError {lead}
FIXME: Ideally we'd like to include the url in the ReadTimeoutError but
there is yet no clean way to get at it from this context.

## HTTPResponse._error_catcher#try/try/except:BaseSSLError/if:'read operation timed out' not in str(e) {lead}
FIXME: Is there a better way to differentiate between SSLErrors?

## HTTPResponse._error_catcher#try/try/except:BaseSSLError/if:'read operation timed out' not in str(e) {trail}
Defensive:

## HTTPResponse._error_catcher#try/try/except:BaseSSLError/if:'read operation timed out' not in str(e)/raise {lead}
This shouldn't happen but just in case we're missing an edge
case, let's avoid swallowing SSL errors.

## HTTPResponse._error_catcher#try/try/except:(HTTPException, SocketError)/raise:ProtocolError {lead}
This includes IncompleteRead.

## HTTPResponse._error_catcher#try/except:Exception/if:self._original_response and not self._original_response.isclosed() {lead}
The response may not be closed but we're not going to use it anymore
so close it now to ensure that the connection is released back to the pool.

## HTTPResponse._error_catcher#try/except:Exception/if:self._connection is not None {lead}
Closing the response may not actually be sufficient to close
everything, so if we have a hold of the connection close that
too.

## HTTPResponse.read {doc}

        Similar to :meth:`httplib.HTTPResponse.read`, but with two additional
        parameters: ``decode_content`` and ``cache_content``.

        :param amt:
            How much of the content to read. If specified, caching is skipped
            because it doesn't make sense to cache partial content as the full
            response.

        :param decode_content:
            If True, will attempt to decode the body based on the
            'content-encoding' header.

        :param cache_content:
            If True, will save the returned data such that the same result is
            returned despite of the state of the underlying file object. This
            is useful if you want the ``.data`` property to continue working
            after having ``.read()`` the file object. (Overridden if ``amt`` is
            set.)
        

## HTTPResponse.read#with:self._error_catcher()/if:amt is None/assign:data {lead}
cStringIO doesn't like amt=None

## HTTPResponse.read#with:self._error_catcher()/if:amt is None/else/if:amt != 0 and not data {trail}
Platform-specific: Buggy versions of Python.

## HTTPResponse.read#with:self._error_catcher()/if:amt is None/else/if:amt != 0 and not data/call:self._fp.close {lead}
Close the connection when no data is returned

This is redundant to what httplib/http.client _should_
already do.  However, versions of python released before
December 15, 2012 (http://bugs.python.org/issue16298) do
not properly close the connection in all cases. There is
no harm in redundantly calling close.

## HTTPResponse.stream {doc}

        A generator wrapper for the read() method. A call will block until
        ``amt`` bytes have been read from the connection or until the
        connection is closed.

        :param amt:
            How much of the content to read. The generator will return up to
            much data per iteration, but may return less. This is particularly
            likely when using compressed data. However, the empty string will
            never be returned.

        :param decode_content:
            If True, will attempt to decode the body based on the
            'content-encoding' header.
        

## HTTPResponse.from_httplib {doc}

        Given an :class:`httplib.HTTPResponse` instance ``r``, return a
        corresponding :class:`urllib3.response.HTTPResponse` object.

        Remaining parameters are passed to the HTTPResponse constructor, along
        with ``original_response=r``.
        

## HTTPResponse.from_httplib#if:not isinstance(headers, HTTPHeaderDict)/if:PY3 {trail}
Python 3

## HTTPResponse.from_httplib#if:not isinstance(headers, HTTPHeaderDict)/if:PY3/else {trail}
Python 2

## HTTPResponse.from_httplib#assign:strict {lead}
HTTPResponse objects in Python 3 don't have a .strict attribute

## HTTPResponse.getheaders {lead}
Backwards-compatibility methods for httplib.HTTPResponse

## HTTPResponse.close {lead}
Overrides from io.IOBase

## HTTPResponse.closed#if:self._fp is None/elif:hasattr(self._fp, 'isclosed') {trail}
Python 2

## HTTPResponse.readable#return {lead}
This method is required for `io` module compatibility.

## HTTPResponse.readinto#assign:temp {lead}
This method is required for `io` module compatibility.

## HTTPResponse._update_chunk_length#if:self.chunk_left is not None {lead}
First, we'll figure out length of a chunk and then
we'll try to read it from socket.

## HTTPResponse._update_chunk_length#try/except:ValueError/call:self.close {lead}
Invalid chunked protocol response, abort.

## HTTPResponse._handle_chunk#if:amt is None/call:self._fp._safe_read/arg:2 {trail}
Toss the CRLF at the end of the chunk.

## HTTPResponse._handle_chunk#if:amt is None/elif:amt == self.chunk_left/call:self._fp._safe_read/arg:2 {trail}
Toss the CRLF at the end of the chunk.

## HTTPResponse._handle_chunk#if:amt is None/else {trail}
amt > self.chunk_left

## HTTPResponse._handle_chunk#if:amt is None/else/call:self._fp._safe_read/arg:2 {trail}
Toss the CRLF at the end of the chunk.

## HTTPResponse.read_chunked {doc}

        Similar to :meth:`HTTPResponse.read`, but with an additional
        parameter: ``decode_content``.

        :param decode_content:
            If True, will attempt to decode the body based on the
            'content-encoding' header.
        

## HTTPResponse.read_chunked#if:not self.chunked {lead}
FIXME: Rewrite this method and make it a class with a better structured logic.

## HTTPResponse.read_chunked#if:self._original_response and is_response_to_head(self._original_response) {lead}
Don't bother reading the body of a HEAD request.

## HTTPResponse.read_chunked#with:self._error_catcher()/if:decode_content/assign:decoded {lead}
On CPython and PyPy, we should never need to flush the
decoder. However, on Jython we *might* need to, so
lets defensively do it anyway.

## HTTPResponse.read_chunked#with:self._error_catcher()/if:decode_content/if:decoded {trail}
Platform-specific: Jython.

## HTTPResponse.read_chunked#with:self._error_catcher()/while:True~2 {lead}
Chunk content ends with \r\n: discard it.

## HTTPResponse.read_chunked#with:self._error_catcher()/while:True~2/if:not line/break {lead}
Some sites may not end with '\r\n'.

## HTTPResponse.read_chunked#with:self._error_catcher()/if:self._original_response {lead}
We read everything; close the "file".
