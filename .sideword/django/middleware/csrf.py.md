---
style: plain
---

## <module> {doc}

Cross Site Request Forgery Middleware.

This module provides a middleware that implements protection
against request forgeries from other sites.


## invalid_token_chars_re {lead}
This matches if any character is not in CSRF_ALLOWED_CHARS.

## REASON_INCORRECT_LENGTH {lead}
The reason strings below are for passing to InvalidTokenFormat. They are
phrases without a subject because they can be in reference to either the CSRF
cookie or non-cookie token.

## _get_failure_view {doc}
Return the view to be used for CSRF rejections.

## _mask_cipher_secret {doc}

    Given a secret (assumed to be a string of CSRF_ALLOWED_CHARS), generate a
    token by adding a mask and applying it to the secret.
    

## _unmask_cipher_token {doc}

    Given a token (assumed to be a string of CSRF_ALLOWED_CHARS, of length
    CSRF_TOKEN_LENGTH, and that its first half is a mask), use it to decrypt
    the second half to produce the original secret.
    

## _unmask_cipher_token#return/arg:chars[x - y] for x, y in pairs {trail}
Note negative values are ok

## _add_new_csrf_cookie {doc}
Generate a new random CSRF_COOKIE value, and add it to request.META.

## get_token {doc}

    Return the CSRF token required for a POST form. The token is an
    alphanumeric value. A new token is created if one is not already set.

    A side effect of calling this function is to make the csrf_protect
    decorator and the CsrfViewMiddleware add a CSRF cookie and a 'Vary: Cookie'
    header to the outgoing response.  For this reason, you may need to use this
    function lazily, as is done by the csrf context processor.
    

## get_token#if:'CSRF_COOKIE' in request.META/assign:request.META['CSRF_COOKIE_NEEDS_UPDATE'] {lead}
Since the cookie is being used, flag to send the cookie in
process_response() (even if the client already has it) in order to
renew the expiry timer.

## rotate_token {doc}

    Change the CSRF token in use for a request - should be done on login
    for security purposes.
    

## _sanitize_token#if:invalid_token_chars_re.search(token) {lead}
Make sure all characters are in CSRF_ALLOWED_CHARS.

## _sanitize_token#if:len(token) == CSRF_SECRET_LENGTH/return {lead}
Older Django versions set cookies to values of CSRF_SECRET_LENGTH
alphanumeric characters. For backwards compatibility, accept
such values as unmasked secrets.
It's easier to mask here and be consistent later, rather than add
different code paths in the checks, although that might be a tad more
efficient.

## _does_token_match#return {lead}
Assume both arguments are sanitized -- that is, strings of
length CSRF_TOKEN_LENGTH, all CSRF_ALLOWED_CHARS.

## CsrfViewMiddleware {doc}

    Require a present and correct csrfmiddlewaretoken for POST requests that
    have a CSRF cookie, and set an outgoing CSRF cookie.

    This middleware should be used in conjunction with the {% csrf_token %}
    template tag.
    

## CsrfViewMiddleware.allowed_origin_subdomains {doc}

        A mapping of allowed schemes to list of allowed netlocs, where all
        subdomains of the netloc are allowed.
        

## CsrfViewMiddleware._accept {lead}
The _accept and _reject methods currently only exist for the sake of the
requires_csrf_token decorator.

## CsrfViewMiddleware._accept#assign:request.csrf_processing_done {lead}
Avoid checking the request twice by adding a custom attribute to
request.  This will be relevant when both decorator and middleware
are used.

## CsrfViewMiddleware._get_token#if:settings.CSRF_USE_SESSIONS/else/assign:csrf_token {lead}
This can raise InvalidTokenFormat.

## CsrfViewMiddleware._get_token#if:settings.CSRF_USE_SESSIONS/else/if:csrf_token != cookie_token/assign:request.META['CSRF_COOKIE_NEEDS_UPDATE'] {lead}
Then the cookie token had length CSRF_SECRET_LENGTH, so flag
to replace it with the masked version.

## CsrfViewMiddleware._set_csrf_cookie#if:settings.CSRF_USE_SESSIONS/else/call:patch_vary_headers {lead}
Set the Vary header since content varies with the CSRF cookie.

## CsrfViewMiddleware._check_referer#if:'' in (referer.scheme, referer.netloc) {lead}
Make sure we have a valid URL for Referer.

## CsrfViewMiddleware._check_referer#if:referer.scheme != 'https' {lead}
Ensure that our Referer is also secure.

## CsrfViewMiddleware._check_referer#assign:good_referer {lead}
Allow matching the configured cookie domain.

## CsrfViewMiddleware._check_referer#if:good_referer is None/try {lead}
If no cookie domain is configured, allow matching the current
host:port exactly if it's permitted by ALLOWED_HOSTS.

## CsrfViewMiddleware._check_referer#if:good_referer is None/try/assign:good_referer {lead}
request.get_host() includes the port.

## CsrfViewMiddleware._bad_token_message#if:token_source != 'POST'/assign:header_name {lead}
Assume it is a settings.CSRF_HEADER_NAME value.

## CsrfViewMiddleware._check_token#try~1 {lead}
Access csrf_token via self._get_token() as rotate_token() may have
been called by an authentication middleware during the
process_request() phase.

## CsrfViewMiddleware._check_token#if:csrf_token is None/raise:RejectRequest {lead}
No CSRF cookie. For POST requests, we insist on a CSRF cookie,
and in this way we can avoid all CSRF attacks, including login
CSRF.

## CsrfViewMiddleware._check_token#assign:request_csrf_token {lead}
Check non-cookie token for match.

## CsrfViewMiddleware._check_token#if:request.method == 'POST'/try/except:UnreadablePostError/pass {lead}
Handle a broken connection before we've completed reading the
POST data. process_view shouldn't raise any exceptions, so
we'll ignore and serve the user a 403 (assuming they're still
listening, which they probably aren't because of the error).

## CsrfViewMiddleware._check_token#if:request_csrf_token == ''/try {lead}
Fall back to X-CSRFToken, to make things easier for AJAX, and
possible for PUT/DELETE.

## CsrfViewMiddleware.process_request#try/else/if:csrf_token is not None/assign:request.META['CSRF_COOKIE'] {lead}
Use same token next time.

## CsrfViewMiddleware.process_view#if:getattr(callback, 'csrf_exempt', False) {lead}
Wait until request.META["CSRF_COOKIE"] has been manipulated before
bailing out, so that get_token still works

## CsrfViewMiddleware.process_view#if:request.method in ('GET', 'HEAD', 'OPTIONS', 'TRACE') {lead}
Assume that anything not defined as 'safe' by RFC7231 needs protection

## CsrfViewMiddleware.process_view#if:getattr(request, '_dont_enforce_csrf_checks', False)/return {lead}
Mechanism to turn off CSRF checks for test suite. It comes after
the creation of CSRF cookies, so that everything else continues
to work exactly the same (e.g. cookies are sent, etc.), but
before any branches that call the _reject method.

## CsrfViewMiddleware.process_view#if:'HTTP_ORIGIN' in request.META {lead}
Reject the request if the Origin header doesn't match an allowed
value.

## CsrfViewMiddleware.process_view#if:'HTTP_ORIGIN' in request.META/elif:request.is_secure()/try {lead}
If the Origin header wasn't provided, reject HTTPS requests if
the Referer header doesn't match an allowed value.

Suppose user visits http://example.com/
An active network attacker (man-in-the-middle, MITM) sends a
POST form that targets https://example.com/detonate-bomb/ and
submits it via JavaScript.

The attacker will need to provide a CSRF cookie and token, but
that's no problem for a MITM and the session-independent secret
we're using. So the MITM can circumvent the CSRF protection. This
is true for any HTTP connection, but anyone using HTTPS expects
better! For this reason, for https://example.com/ we need
additional protection that treats http://example.com/ as
completely untrusted. Under HTTPS, Barth et al. found that the
Referer header is missing for same-domain requests in only about
0.2% of cases or less, so we can use strict Referer checking.

## CsrfViewMiddleware.process_response#if:request.META.get('CSRF_COOKIE_NEEDS_UPDATE')/assign:request.META['CSRF_COOKIE_NEEDS_UPDATE'] {lead}
Unset the flag to prevent _set_csrf_cookie() from being
unnecessarily called again in process_response() by other
instances of CsrfViewMiddleware. This can happen e.g. when both a
decorator and middleware are used. However,
CSRF_COOKIE_NEEDS_UPDATE is still respected in subsequent calls
e.g. in case rotate_token() is called in process_response() later
by custom middleware but before those subsequent calls.
