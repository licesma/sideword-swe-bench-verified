---
style: plain
---

## GZipMiddleware {doc}

    This middleware compresses content if the browser allows gzip compression.
    It sets the Vary header accordingly, so that caches will base their storage
    on the Accept-Encoding header.
    

## GZipMiddleware.process_response#if:not response.streaming and len(response.content) < 200 {lead}
It's not worth attempting to compress really short responses.

## GZipMiddleware.process_response#if:response.has_header('Content-Encoding') {lead}
Avoid gzipping if we've already got a content-encoding.

## GZipMiddleware.process_response#if:response.streaming/assign:response.streaming_content {lead}
Delete the `Content-Length` header for streaming content, because
we won't know the compressed size until we stream it.

## GZipMiddleware.process_response#if:response.streaming/else/assign:compressed_content {lead}
Return the compressed content only if it's actually shorter.

## GZipMiddleware.process_response#assign:etag {lead}
If there is a strong ETag, make it weak to fulfill the requirements
of RFC 7232 section-2.1 while also allowing conditional request
matches on ETags.
