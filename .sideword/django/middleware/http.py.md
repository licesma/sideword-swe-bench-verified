---
style: plain
---

## ConditionalGetMiddleware {doc}

    Handle conditional GET operations. If the response has an ETag or
    Last-Modified header and the request has If-None-Match or If-Modified-Since,
    replace the response with HttpNotModified. Add an ETag header if needed.
    

## ConditionalGetMiddleware.process_response#if:request.method != 'GET' {lead}
It's too late to prevent an unsafe request with a 412 response, and
for a HEAD request, the response body is always empty so computing
an accurate ETag isn't possible.

## ConditionalGetMiddleware.needs_etag {doc}
Return True if an ETag header should be added to response.
