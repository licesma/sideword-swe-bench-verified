---
style: sphinx
---

## <module> {doc}

Compatibility code to be able to use `cookielib.CookieJar` with requests.

requests.utils imports from here, so be careful with imports.


## <module>#try/expr:threading {lead}
grr, pyflakes: this fixes "redefinition of unused 'threading'"

## MockRequest {doc}
Wraps a `requests.Request` to mimic a `urllib2.Request`.

    The code in `cookielib.CookieJar` expects this interface in order to correctly
    manage cookie policies, i.e., determine whether a cookie can be set, given the
    domains of the request and the cookie.

    The original request object is read-only. The client is responsible for collecting
    the new headers via `get_new_headers()` and interpreting them appropriately. You
    probably want `get_cookie_header`, defined below.
    

## MockRequest.get_full_url#if:not self._r.headers.get('Host') {lead}
Only return the response's URL if the user hadn't set the Host
header

## MockRequest.get_full_url#assign:host {lead}
If they did set it, retrieve it and reconstruct the expected domain

## MockRequest.get_full_url#return {lead}
Reconstruct the URL as we expect it

## MockRequest.add_header {doc}
cookielib has no legitimate use for this method; add it back if you find one.

## MockResponse {doc}
Wraps a `httplib.HTTPMessage` to mimic a `urllib.addinfourl`.

    ...what? Basically, expose the parsed HTTP headers from the server response
    the way `cookielib` expects to see them.
    

## MockResponse.__init__ {doc}
Make a MockResponse for `cookielib` to read.

        :param headers: a httplib.HTTPMessage or analogous carrying the headers
        

## extract_cookies_to_jar {doc}
Extract the cookies from the response into a CookieJar.

    :param jar: cookielib.CookieJar (not necessarily a RequestsCookieJar)
    :param request: our own requests.Request object
    :param response: urllib3.HTTPResponse object
    

## extract_cookies_to_jar#assign:req {lead}
the _original_response field is the wrapped httplib.HTTPResponse object,

## extract_cookies_to_jar#assign:res {lead}
pull out the HTTPMessage with the headers and put it in the mock:

## get_cookie_header {doc}
Produce an appropriate Cookie header string to be sent with `request`, or None.

## remove_cookie_by_name {doc}
Unsets a cookie by name, by default over all domains and paths.

    Wraps CookieJar.clear(), is O(n).
    

## CookieConflictError {doc}
There are two cookies that meet the criteria specified in the cookie jar.
    Use .get and .set and include domain and path args in order to be more specific.

## RequestsCookieJar {doc}
Compatibility class; is a cookielib.CookieJar, but exposes a dict
    interface.

    This is the CookieJar we create by default for requests and sessions that
    don't specify one, since some clients may expect response.cookies and
    session.cookies to support dict operations.

    Requests does not use the dict interface internally; it's just for
    compatibility with external client code. All requests code should work
    out of the box with externally provided instances of ``CookieJar``, e.g.
    ``LWPCookieJar`` and ``FileCookieJar``.

    Unlike a regular CookieJar, this class is pickleable.

    .. warning:: dictionary operations that are normally O(1) may be O(n).
    

## RequestsCookieJar.get {doc}
Dict-like get() that also supports optional domain and path args in
        order to resolve naming collisions from using one cookie jar over
        multiple domains.

        .. warning:: operation is O(n), not O(1).

## RequestsCookieJar.set {doc}
Dict-like set() that also supports optional domain and path args in
        order to resolve naming collisions from using one cookie jar over
        multiple domains.

## RequestsCookieJar.set#if:value is None {lead}
support client code that unsets cookies by assignment of a None value:

## RequestsCookieJar.iterkeys {doc}
Dict-like iterkeys() that returns an iterator of names of cookies
        from the jar. See itervalues() and iteritems().

## RequestsCookieJar.keys {doc}
Dict-like keys() that returns a list of names of cookies from the
        jar. See values() and items().

## RequestsCookieJar.itervalues {doc}
Dict-like itervalues() that returns an iterator of values of cookies
        from the jar. See iterkeys() and iteritems().

## RequestsCookieJar.values {doc}
Dict-like values() that returns a list of values of cookies from the
        jar. See keys() and items().

## RequestsCookieJar.iteritems {doc}
Dict-like iteritems() that returns an iterator of name-value tuples
        from the jar. See iterkeys() and itervalues().

## RequestsCookieJar.items {doc}
Dict-like items() that returns a list of name-value tuples from the
        jar. See keys() and values(). Allows client-code to call
        ``dict(RequestsCookieJar)`` and get a vanilla python dict of key value
        pairs.

## RequestsCookieJar.list_domains {doc}
Utility method to list all the domains in the jar.

## RequestsCookieJar.list_paths {doc}
Utility method to list all the paths in the jar.

## RequestsCookieJar.multiple_domains {doc}
Returns True if there are multiple domains in the jar.
        Returns False otherwise.

## RequestsCookieJar.multiple_domains#return {trail}
there is only one domain in jar

## RequestsCookieJar.get_dict {doc}
Takes as an argument an optional domain and path and returns a plain
        old Python dict of name-value pairs of cookies that meet the
        requirements.

## RequestsCookieJar.__getitem__ {doc}
Dict-like __getitem__() for compatibility with client code. Throws
        exception if there are more than one cookie with name. In that case,
        use the more explicit get() method instead.

        .. warning:: operation is O(n), not O(1).

## RequestsCookieJar.__setitem__ {doc}
Dict-like __setitem__ for compatibility with client code. Throws
        exception if there is already a cookie of that name in the jar. In that
        case, use the more explicit set() method instead.

## RequestsCookieJar.__delitem__ {doc}
Deletes a cookie given a name. Wraps ``cookielib.CookieJar``'s
        ``remove_cookie_by_name()``.

## RequestsCookieJar.update {doc}
Updates this jar with cookies from another CookieJar or dict-like

## RequestsCookieJar._find {doc}
Requests uses this method internally to get cookie values. Takes as
        args name and optional domain and path. Returns a cookie.value. If
        there are conflicting cookies, _find arbitrarily chooses one. See
        _find_no_duplicates if you want an exception thrown if there are
        conflicting cookies.

## RequestsCookieJar._find_no_duplicates {doc}
Both ``__get_item__`` and ``get`` call this function: it's never
        used elsewhere in Requests. Takes as args name and optional domain and
        path. Returns a cookie.value. Throws KeyError if cookie is not found
        and CookieConflictError if there are multiple cookies that match name
        and optionally domain and path.

## RequestsCookieJar._find_no_duplicates#for:cookie in iter(self)/if:cookie.name == name/if:domain is None or cookie.domain == domain/if:path is None or cookie.path == path/if:toReturn is not None {trail}
if there are multiple cookies that meet passed in criteria

## RequestsCookieJar._find_no_duplicates#for:cookie in iter(self)/if:cookie.name == name/if:domain is None or cookie.domain == domain/if:path is None or cookie.path == path/assign:toReturn {trail}
we will eventually return this as long as no cookie conflict

## RequestsCookieJar.__getstate__ {doc}
Unlike a normal CookieJar, this class is pickleable.

## RequestsCookieJar.__getstate__#call:state.pop {lead}
remove the unpickleable RLock object

## RequestsCookieJar.__setstate__ {doc}
Unlike a normal CookieJar, this class is pickleable.

## RequestsCookieJar.copy {doc}
Return a copy of this RequestsCookieJar.

## _copy_cookie_jar#if:hasattr(jar, 'copy')/return {lead}
We're dealing with an instance of RequestsCookieJar

## _copy_cookie_jar#assign:new_jar {lead}
We're dealing with a generic CookieJar instance

## create_cookie {doc}
Make a cookie from underspecified parameters.

    By default, the pair of `name` and `value` will be set for the domain ''
    and sent on every request (this is sometimes called a "supercookie").
    

## morsel_to_cookie {doc}
Convert a Morsel object into a Cookie containing the one k/v pair.

## cookiejar_from_dict {doc}
Returns a CookieJar from a key/value dictionary.

    :param cookie_dict: Dict of key/values to insert into CookieJar.
    :param cookiejar: (optional) A cookiejar to add the cookies to.
    :param overwrite: (optional) If False, will not replace cookies
        already in the jar with new ones.
    

## merge_cookies {doc}
Add cookies to cookiejar and returns a merged CookieJar.

    :param cookiejar: CookieJar object to add the cookies to.
    :param cookies: Dictionary or CookieJar object to be added.
    
