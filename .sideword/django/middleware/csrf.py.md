---
style: plain
---

## <module> {doc}

Cross Site Request Forgery Middleware.

This module provides a middleware that implements protection
against request forgeries from other sites.


## _get_failure_view {doc}

    Returns the view to be used for CSRF rejections
    

## _salt_cipher_secret {doc}

    Given a secret (assumed to be a string of CSRF_ALLOWED_CHARS), generate a
    token by adding a salt and using it to encrypt the secret.
    

## _unsalt_cipher_token {doc}

    Given a token (assumed to be a string of CSRF_ALLOWED_CHARS, of length
    CSRF_TOKEN_LENGTH, and that its first half is a salt), use it to decrypt
    the second half to produce the original secret.
    

## _unsalt_cipher_token#assign:secret/arg:chars[x - y] for x, y in pairs {trail}
Note negative values are ok

## get_token {doc}

    Returns the CSRF token required for a POST form. The token is an
    alphanumeric value. A new token is created if one is not already set.

    A side effect of calling this function is to make the csrf_protect
    decorator and the CsrfViewMiddleware add a CSRF cookie and a 'Vary: Cookie'
    header to the outgoing response.  For this reason, you may need to use this
    function lazily, as is done by the csrf context processor.
    

## rotate_token {doc}

    Changes the CSRF token in use for a request - should be done on login
    for security purposes.
    

## _sanitize_token#if:re.search('[^a-zA-Z0-9]', force_text(token)) {lead}
Allow only ASCII alphanumerics

## _sanitize_token#if:re.search('[^a-zA-Z0-9]', force_text(token))/elif:len(token) == CSRF_SECRET_LENGTH/return {lead}
Older Django versions set cookies to values of CSRF_SECRET_LENGTH
alphanumeric characters. For backwards compatibility, accept
such values as unsalted secrets.
It's easier to salt here and be consistent later, rather than add
different code paths in the checks, although that might be a tad more
efficient.

## _compare_salted_tokens#return {lead}
Assume both arguments are sanitized -- that is, strings of
length CSRF_TOKEN_LENGTH, all CSRF_ALLOWED_CHARS.

## CsrfViewMiddleware {doc}

    Middleware that requires a present and correct csrfmiddlewaretoken
    for POST requests that have a CSRF cookie, and sets an outgoing
    CSRF cookie.

    This middleware should be used in conjunction with the csrf_token template
    tag.
    

## CsrfViewMiddleware._accept {lead}
The _accept and _reject methods currently only exist for the sake of the
requires_csrf_token decorator.

## CsrfViewMiddleware._accept#assign:request.csrf_processing_done {lead}
Avoid checking the request twice by adding a custom attribute to
request.  This will be relevant when both decorator and middleware
are used.

## CsrfViewMiddleware.process_view#try/else/if:csrf_token != cookie_token/assign:request.csrf_cookie_needs_reset {lead}
Cookie token needed to be replaced;
the cookie needs to be reset.

## CsrfViewMiddleware.process_view#try/else/assign:request.META['CSRF_COOKIE'] {lead}
Use same token next time.

## CsrfViewMiddleware.process_view#if:getattr(callback, 'csrf_exempt', False) {lead}
Wait until request.META["CSRF_COOKIE"] has been manipulated before
bailing out, so that get_token still works

## CsrfViewMiddleware.process_view#if:request.method not in ('GET', 'HEAD', 'OPTIONS', 'TRACE') {lead}
Assume that anything not defined as 'safe' by RFC7231 needs protection

## CsrfViewMiddleware.process_view#if:request.method not in ('GET', 'HEAD', 'OPTIONS', 'TRACE')/if:getattr(request, '_dont_enforce_csrf_checks', False)/return {lead}
Mechanism to turn off CSRF checks for test suite.
It comes after the creation of CSRF cookies, so that
everything else continues to work exactly the same
(e.g. cookies are sent, etc.), but before any
branches that call reject().

## CsrfViewMiddleware.process_view#if:request.method not in ('GET', 'HEAD', 'OPTIONS', 'TRACE')/if:request.is_secure()/assign:referer~1 {lead}
Suppose user visits http://example.com/
An active network attacker (man-in-the-middle, MITM) sends a
POST form that targets https://example.com/detonate-bomb/ and
submits it via JavaScript.

The attacker will need to provide a CSRF cookie and token, but
that's no problem for a MITM and the session-independent
secret we're using. So the MITM can circumvent the CSRF
protection. This is true for any HTTP connection, but anyone
using HTTPS expects better! For this reason, for
https://example.com/ we need additional protection that treats
http://example.com/ as completely untrusted. Under HTTPS,
Barth et al. found that the Referer header is missing for
same-domain requests in only about 0.2% of cases or less, so
we can use strict Referer checking.

## CsrfViewMiddleware.process_view#if:request.method not in ('GET', 'HEAD', 'OPTIONS', 'TRACE')/if:request.is_secure()/if:'' in (referer.scheme, referer.netloc) {lead}
Make sure we have a valid URL for Referer.

## CsrfViewMiddleware.process_view#if:request.method not in ('GET', 'HEAD', 'OPTIONS', 'TRACE')/if:request.is_secure()/if:referer.scheme != 'https' {lead}
Ensure that our Referer is also secure.

## CsrfViewMiddleware.process_view#if:request.method not in ('GET', 'HEAD', 'OPTIONS', 'TRACE')/if:request.is_secure()/if:settings.CSRF_COOKIE_DOMAIN is None {lead}
If there isn't a CSRF_COOKIE_DOMAIN, assume we need an exact
match on host:port. If not, obey the cookie rules.

## CsrfViewMiddleware.process_view#if:request.method not in ('GET', 'HEAD', 'OPTIONS', 'TRACE')/if:request.is_secure()/if:settings.CSRF_COOKIE_DOMAIN is None/assign:good_referer {lead}
request.get_host() includes the port.

## CsrfViewMiddleware.process_view#if:request.method not in ('GET', 'HEAD', 'OPTIONS', 'TRACE')/if:request.is_secure()/assign:good_hosts {lead}
Here we generate a list of all acceptable HTTP referers,
including the current host since that has been validated
upstream.

## CsrfViewMiddleware.process_view#if:request.method not in ('GET', 'HEAD', 'OPTIONS', 'TRACE')/if:csrf_token is None/return {lead}
No CSRF cookie. For POST requests, we insist on a CSRF cookie,
and in this way we can avoid all CSRF attacks, including login
CSRF.

## CsrfViewMiddleware.process_view#if:request.method not in ('GET', 'HEAD', 'OPTIONS', 'TRACE')/assign:request_csrf_token~1 {lead}
Check non-cookie token for match.

## CsrfViewMiddleware.process_view#if:request.method not in ('GET', 'HEAD', 'OPTIONS', 'TRACE')/if:request.method == "POST"/try/except:IOError/pass {lead}
Handle a broken connection before we've completed reading
the POST data. process_view shouldn't raise any
exceptions, so we'll ignore and serve the user a 403
(assuming they're still listening, which they probably
aren't because of the error).

## CsrfViewMiddleware.process_view#if:request.method not in ('GET', 'HEAD', 'OPTIONS', 'TRACE')/if:request_csrf_token == ""/assign:request_csrf_token {lead}
Fall back to X-CSRFToken, to make things easier for AJAX,
and possible for PUT/DELETE.

## CsrfViewMiddleware.process_response#call:response.set_cookie {lead}
Set the CSRF cookie even if it's already set, so we renew
the expiry timer.

## CsrfViewMiddleware.process_response#call:patch_vary_headers {lead}
Content varies with the CSRF cookie, so set the Vary header.
