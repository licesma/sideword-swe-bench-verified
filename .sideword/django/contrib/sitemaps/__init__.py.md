---
style: plain
---

## ping_google {doc}

    Alerts Google that the sitemap for the current site has been updated.
    If sitemap_url is provided, it should be an absolute path to the sitemap
    for this site -- e.g., '/sitemap.xml'. If sitemap_url is not provided, this
    function will attempt to deduce it by using urls.reverse().
    

## ping_google#if:sitemap_url is None~1/try/assign:sitemap_url {lead}
First, try to get the "index" sitemap URL.

## ping_google#if:sitemap_url is None~1/try/except:NoReverseMatch/try/assign:sitemap_url {lead}
Next, try for the "global" sitemap URL.

## Sitemap.limit {lead}
This limit is defined by Google. See the index documentation at
http://www.sitemaps.org/protocol.html#index.

## Sitemap.protocol {lead}
If protocol is None, the URLs in the sitemap will use the protocol
with which the sitemap was requested.

## Sitemap.get_urls#if:self.protocol is not None {lead}
Determine protocol

## Sitemap.get_urls#if:site is None {lead}
Determine domain

## Sitemap._urls#assign:all_items_lastmod {trail}
track if all items have a lastmod

## GenericSitemap.items#return {lead}
Make sure to return a clone; we don't want premature evaluation.
