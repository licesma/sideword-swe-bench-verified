---
style: plain
---

## <module> {doc}

    sphinx.builders.linkcheck
    ~~~~~~~~~~~~~~~~~~~~~~~~~

    The CheckExternalLinksBuilder class.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## uri_re#arg:'([a-z]+:)?//' {trail}
matches to foo:// and // (a protocol relative URL)

## AnchorCheckParser {doc}
Specialized HTML parser that looks for a specific anchor.

## check_anchor {doc}
Reads HTML data from a response object `response` searching for `anchor`.
    Returns True if anchor was found, False otherwise.
    

## check_anchor#for:chunk in response.iter_content(chunk_size=4096, decode_unicode=True) {lead}
Read file in chunks. If we find a matching anchor, we break
the loop early in hopes not to have to download the whole thing.

## check_anchor#for:chunk in response.iter_content(chunk_size=4096, decode_unicode=True)/if:isinstance(chunk, bytes) {trail}
requests failed to decode

## check_anchor#for:chunk in response.iter_content(chunk_size=4096, decode_unicode=True)/if:isinstance(chunk, bytes)/assign:chunk {trail}
manually try to decode it

## CheckExternalLinksBuilder {doc}

    Checks for broken external links.
    

## CheckExternalLinksBuilder.init#call:socket.setdefaulttimeout {lead}
set a timeout for non-responding servers

## CheckExternalLinksBuilder.init#call:open(path.join(self.outdir, 'output.txt'), 'w').close {lead}
create output file

## CheckExternalLinksBuilder.init#call:open(path.join(self.outdir, 'output.json'), 'w').close {lead}
create JSON output file

## CheckExternalLinksBuilder.wqueue {lead}
create queues and worker threads

## CheckExternalLinksBuilder.check_thread.check_uri#if:'#' in uri {lead}
split off anchor

## CheckExternalLinksBuilder.check_thread.check_uri#try~1 {lead}
handle non-ASCII URIs

## CheckExternalLinksBuilder.check_thread.check_uri#for:pattern, auth_info in self.auth {lead}
Get auth info, if any

## CheckExternalLinksBuilder.check_thread.check_uri#assign:kwargs['headers'] {lead}
update request headers for the URL

## CheckExternalLinksBuilder.check_thread.check_uri#try~2/if:anchor and self.app.config.linkcheck_anchors/assign:response {lead}
Read the whole document and see if #anchor exists

## CheckExternalLinksBuilder.check_thread.check_uri#try~2/if:anchor and self.app.config.linkcheck_anchors/else/try/assign:response {lead}
try a HEAD request first, which should be easier on
the server and the network

## CheckExternalLinksBuilder.check_thread.check_uri#try~2/if:anchor and self.app.config.linkcheck_anchors/else/try/except:HTTPError/assign:response {lead}
retry with GET request if that fails, some servers
don't like HEAD requests.

## CheckExternalLinksBuilder.check_thread.check_uri#try~2/except:HTTPError/if:err.response.status_code == 401/return {lead}
We'll take "Unauthorized" as working.

## CheckExternalLinksBuilder.check_thread.check_uri#try~2/except:HTTPError/if:err.response.status_code == 401/elif:err.response.status_code == 503/return {lead}
We'll take "Service Unavailable" as ignored.

## CheckExternalLinksBuilder.check_thread.check_uri#if:response.url.rstrip('/') == req_url.rstrip('/')/else/if:response.history {lead}
history contains any redirects, get last

## CheckExternalLinksBuilder.check_thread.check#if:len(uri) == 0 or uri.startswith(('#', 'mailto:', 'tel:')) {lead}
check for various conditions without bothering the network

## CheckExternalLinksBuilder.check_thread.check#if:len(uri) == 0 or uri.startswith(('#', 'mailto:', 'tel:'))/elif:not uri.startswith(('http:', 'https:'))/if:uri_re.match(uri)/return {lead}
non supported URI schemes (ex. ftp)

## CheckExternalLinksBuilder.check_thread.check#for:_ in range(self.app.config.linkcheck_retries) {lead}
need to actually check the URI

## CheckExternalLinksBuilder.write_doc#for:refnode in doctree.traverse(nodes.reference) {lead}
reference nodes

## CheckExternalLinksBuilder.write_doc#for:imgnode in doctree.traverse(nodes.image) {lead}
image nodes

## setup#call:app.add_config_value~8 {lead}
Anchors starting with ! are ignored since they are
commonly used for dynamic pages
