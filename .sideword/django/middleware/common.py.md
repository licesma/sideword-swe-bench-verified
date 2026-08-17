---
style: plain
---

## CommonMiddleware {doc}

    "Common" middleware for taking care of some basic operations:

        - Forbids access to User-Agents in settings.DISALLOWED_USER_AGENTS

        - URL rewriting: Based on the APPEND_SLASH and PREPEND_WWW settings,
          this middleware appends missing slashes and/or prepends missing
          "www."s.

            - If APPEND_SLASH is set and the initial URL doesn't end with a
              slash, and it is not found in urlpatterns, a new URL is formed by
              appending a slash at the end. If this new URL is found in
              urlpatterns, then an HTTP-redirect is returned to this new URL;
              otherwise the initial URL is processed as usual.

          This behavior can be customized by subclassing CommonMiddleware and
          overriding the response_redirect_class attribute.

        - ETags: If the USE_ETAGS setting is set, ETags will be calculated from
          the entire page content and Not Modified responses will be returned
          appropriately. USE_ETAGS is deprecated in favor of
          ConditionalGetMiddleware.
    

## CommonMiddleware.process_request {doc}

        Check for denied User-Agents and rewrite the URL based on
        settings.APPEND_SLASH and settings.PREPEND_WWW
        

## CommonMiddleware.process_request#if:'HTTP_USER_AGENT' in request.META {lead}
Check for denied User-Agents

## CommonMiddleware.process_request#assign:host {lead}
Check for a redirect based on settings.PREPEND_WWW

## CommonMiddleware.process_request#if:self.should_redirect_with_slash(request) {lead}
Check if a slash should be appended

## CommonMiddleware.process_request#if:redirect_url or path != request.get_full_path() {lead}
Return a redirect if necessary

## CommonMiddleware.should_redirect_with_slash {doc}

        Return True if settings.APPEND_SLASH is True and appending a slash to
        the request path turns an invalid path into a valid one.
        

## CommonMiddleware.get_full_path_with_slash {doc}

        Return the full path of the request with a trailing slash appended.

        Raise a RuntimeError if settings.DEBUG is True and request.method is
        POST, PUT, or PATCH.
        

## CommonMiddleware.process_response {doc}

        Calculate the ETag, if needed.

        When the status code of the response is 404, it may redirect to a path
        with an appended slash if should_redirect_with_slash() returns True.
        

## CommonMiddleware.process_response#if:response.status_code == 404 {lead}
If the given URL is "Not Found", then check if we should redirect to
a path with a slash appended.

## CommonMiddleware.process_response#if:not response.streaming and not response.has_header('Content-Length') {lead}
Add the Content-Length header to non-streaming responses if not
already set.

## CommonMiddleware.needs_etag {doc}

        Return True if an ETag header should be added to response.
        

## BrokenLinkEmailsMiddleware.process_response {doc}

        Send broken link emails for relevant 404 NOT FOUND responses.
        

## BrokenLinkEmailsMiddleware.is_internal_request {doc}

        Returns True if the referring URL is the same domain as the current request.
        

## BrokenLinkEmailsMiddleware.is_internal_request#return {lead}
Different subdomains are treated as different domains.

## BrokenLinkEmailsMiddleware.is_ignorable_request {doc}

        Return True if the given request *shouldn't* notify the site managers
        according to project settings or in situations outlined by the inline
        comments.
        

## BrokenLinkEmailsMiddleware.is_ignorable_request#if:not referer {lead}
The referer is empty.

## BrokenLinkEmailsMiddleware.is_ignorable_request#if:settings.APPEND_SLASH and uri.endswith('/') and referer == uri[:-1] {lead}
APPEND_SLASH is enabled and the referer is equal to the current URL
without a trailing slash indicating an internal redirect.

## BrokenLinkEmailsMiddleware.is_ignorable_request#if:not self.is_internal_request(domain, referer) and '?' in referer {lead}
A '?' in referer is identified as a search engine source.

## BrokenLinkEmailsMiddleware.is_ignorable_request#assign:parsed_referer {lead}
The referer is equal to the current URL, ignoring the scheme (assumed
to be a poorly implemented bot).
