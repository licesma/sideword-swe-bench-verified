---
style: plain
---

## AppEngineManager {doc}

    Connection manager for Google App Engine sandbox applications.

    This manager uses the URLFetch service directly instead of using the
    emulated httplib, and is subject to URLFetch limitations as described in
    the App Engine documentation here:

        https://cloud.google.com/appengine/docs/python/urlfetch

    Notably it will raise an AppEnginePlatformError if:
        * URLFetch is not available.
        * If you attempt to use this on GAEv2 (Managed VMs), as full socket
          support is available.
        * If a request size is more than 10 megabytes.
        * If a response size is more than 32 megabtyes.
        * If you use an unsupported request method such as OPTIONS.

    Beyond those cases, it will raise normal urllib3 errors.
    

## AppEngineManager.__exit__#return {lead}
Return False to re-raise any potential exceptions

## AppEngineManager.urlopen#if:http_response.get_redirect_location() and retries.raise_on_redirect and redirect {lead}
Check for redirect response

## AppEngineManager.urlopen#if:retries.is_forced_retry(method, status_code=http_response.status) {lead}
Check if we should retry the HTTP response.

## AppEngineManager._urlfetch_response_to_http_response#if:is_prod_appengine()/assign:content_encoding {lead}
Production GAE handles deflate encoding automatically, but does
not remove the encoding header.

## AppEngineManager._urlfetch_response_to_http_response#return/arg:body {lead}
In order for decoding to work, we must present the content as
a file-like object.

## AppEngineManager._get_absolute_timeout#if:timeout is Timeout.DEFAULT_TIMEOUT/return {trail}
5s is the default timeout for URLFetch.
