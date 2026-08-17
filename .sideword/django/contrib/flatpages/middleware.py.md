---
style: plain
---

## FlatpageFallbackMiddleware.process_response#if:response.status_code != 404/return {trail}
No need to check for a flatpage for non-404 responses.

## FlatpageFallbackMiddleware.process_response#try/except:Http404 {lead}
Return the original response if any errors happened. Because this
is a middleware, we can't assume the errors will be caught elsewhere.
