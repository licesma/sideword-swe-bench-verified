---
style: plain
---

## <module> {doc}
The CheckExternalLinksBuilder class.

## uri_re#arg:'([a-z]+:)?//' {trail}
matches to foo:// and // (a protocol relative URL)

## CheckExternalLinksBuilder {doc}

    Checks for broken external links.
    

## CheckExternalLinksBuilder.init#call:socket.setdefaulttimeout {lead}
set a timeout for non-responding servers

## HyperlinkCollector.run#for:refnode in self.document.findall(nodes.reference) {lead}
reference nodes

## HyperlinkCollector.run#for:imgnode in self.document.findall(nodes.image) {lead}
image nodes

## HyperlinkCollector.run#for:rawnode in self.document.findall(nodes.raw) {lead}
raw nodes

## HyperlinkAvailabilityCheckWorker {doc}
A worker class for checking the availability of hyperlinks.

## HyperlinkAvailabilityCheckWorker.run#while:True/try/assign:next_check {lead}
Refresh rate limit.
When there are many links in the queue, workers are all stuck waiting
for responses, but the builder keeps queuing. Links in the queue may
have been queued before rate limits were discovered.

## HyperlinkAvailabilityCheckWorker.run#while:True/if:next_check > time.time()/call:time.sleep {lead}
Sleep before putting message back in the queue to avoid
waking up other threads.

## HyperlinkAvailabilityCheckWorker._check#param:self {post}
check for various conditions without bothering the network

## HyperlinkAvailabilityCheckWorker._check#if:not uri.startswith(('http:', 'https:'))/if:uri_re.match(uri)/return {lead}
Non-supported URI schemes (ex. ftp)

## HyperlinkAvailabilityCheckWorker._check#assign:status, info, code {lead}
need to actually check the URI

## HyperlinkAvailabilityCheckWorker._check_uri#try {lead}
handle non-ASCII URIs

## HyperlinkAvailabilityCheckWorker._check_uri#for:pattern, auth_info in self.auth {lead}
Get auth info, if any

## HyperlinkAvailabilityCheckWorker._check_uri#assign:headers {lead}
update request headers for the URL

## HyperlinkAvailabilityCheckWorker._check_uri#assign:error_message {lead}
Linkcheck HTTP request logic:

- Attempt HTTP HEAD before HTTP GET unless page content is required.
- Follow server-issued HTTP redirects.
- Respect server-issued HTTP 429 back-offs.

## HyperlinkAvailabilityCheckWorker._check_uri#for:retrieval_method, kwargs in _retrieval_methods(self.check_anchors, anchor)/try/assign:status_code {lead}
Copy data we need from the (closed) response

## HyperlinkAvailabilityCheckWorker._check_uri#for:retrieval_method, kwargs in _retrieval_methods(self.check_anchors, anchor)/try/except:SSLError/return {lead}
SSL failure; report that the link is broken.

## HyperlinkAvailabilityCheckWorker._check_uri#for:retrieval_method, kwargs in _retrieval_methods(self.check_anchors, anchor)/try/except:(ConnectionError, TooManyRedirects)/assign:error_message {lead}
Servers drop the connection on HEAD requests, causing
ConnectionError.

## HyperlinkAvailabilityCheckWorker._check_uri#for:retrieval_method, kwargs in _retrieval_methods(self.check_anchors, anchor)/try/except:HTTPError/if:status_code == 401 {lead}
Unauthorised: the reference probably exists

## HyperlinkAvailabilityCheckWorker._check_uri#for:retrieval_method, kwargs in _retrieval_methods(self.check_anchors, anchor)/try/except:HTTPError/if:status_code == 429 {lead}
Rate limiting; back-off if allowed, or report failure otherwise

## HyperlinkAvailabilityCheckWorker._check_uri#for:retrieval_method, kwargs in _retrieval_methods(self.check_anchors, anchor)/try/except:HTTPError/if:status_code == 503 {lead}
Don't claim success/failure during server-side outages

## HyperlinkAvailabilityCheckWorker._check_uri#for:retrieval_method, kwargs in _retrieval_methods(self.check_anchors, anchor)/try/except:HTTPError/continue {lead}
For most HTTP failures, continue attempting alternate retrieval methods

## HyperlinkAvailabilityCheckWorker._check_uri#for:retrieval_method, kwargs in _retrieval_methods(self.check_anchors, anchor)/try/except:Exception/return {lead}
Unhandled exception (intermittent or permanent); report that
the link is broken.

## HyperlinkAvailabilityCheckWorker._check_uri#for:retrieval_method, kwargs in _retrieval_methods(self.check_anchors, anchor)/else/return {lead}
All available retrieval methods have been exhausted; report
that the link is broken.

## HyperlinkAvailabilityCheckWorker._check_uri#assign:netloc {lead}
Success; clear rate limits for the origin

## HyperlinkAvailabilityCheckWorker.limit_rate#if:retry_after/try/assign:delay {lead}
Integer: time to wait before next attempt.

## HyperlinkAvailabilityCheckWorker.limit_rate#if:retry_after/try/except:ValueError/try/assign:until {lead}
An HTTP-date: time of next attempt.

## HyperlinkAvailabilityCheckWorker.limit_rate#if:retry_after/try/except:ValueError/try/except:(TypeError, ValueError)/pass {lead}
TypeError: Invalid date format.
ValueError: Invalid date, e.g. Oct 52th.

## contains_anchor {doc}
Determine if an anchor is contained within an HTTP response.

## contains_anchor#for:chunk in response.iter_content(chunk_size=4096, decode_unicode=True) {lead}
Read file in chunks. If we find a matching anchor, we break
the loop early in hopes not to have to download the whole thing.

## contains_anchor#for:chunk in response.iter_content(chunk_size=4096, decode_unicode=True)/if:isinstance(chunk, bytes) {trail}
requests failed to decode

## contains_anchor#for:chunk in response.iter_content(chunk_size=4096, decode_unicode=True)/if:isinstance(chunk, bytes)/assign:chunk {trail}
manually try to decode it

## AnchorCheckParser {doc}
Specialised HTML parser that looks for a specific anchor.

## rewrite_github_anchor {doc}
Rewrite anchor name of the hyperlink to github.com

    The hyperlink anchors in github.com are dynamically generated.  This rewrites
    them before checking and makes them comparable.
    

## compile_linkcheck_allowed_redirects {doc}
Compile patterns in linkcheck_allowed_redirects to the regexp objects.

## compile_linkcheck_allowed_redirects#for:url, pattern in list(app.config.linkcheck_allowed_redirects.items())/try/finally/call:app.config.linkcheck_allowed_redirects.pop {lead}
Remove the original regexp-string

## setup#call:app.add_config_value~10 {lead}
Anchors starting with ! are ignored since they are
commonly used for dynamic pages

## setup#return {lead}
FIXME: Disable URL rewrite handler for github.com temporarily.
ref: https://github.com/sphinx-doc/sphinx/issues/9435
app.connect('linkcheck-process-uri', rewrite_github_anchor)
