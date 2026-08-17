---
style: plain
---

## <module> {doc}

Cache middleware. If enabled, each Django-powered page will be cached based on
URL. The canonical way to enable cache middleware is to set
``UpdateCacheMiddleware`` as your first piece of middleware, and
``FetchFromCacheMiddleware`` as the last::

    MIDDLEWARE = [
        'django.middleware.cache.UpdateCacheMiddleware',
        ...
        'django.middleware.cache.FetchFromCacheMiddleware'
    ]

This is counter-intuitive, but correct: ``UpdateCacheMiddleware`` needs to run
last during the response phase, which processes middleware bottom-up;
``FetchFromCacheMiddleware`` needs to run last during the request phase, which
processes middleware top-down.

The single-class ``CacheMiddleware`` can be used for some simple sites.
However, if any other piece of middleware needs to affect the cache key, you'll
need to use the two-part ``UpdateCacheMiddleware`` and
``FetchFromCacheMiddleware``. This'll most often happen when you're using
Django's ``LocaleMiddleware``.

More details about how the caching works:

* Only GET or HEAD-requests with status code 200 are cached.

* The number of seconds each page is stored for is set by the "max-age" section
  of the response's "Cache-Control" header, falling back to the
  CACHE_MIDDLEWARE_SECONDS setting if the section was not found.

* This middleware expects that a HEAD request is answered with the same response
  headers exactly like the corresponding GET request.

* When a hit occurs, a shallow copy of the original response object is returned
  from process_request.

* Pages will be cached based on the contents of the request headers listed in
  the response's "Vary" header.

* This middleware also sets ETag, Last-Modified, Expires and Cache-Control
  headers on the response object.



## UpdateCacheMiddleware {doc}

    Response-phase cache middleware that updates the cache if the response is
    cacheable.

    Must be used as part of the two-part update/fetch cache middleware.
    UpdateCacheMiddleware must be the first piece of middleware in MIDDLEWARE
    so that it'll get called last during the response phase.
    

## UpdateCacheMiddleware.process_response {doc}
Set the cache, if needed.

## UpdateCacheMiddleware.process_response#if:not self._should_update_cache(request, response)/return {lead}
We don't need to update the cache, just return.

## UpdateCacheMiddleware.process_response#if:not request.COOKIES and response.cookies and has_vary_header(response, 'Cookie') {lead}
Don't cache responses that set a user-specific (and maybe security
sensitive) cookie in response to a cookie-less request.

## UpdateCacheMiddleware.process_response#if:'private' in response.get('Cache-Control', ()) {lead}
Don't cache a response with 'Cache-Control: private'

## UpdateCacheMiddleware.process_response#assign:timeout {lead}
Page timeout takes precedence over the "max-age" and the default
cache timeout.

## UpdateCacheMiddleware.process_response#if:timeout is None/assign:timeout {lead}
The timeout from the "max-age" section of the "Cache-Control"
header takes precedence over the default cache timeout.

## UpdateCacheMiddleware.process_response#if:timeout is None/if:timeout is None/elif:timeout == 0/return {lead}
max-age was set to 0, don't cache.

## FetchFromCacheMiddleware {doc}

    Request-phase cache middleware that fetches a page from the cache.

    Must be used as part of the two-part update/fetch cache middleware.
    FetchFromCacheMiddleware must be the last piece of middleware in MIDDLEWARE
    so that it'll get called last during the request phase.
    

## FetchFromCacheMiddleware.process_request {doc}

        Check whether the page is already cached and return the cached
        version if available.
        

## FetchFromCacheMiddleware.process_request#if:request.method not in ('GET', 'HEAD')/return {trail}
Don't bother checking the cache.

## FetchFromCacheMiddleware.process_request#assign:cache_key {lead}
try and get the cached GET response

## FetchFromCacheMiddleware.process_request#if:cache_key is None/return {trail}
No cache information available, need to rebuild.

## FetchFromCacheMiddleware.process_request#if:response is None and request.method == 'HEAD' {lead}
if it wasn't found and we are looking for a HEAD, try looking just for that

## FetchFromCacheMiddleware.process_request#if:response is None/return {trail}
No cache information available, need to rebuild.

## FetchFromCacheMiddleware.process_request#assign:request._cache_update_cache {lead}
hit, return cached response

## CacheMiddleware {doc}

    Cache middleware that provides basic behavior for many simple sites.

    Also used as the hook point for the cache decorator, which is generated
    using the decorator-from-middleware utility.
    

## CacheMiddleware.__init__#call:super().__init__/arg:get_response {post}
We need to differentiate between "provided, but using default value",
and "not provided". If the value is provided using a default, then
we fall back to system defaults. If it is not provided at all,
we need to use middleware defaults.
