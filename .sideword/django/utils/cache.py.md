---
style: plain
---

## <module> {doc}

This module contains helper functions for controlling caching. It does so by
managing the "Vary" header of responses. It includes functions to patch the
header of response objects directly and decorators that change functions to do
that header-patching themselves.

For information on the Vary header, see:

    https://tools.ietf.org/html/rfc7231#section-7.1.4

Essentially, the "Vary" HTTP header defines which headers a cache should take
into account when building its cache key. Requests with the same path but
different header content for headers named in "Vary" need to get different
cache keys to prevent delivery of wrong content.

An example: i18n middleware would need to distinguish caches by the
"Accept-language" header.


## patch_cache_control {doc}

    This function patches the Cache-Control header by adding all
    keyword arguments to it. The transformation is as follows:

    * All keyword parameter names are turned to lowercase, and underscores
      are converted to hyphens.
    * If the value of a parameter is True (exactly True, not just a
      true value), only the parameter name is added to the header.
    * All other parameters are added with their value, after applying
      str() to it.
    

## patch_cache_control#if:'max-age' in cc and 'max_age' in kwargs {lead}
If there's already a max-age header but we're being asked to set a new
max-age, use the minimum of the two ages. In practice this happens when
a decorator and a piece of middleware both operate on a given view.

## patch_cache_control#if:'private' in cc and 'public' in kwargs {lead}
Allow overriding private caching and vice versa

## get_max_age {doc}

    Returns the max-age from the response Cache-Control header as an integer
    (or ``None`` if it wasn't found or wasn't an integer.
    

## _not_modified#if:response/for:header in ('Cache-Control', 'Content-Location', 'Date', 'ETag', 'Expires', 'Last-Modified', 'Vary') {lead}
Preserve the headers required by Section 4.1 of RFC 7232, as well as
Last-Modified.

## _not_modified#if:response/assign:new_response.cookies {lead}
Preserve cookies as per the cookie specification: "If a proxy server
receives a response which contains a Set-cookie header, it should
propagate the Set-cookie header to the client, regardless of whether
the response was 304 (Not Modified) or 200 (OK).
https://curl.haxx.se/rfc/cookie_spec.html

## get_conditional_response#if:response and not (200 <= response.status_code < 300) {lead}
Only return conditional responses on successful requests.

## get_conditional_response#assign:if_match_etags {lead}
Get HTTP request headers.

## get_conditional_response#if:if_match_etags and not _if_match_passes(etag, if_match_etags) {lead}
Step 1 of section 6 of RFC 7232: Test the If-Match precondition.

## get_conditional_response#if:not if_match_etags and if_unmodified_since and not _if_unmodified_since_passes(last_modified, if_unmodified_since) {lead}
Step 2: Test the If-Unmodified-Since precondition.

## get_conditional_response#if:if_none_match_etags and not _if_none_match_passes(etag, if_none_match_etags) {lead}
Step 3: Test the If-None-Match precondition.

## get_conditional_response#if:not if_none_match_etags and if_modified_since and not _if_modified_since_passes(last_modified, if_modified_since) {lead}
Step 4: Test the If-Modified-Since precondition.

## get_conditional_response#return {lead}
Step 5: Test the If-Range precondition (not supported).
Step 6: Return original response since there isn't a conditional response.

## _if_match_passes {doc}

    Test the If-Match comparison as defined in section 3.1 of RFC 7232.
    

## _if_match_passes#if:not target_etag/return {lead}
If there isn't an ETag, then there can't be a match.

## _if_match_passes#if:not target_etag/elif:etags == ['*']/return {lead}
The existence of an ETag means that there is "a current
representation for the target resource", even if the ETag is weak,
so there is a match to '*'.

## _if_match_passes#if:not target_etag/elif:target_etag.startswith('W/')/return {lead}
A weak ETag can never strongly match another ETag.

## _if_match_passes#if:not target_etag/else/return {lead}
Since the ETag is strong, this will only return True if there's a
strong match.

## _if_unmodified_since_passes {doc}

    Test the If-Unmodified-Since comparison as defined in section 3.4 of
    RFC 7232.
    

## _if_none_match_passes {doc}

    Test the If-None-Match comparison as defined in section 3.2 of RFC 7232.
    

## _if_none_match_passes#if:not target_etag/return {lead}
If there isn't an ETag, then there isn't a match.

## _if_none_match_passes#if:not target_etag/elif:etags == ['*']/return {lead}
The existence of an ETag means that there is "a current
representation for the target resource", so there is a match to '*'.

## _if_none_match_passes#if:not target_etag/else/assign:target_etag {lead}
The comparison should be weak, so look for a match after stripping
off any weak indicators.

## _if_modified_since_passes {doc}

    Test the If-Modified-Since comparison as defined in section 3.3 of RFC 7232.
    

## patch_response_headers {doc}

    Add HTTP caching headers to the given HttpResponse: Expires and
    Cache-Control.

    Each header is only added if it isn't already set.

    cache_timeout is in seconds. The CACHE_MIDDLEWARE_SECONDS setting is used
    by default.
    

## patch_response_headers#if:cache_timeout < 0/assign:cache_timeout {trail}
Can't have max-age negative

## add_never_cache_headers {doc}

    Adds headers to a response to indicate that a page should never be cached.
    

## patch_vary_headers {doc}

    Adds (or updates) the "Vary" header in the given HttpResponse object.
    newheaders is a list of header names that should be in "Vary". Existing
    headers in "Vary" aren't removed.
    

## patch_vary_headers#if:response.has_header('Vary') {lead}
Note that we need to keep the original order intact, because cache
implementations may rely on the order of the Vary contents in, say,
computing an MD5 hash.

## patch_vary_headers#assign:existing_headers {lead}
Use .lower() here so we treat headers as case-insensitive.

## has_vary_header {doc}

    Checks to see if the response has a given header name in its Vary header.
    

## _i18n_cache_key_suffix {doc}
If necessary, adds the current locale or time zone to the cache key.

## _i18n_cache_key_suffix#if:settings.USE_I18N or settings.USE_L10N/assign:cache_key {lead}
first check if LocaleMiddleware or another middleware added
LANGUAGE_CODE to request, then fall back to the active language
which in turn can also fall back to settings.LANGUAGE_CODE

## _i18n_cache_key_suffix#if:settings.USE_TZ/assign:tz_name {lead}
The datetime module doesn't restrict the output of tzname().
Windows is known to use non-standard, locale-dependent names.
User-defined tzinfo classes may return absolutely anything.
Hence this paranoid conversion to create a valid cache key.

## _generate_cache_key {doc}
Returns a cache key from the headers given in the header list.

## _generate_cache_header_key {doc}
Returns a cache key for the header cache.

## get_cache_key {doc}

    Returns a cache key based on the request URL and query. It can be used
    in the request phase because it pulls the list of headers to take into
    account from the global URL registry and uses those to build a cache key
    to check against.

    If there is no headerlist stored, the page needs to be rebuilt, so this
    function returns None.
    

## learn_cache_key {doc}

    Learns what headers to take into account for some request URL from the
    response object. It stores those headers in a global URL registry so that
    later access to that URL will know what headers to take into account
    without building the response object itself. The headers are named in the
    Vary header of the response, but we want to prevent response generation.

    The list of headers to use for cache key generation is stored in the same
    cache as the pages themselves. If the cache ages some data out of the
    cache, this just means that we have to build the response once to get at
    the Vary header and so at the list of headers to use for the cache key.
    

## learn_cache_key#if:response.has_header('Vary')/assign:headerlist {lead}
If i18n or l10n are used, the generated cache key will be suffixed
with the current locale. Adding the raw value of Accept-Language is
redundant in that case and would result in storing the same content
under multiple keys in the cache. See #18191 for details.

## learn_cache_key#if:response.has_header('Vary')/else/call:cache.set {lead}
if there is no Vary header, we still need a cache key
for the request.build_absolute_uri()
