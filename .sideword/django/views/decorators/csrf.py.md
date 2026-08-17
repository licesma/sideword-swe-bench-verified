---
style: plain
---

## _EnsureCsrfToken._reject {lead}
We need this to behave just like the CsrfViewMiddleware, but not reject
requests or log warnings.

## _EnsureCsrfCookie.process_view#call:get_token {lead}
Forces process_response to send the cookie

## csrf_exempt {doc}

    Marks a view function as being exempt from the CSRF view protection.
    

## csrf_exempt.wrapped_view {lead}
We could just do view_func.csrf_exempt = True, but decorators
are nicer if they don't have side-effects, so we return a new
function.
