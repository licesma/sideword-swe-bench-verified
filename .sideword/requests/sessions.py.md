---
style: sphinx
---

## <module> {doc}

requests.session
~~~~~~~~~~~~~~~~

This module provides a Session object to manage and persist settings across
requests (cookies, auth, proxies).



## <module>#import:.models~2 {lead}
formerly defined here, reexposed here for backward compatibility

## merge_setting {doc}

    Determines appropriate setting for a given request, taking into account the
    explicit setting on that request, and the setting in the session. If a
    setting is a dictionary, they will be merged together using `dict_class`
    

## merge_setting#if:not ( isinstance(session_setting, Mapping) and isinstance(request_setting, Mapping) ) {lead}
Bypass if not a dictionary (e.g. verify)

## merge_setting#assign:none_keys {lead}
Remove keys that are set to None. Extract keys first to avoid altering
the dictionary during iteration.

## merge_hooks {doc}

    Properly merges both requests and session hooks.

    This is necessary because when request_hooks == {'response': []}, the
    merge breaks Session hooks entirely.
    

## SessionRedirectMixin.resolve_redirects {doc}
Receives a Response. Returns a generator of Responses.

## SessionRedirectMixin.resolve_redirects#assign:hist {trail}
keep track of history

## SessionRedirectMixin.resolve_redirects#while:resp.is_redirect/if:i > 0/call:hist.append {lead}
Update history and keep track of redirects.

## SessionRedirectMixin.resolve_redirects#while:resp.is_redirect/try~1/expr:resp.content {trail}
Consume socket so it can be released

## SessionRedirectMixin.resolve_redirects#while:resp.is_redirect/call:resp.close {lead}
Release the connection back into the pool.

## SessionRedirectMixin.resolve_redirects#while:resp.is_redirect/if:url.startswith('//') {lead}
Handle redirection without scheme (see: RFC 1808 Section 4)

## SessionRedirectMixin.resolve_redirects#while:resp.is_redirect/assign:parsed {lead}
The scheme should be lower case...

## SessionRedirectMixin.resolve_redirects#while:resp.is_redirect/if:not parsed.netloc {lead}
Facilitate relative 'location' headers, as allowed by RFC 7231.
(e.g. '/path/to/resource' instead of 'http://domain.tld/path/to/resource')
Compliant with RFC3986, we percent encode the url.

## SessionRedirectMixin.resolve_redirects#while:resp.is_redirect/if:resp.is_permanent_redirect and req.url != prepared_request.url {lead}
Cache the url, unless it redirects to itself.

## SessionRedirectMixin.resolve_redirects#while:resp.is_redirect/if:resp.status_code == codes.see_other and method != 'HEAD' {lead}
http://tools.ietf.org/html/rfc7231#section-6.4.4

## SessionRedirectMixin.resolve_redirects#while:resp.is_redirect/if:resp.status_code == codes.found and method != 'HEAD' {lead}
Do what the browsers do, despite standards...
First, turn 302s into GETs.

## SessionRedirectMixin.resolve_redirects#while:resp.is_redirect/if:resp.status_code == codes.moved and method == 'POST' {lead}
Second, if a POST is responded to with a 301, turn it into a GET.
This bizarre behaviour is explained in Issue 1704.

## SessionRedirectMixin.resolve_redirects#while:resp.is_redirect/if:resp.status_code not in (codes.temporary_redirect, codes.permanent_redirect) {lead}
https://github.com/kennethreitz/requests/issues/1084

## SessionRedirectMixin.resolve_redirects#while:resp.is_redirect/call:extract_cookies_to_jar~1 {lead}
Extract any cookies sent on the response to the cookiejar
in the new request. Because we've mutated our copied prepared
request, use the old one that we haven't yet touched.

## SessionRedirectMixin.resolve_redirects#while:resp.is_redirect/assign:proxies {lead}
Rebuild auth and proxy information.

## SessionRedirectMixin.resolve_redirects#while:resp.is_redirect/assign:req {lead}
Override the original request.

## SessionRedirectMixin.rebuild_auth {doc}

        When being redirected we may want to strip authentication from the
        request to avoid leaking credentials. This method intelligently removes
        and reapplies authentication where possible to avoid credential loss.
        

## SessionRedirectMixin.rebuild_auth#if:'Authorization' in headers/assign:original_parsed {lead}
If we get redirected to a new host, we should strip out any
 authentication headers.

## SessionRedirectMixin.rebuild_auth#assign:new_auth {lead}
.netrc might have more auth for us on our new host.

## SessionRedirectMixin.rebuild_proxies {doc}

        This method re-evaluates the proxy configuration by considering the
        environment variables. If we are redirected to a URL covered by
        NO_PROXY, we strip the proxy configuration. Otherwise, we set missing
        proxy keys for this URL (in case they were stripped by a previous
        redirect).

        This method also replaces the Proxy-Authorization header where
        necessary.
        

## Session.headers {lead}
: A case-insensitive dictionary of headers to be sent on each
: :class:`Request <Request>` sent from this
: :class:`Session <Session>`.

## Session.auth {lead}
: Default Authentication tuple or object to attach to
: :class:`Request <Request>`.

## Session.proxies {lead}
: Dictionary mapping protocol or protocol and host to the URL of the proxy
: (e.g. {'http': 'foo.bar:3128', 'http://host.name': 'foo.bar:4012'}) to
: be used on each :class:`Request <Request>`.

## Session.hooks {lead}
: Event-handling hooks.

## Session.params {lead}
: Dictionary of querystring data to attach to each
: :class:`Request <Request>`. The dictionary values may be lists for
: representing multivalued query parameters.

## Session.stream {lead}
: Stream response content default.

## Session.verify {lead}
: SSL Verification default.

## Session.cert {lead}
: SSL certificate default.

## Session.max_redirects {lead}
: Maximum number of redirects allowed. If the request exceeds this
: limit, a :class:`TooManyRedirects` exception is raised.

## Session.trust_env {lead}
: Trust environment settings for proxy configuration, default
: authentication and similar.

## Session.cookies {lead}
: A CookieJar containing all currently outstanding cookies set on this
: session. By default it is a
: :class:`RequestsCookieJar <requests.cookies.RequestsCookieJar>`, but
: may be any other ``cookielib.CookieJar`` compatible object.

## Session.adapters {lead}
Default connection adapters.

## Session.redirect_cache {lead}
Only store 1000 redirects to prevent using infinite memory

## Session.prepare_request {doc}
Constructs a :class:`PreparedRequest <PreparedRequest>` for
        transmission and returns it. The :class:`PreparedRequest` has settings
        merged from the :class:`Request <Request>` instance and those of the
        :class:`Session`.

        :param request: :class:`Request` instance to prepare with this
            session's settings.
        

## Session.prepare_request#if:not isinstance(cookies, cookielib.CookieJar) {lead}
Bootstrap CookieJar.

## Session.prepare_request#assign:merged_cookies {lead}
Merge with session cookies

## Session.prepare_request#assign:auth {lead}
Set environment's basic authentication if not explicitly set.

## Session.request {doc}
Constructs a :class:`Request <Request>`, prepares it and sends it.
        Returns :class:`Response <Response>` object.

        :param method: method for the new :class:`Request` object.
        :param url: URL for the new :class:`Request` object.
        :param params: (optional) Dictionary or bytes to be sent in the query
            string for the :class:`Request`.
        :param data: (optional) Dictionary, bytes, or file-like object to send
            in the body of the :class:`Request`.
        :param json: (optional) json to send in the body of the
            :class:`Request`.
        :param headers: (optional) Dictionary of HTTP Headers to send with the
            :class:`Request`.
        :param cookies: (optional) Dict or CookieJar object to send with the
            :class:`Request`.
        :param files: (optional) Dictionary of ``'filename': file-like-objects``
            for multipart encoding upload.
        :param auth: (optional) Auth tuple or callable to enable
            Basic/Digest/Custom HTTP Auth.
        :param timeout: (optional) How long to wait for the server to send
            data before giving up, as a float, or a :ref:`(connect timeout,
            read timeout) <timeouts>` tuple.
        :type timeout: float or tuple
        :param allow_redirects: (optional) Set to True by default.
        :type allow_redirects: bool
        :param proxies: (optional) Dictionary mapping protocol or protocol and
            hostname to the URL of the proxy.
        :param stream: (optional) whether to immediately download the response
            content. Defaults to ``False``.
        :param verify: (optional) whether the SSL cert will be verified.
            A CA_BUNDLE path can also be provided. Defaults to ``True``.
        :param cert: (optional) if String, path to ssl client cert file (.pem).
            If Tuple, ('cert', 'key') pair.
        

## Session.request#assign:req {lead}
Create the Request.

## Session.request#assign:send_kwargs {lead}
Send the request.

## Session.get {doc}
Sends a GET request. Returns :class:`Response` object.

        :param url: URL for the new :class:`Request` object.
        :param \*\*kwargs: Optional arguments that ``request`` takes.
        

## Session.options {doc}
Sends a OPTIONS request. Returns :class:`Response` object.

        :param url: URL for the new :class:`Request` object.
        :param \*\*kwargs: Optional arguments that ``request`` takes.
        

## Session.head {doc}
Sends a HEAD request. Returns :class:`Response` object.

        :param url: URL for the new :class:`Request` object.
        :param \*\*kwargs: Optional arguments that ``request`` takes.
        

## Session.post {doc}
Sends a POST request. Returns :class:`Response` object.

        :param url: URL for the new :class:`Request` object.
        :param data: (optional) Dictionary, bytes, or file-like object to send in the body of the :class:`Request`.
        :param json: (optional) json to send in the body of the :class:`Request`.
        :param \*\*kwargs: Optional arguments that ``request`` takes.
        

## Session.put {doc}
Sends a PUT request. Returns :class:`Response` object.

        :param url: URL for the new :class:`Request` object.
        :param data: (optional) Dictionary, bytes, or file-like object to send in the body of the :class:`Request`.
        :param \*\*kwargs: Optional arguments that ``request`` takes.
        

## Session.patch {doc}
Sends a PATCH request. Returns :class:`Response` object.

        :param url: URL for the new :class:`Request` object.
        :param data: (optional) Dictionary, bytes, or file-like object to send in the body of the :class:`Request`.
        :param \*\*kwargs: Optional arguments that ``request`` takes.
        

## Session.delete {doc}
Sends a DELETE request. Returns :class:`Response` object.

        :param url: URL for the new :class:`Request` object.
        :param \*\*kwargs: Optional arguments that ``request`` takes.
        

## Session.send {doc}
Send a given PreparedRequest.

## Session.send#call:kwargs.setdefault~1 {lead}
Set defaults that the hooks can utilize to ensure they always have
the correct parameters to reproduce the previous request.

## Session.send#if:not isinstance(request, PreparedRequest) {lead}
It's possible that users might accidentally send a Request object.
Guard against that specific failure case.

## Session.send#assign:allow_redirects {lead}
Set up variables needed for resolve_redirects and dispatching of hooks

## Session.send#assign:adapter {lead}
Get the appropriate adapter to use

## Session.send#assign:start {lead}
Start time (approximately) of the request

## Session.send#assign:r~1 {lead}
Send the request

## Session.send#assign:r.elapsed {lead}
Total elapsed time of the request (approximately)

## Session.send#assign:r~2 {lead}
Response manipulation hooks

## Session.send#if:r.history {lead}
Persist cookies

## Session.send#if:r.history/for:resp in r.history {lead}
If the hooks create history then we want those cookies too

## Session.send#assign:gen {lead}
Redirect resolving generator.

## Session.send#assign:history {lead}
Resolve redirects if allowed.

## Session.send#if:history {lead}
Shuffle things around if there's history.

## Session.send#if:history/call:history.insert {lead}
Insert the first (original) request at the start

## Session.send#if:history/assign:r {lead}
Get the last request made

## Session.merge_environment_settings {doc}
Check the environment and merge it with some settings.

## Session.merge_environment_settings#if:self.trust_env {lead}
Gather clues from the surrounding environment.

## Session.merge_environment_settings#if:self.trust_env/assign:env_proxies {lead}
Set environment's proxies.

## Session.merge_environment_settings#if:self.trust_env/if:verify is True or verify is None {lead}
Look for requests environment configuration and be compatible
with cURL.

## Session.merge_environment_settings#assign:proxies {lead}
Merge all the kwargs.

## Session.get_adapter {doc}
Returns the appropriate connection adapter for the given URL.

## Session.get_adapter#raise:InvalidSchema {lead}
Nothing matches :-/

## Session.close {doc}
Closes all adapters and as such the session

## Session.mount {doc}
Registers a connection adapter to a prefix.

        Adapters are sorted in descending order by key length.

## session {doc}
Returns a :class:`Session` for context-management.
