---
style: sphinx
---

## <module> {doc}

requests.models
~~~~~~~~~~~~~~~

This module contains the primary objects that power Requests.


## REDIRECT_STATI {lead}
: The set of HTTP status codes that indicate an automatically
: processable redirect.

## REDIRECT_STATI#item:codes.moved {trail}
301

## REDIRECT_STATI#item:codes.found {trail}
302

## REDIRECT_STATI#item:codes.other {trail}
303

## REDIRECT_STATI#item:codes.temporary_redirect {trail}
307

## REDIRECT_STATI#item:codes.permanent_redirect {trail}
308

## RequestEncodingMixin.path_url {doc}
Build the path URL to use.

## RequestEncodingMixin._encode_params {doc}
Encode parameters in a piece of data.

        Will successfully encode parameters when passed as a dict or a list of
        2-tuples. Order is retained if data is a list of 2-tuples but arbitrary
        if parameters are supplied as a dict.
        

## RequestEncodingMixin._encode_files {doc}
Build the body for a multipart/form-data request.

        Will successfully encode files when passed as a dict or a list of
        2-tuples. Order is retained if data is a list of 2-tuples but arbitrary
        if parameters are supplied as a dict.

        

## RequestEncodingMixin._encode_files#for:field, val in fields/for:v in val/if:v is not None/if:not isinstance(v, bytes) {lead}
Don't call str() on bytestrings: in Py3 it all goes wrong.

## RequestEncodingMixin._encode_files#for:(k, v) in files/assign:ft {lead}
support for explicit filename

## RequestHooksMixin.register_hook {doc}
Properly register a hook.

## RequestHooksMixin.deregister_hook {doc}
Deregister a previously registered hook.
        Returns True if the hook existed, False if not.
        

## Request.__init__#assign:data {lead}
Default empty dicts for dict params.

## Request.prepare {doc}
Constructs a :class:`PreparedRequest <PreparedRequest>` for transmission and returns it.

## PreparedRequest.method {lead}
: HTTP verb to send to the server.

## PreparedRequest.url {lead}
: HTTP URL to send the request to.

## PreparedRequest.headers {lead}
: dictionary of HTTP headers.

## PreparedRequest._cookies {lead}
The `CookieJar` used to create the Cookie header will be stored here
after prepare_cookies is called

## PreparedRequest.body {lead}
: request body to send to the server.

## PreparedRequest.hooks {lead}
: dictionary of callback hooks, for internal usage.

## PreparedRequest.prepare {doc}
Prepares the entire request with the given parameters.

## PreparedRequest.prepare#call:self.prepare_hooks {lead~1}
Note that prepare_auth must be last to enable authentication schemes
such as OAuth to work on a fully prepared request.

## PreparedRequest.prepare#call:self.prepare_hooks {lead~2}
This MUST go after prepare_auth. Authenticators could add a hook

## PreparedRequest.prepare_method {doc}
Prepares the given HTTP method.

## PreparedRequest.prepare_url {doc}
Prepares the given HTTP URL.

## PreparedRequest.prepare_url#if:isinstance(url, bytes) {lead}
: Accept objects that have string representations.
: We're unable to blindly call unicode/str functions
: as this will include the bytestring indicator (b'')
: on python 3.x.
: https://github.com/kennethreitz/requests/pull/2238

## PreparedRequest.prepare_url#if:':' in url and not url.lower().startswith('http') {lead}
Don't do any URL preparation for non-HTTP schemes like `mailto`,
`data` etc to work around exceptions from `url_parse`, which
handles RFC 3986 only.

## PreparedRequest.prepare_url#try~1 {lead}
Support for unicode domain names and paths.

## PreparedRequest.prepare_url#try~2 {lead}
Only want to apply IDNA to the hostname

## PreparedRequest.prepare_url#assign:netloc~1 {lead}
Carefully reconstruct the network location

## PreparedRequest.prepare_url#if:not path {lead}
Bare domains aren't valid URLs.

## PreparedRequest.prepare_headers {doc}
Prepares the given HTTP headers.

## PreparedRequest.prepare_body {doc}
Prepares the given HTTP body data.

## PreparedRequest.prepare_body#assign:body {lead~1}
Check if file, fo, generator, iterator.
If not, run through normal process.

## PreparedRequest.prepare_body#assign:body {lead~2}
Nottin' on you.

## PreparedRequest.prepare_body#if:is_stream/else/if:files {lead}
Multi-part file uploads.

## PreparedRequest.prepare_body#if:is_stream/else/if:content_type and ('content-type' not in self.headers) {lead}
Add content-type if it wasn't explicitly provided.

## PreparedRequest.prepare_auth {doc}
Prepares the given HTTP auth data.

## PreparedRequest.prepare_auth#if:auth is None {lead}
If no Auth is explicitly provided, extract it from the URL first.

## PreparedRequest.prepare_auth#if:auth/if:isinstance(auth, tuple) and len(auth) == 2/assign:auth {lead}
special-case basic HTTP auth

## PreparedRequest.prepare_auth#if:auth/assign:r {lead}
Allow auth to make its changes.

## PreparedRequest.prepare_auth#if:auth/call:self.__dict__.update {lead}
Update self to reflect the auth changes.

## PreparedRequest.prepare_auth#if:auth/call:self.prepare_content_length {lead}
Recompute Content-Length

## PreparedRequest.prepare_cookies {doc}
Prepares the given HTTP cookie data.

        This function eventually generates a ``Cookie`` header from the
        given cookies using cookielib. Due to cookielib's design, the header
        will not be regenerated if it already exists, meaning this function
        can only be called once for the life of the
        :class:`PreparedRequest <PreparedRequest>` object. Any subsequent calls
        to ``prepare_cookies`` will have no actual effect, unless the "Cookie"
        header is removed beforehand.

## PreparedRequest.prepare_hooks {doc}
Prepares the given hooks.

## PreparedRequest.prepare_hooks#assign:hooks {lead}
hooks can be passed as None to the prepare method and to this
method. To prevent iterating over None, simply use an empty list
if hooks is False-y

## Response {doc}
The :class:`Response <Response>` object, which contains a
    server's response to an HTTP request.
    

## Response.status_code {lead}
: Integer Code of responded HTTP Status, e.g. 404 or 200.

## Response.headers {lead}
: Case-insensitive Dictionary of Response Headers.
: For example, ``headers['content-encoding']`` will return the
: value of a ``'Content-Encoding'`` response header.

## Response.raw {lead}
: File-like object representation of response (for advanced usage).
: Use of ``raw`` requires that ``stream=True`` be set on the request.
This requirement does not apply for use internally to Requests.

## Response.url {lead}
: Final URL location of Response.

## Response.encoding {lead}
: Encoding to decode with when accessing r.text.

## Response.history {lead}
: A list of :class:`Response <Response>` objects from
: the history of the Request. Any redirect responses will end
: up here. The list is sorted from the oldest to the most recent request.

## Response.reason {lead}
: Textual reason of responded HTTP Status, e.g. "Not Found" or "OK".

## Response.cookies {lead}
: A CookieJar of Cookies the server sent back.

## Response.elapsed {lead}
: The amount of time elapsed between sending the request
: and the arrival of the response (as a timedelta).
: This property specifically measures the time taken between sending
: the first byte of the request and finishing parsing the headers. It
: is therefore unaffected by consuming the response content or the
: value of the ``stream`` keyword argument.

## Response.request {lead}
: The :class:`PreparedRequest <PreparedRequest>` object to which this
: is a response.

## Response.__getstate__#if:not self._content_consumed {lead}
Consume everything; accessing the content attribute makes
sure the content has been fully read.

## Response.__setstate__#call:setattr~1 {lead}
pickled objects do not have .raw

## Response.__bool__ {doc}
Returns true if :attr:`status_code` is 'OK'.

## Response.__nonzero__ {doc}
Returns true if :attr:`status_code` is 'OK'.

## Response.__iter__ {doc}
Allows you to use a response as an iterator.

## Response.is_redirect {doc}
True if this Response is a well-formed HTTP redirect that could have
        been processed automatically (by :meth:`Session.resolve_redirects`).
        

## Response.is_permanent_redirect {doc}
True if this Response one of the permanent versions of redirect

## Response.apparent_encoding {doc}
The apparent encoding, provided by the chardet library

## Response.iter_content {doc}
Iterates over the response data.  When stream=True is set on the
        request, this avoids reading the content at once into memory for
        large responses.  The chunk size is the number of bytes it should
        read into memory.  This is not necessarily the length of each item
        returned as decoding can take place.

        If decode_unicode is True, content will be decoded using the best
        available encoding based on the response.
        

## Response.iter_content.generate#if:hasattr(self.raw, 'stream') {lead}
Special case for urllib3.

## Response.iter_content.generate#if:hasattr(self.raw, 'stream')/else/while:True {lead}
Standard file-like object.

## Response.iter_content#assign:reused_chunks {lead}
simulate reading small chunks of the content

## Response.iter_lines {doc}
Iterates over the response data, one line at a time.  When
        stream=True is set on the request, this avoids reading the
        content at once into memory for large responses.

        .. note:: This method is not reentrant safe.
        

## Response.content {doc}
Content of the response, in bytes.

## Response.content#if:self._content is False/try {lead}
Read the contents.

## Response.content#return {lead}
don't need to release the connection; that's been handled by urllib3
since we exhausted the data.

## Response.text {doc}
Content of the response, in unicode.

        If Response.encoding is None, encoding will be guessed using
        ``chardet``.

        The encoding of the response content is determined based solely on HTTP
        headers, following RFC 2616 to the letter. If you can take advantage of
        non-HTTP knowledge to make a better guess at the encoding, you should
        set ``r.encoding`` appropriately before accessing this property.
        

## Response.text#assign:content {lead}
Try charset from content-type

## Response.text#if:self.encoding is None {lead}
Fallback to auto-detected encoding.

## Response.text#try {lead}
Decode unicode from given encoding.

## Response.text#try/except:(LookupError, TypeError)/assign:content {lead}
A LookupError is raised if the encoding was not found which could
indicate a misspelling or similar mistake.

A TypeError can be raised if encoding is None

So we try blindly encoding.

## Response.json {doc}
Returns the json-encoded content of a response, if any.

        :param \*\*kwargs: Optional arguments that ``json.loads`` takes.
        

## Response.json#if:not self.encoding and len(self.content) > 3/assign:encoding {lead}
No encoding set. JSON RFC 4627 section 3 states we should expect
UTF-8, -16 or -32. Detect which one to use; If the detection or
decoding fails, fall back to `self.text` (using chardet to make
a best guess).

## Response.json#if:not self.encoding and len(self.content) > 3/if:encoding is not None/try/except:UnicodeDecodeError/pass {lead}
Wrong UTF codec detected; usually because it's not UTF-8
but some other 8-bit codec.  This is an RFC violation,
and the server didn't bother to tell us what codec *was*
used.

## Response.links {doc}
Returns the parsed header links of the response, if any.

## Response.links#assign:l {lead}
l = MultiDict()

## Response.raise_for_status {doc}
Raises stored :class:`HTTPError`, if one occurred.

## Response.close {doc}
Releases the connection back to the pool. Once this method has been
        called the underlying ``raw`` object must not be accessed again.

        *Note: Should not normally need to be called explicitly.*
        
