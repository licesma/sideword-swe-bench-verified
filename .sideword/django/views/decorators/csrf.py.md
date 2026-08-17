---
style: plain
---

## _EnsureCsrfToken._reject {lead}
Behave like CsrfViewMiddleware but don't reject requests or log warnings.

## _EnsureCsrfCookie.process_view#call:get_token {lead}
Force process_response to send the cookie

## csrf_exempt {doc}
Mark a view function as being exempt from the CSRF view protection.

## csrf_exempt.wrapped_view {lead}
view_func.csrf_exempt = True would also work, but decorators are nicer
if they don't have side effects, so return a new function.
