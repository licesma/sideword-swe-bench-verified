---
style: plain
---

## <module> {doc}

Decorators for views based on HTTP headers.


## require_http_methods {doc}

    Decorator to make a view only accept particular request methods.  Usage::

        @require_http_methods(["GET", "POST"])
        def my_view(request):
            # I can assume now that only GET or POST requests make it this far
            # ...

    Note that request methods should be in uppercase.
    

## condition {doc}

    Decorator to support conditional retrieval (or change) for a view
    function.

    The parameters are callables to compute the ETag and last modified time for
    the requested resource, respectively. The callables are passed the same
    parameters as the view itself. The ETag function should return a string (or
    None if the resource doesn't exist), while the last_modified function
    should return a datetime object (or None if the resource doesn't exist).

    The ETag function should return a complete ETag, including quotes (e.g.
    '"etag"'), since that's the only way to distinguish between weak and strong
    ETags. If an unquoted ETag is returned (e.g. 'etag'), it will be converted
    to a strong ETag by adding quotes.

    This decorator will either pass control to the wrapped view function or
    return an HTTP 304 response (unmodified) or 412 response (precondition
    failed), depending upon the request method. In either case, the decorator
    will add the generated ETag and Last-Modified headers to the response if
    the headers aren't already set and if the request's method is safe.
    

## condition.decorator.inner.get_last_modified {lead}
Compute values (if any) for the requested resource.

## condition.decorator.inner#assign:res_etag~1 {lead}
The value from etag_func() could be quoted or unquoted.

## condition.decorator.inner#if:request.method in ('GET', 'HEAD') {lead}
Set relevant headers on the response if they don't already exist
and if the request method is safe.

## etag {lead}
Shortcut decorators for common cases based on ETag or Last-Modified only
