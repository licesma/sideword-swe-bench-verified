---
style: plain
---

## RedirectFallbackMiddleware.response_gone_class {lead}
Defined as class-level attributes to be subclassing-friendly.

## RedirectFallbackMiddleware.process_response#if:response.status_code != 404 {lead}
No need to check for a redirect for non-404 responses.

## RedirectFallbackMiddleware.process_response#return {lead}
No redirect was found. Return the response.
