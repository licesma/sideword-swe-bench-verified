---
style: plain
---

## ping_google {doc}

    Alert Google that the sitemap for the current site has been updated.
    If sitemap_url is provided, it should be an absolute path to the sitemap
    for this site -- e.g., '/sitemap.xml'. If sitemap_url is not provided, this
    function will attempt to deduce it by using urls.reverse().
    

## _get_sitemap_full_url#if:sitemap_url is None~1/try/assign:sitemap_url {lead}
First, try to get the "index" sitemap URL.

## _get_sitemap_full_url#if:sitemap_url is None~1/try/except:NoReverseMatch/try/assign:sitemap_url {lead}
Next, try for the "global" sitemap URL.

## Sitemap.limit {lead}
This limit is defined by Google. See the index documentation at
https://www.sitemaps.org/protocol.html#index.

## Sitemap.protocol {lead}
If protocol is None, the URLs in the sitemap will use the protocol
with which the sitemap was requested.

## Sitemap.i18n {lead}
Enables generating URLs for all languages.

## Sitemap.languages {lead}
Override list of languages to use.

## Sitemap.alternates {lead}
Enables generating alternate/hreflang links.

## Sitemap.x_default {lead}
Add an alternate/hreflang link with value 'x-default'.

## Sitemap._get#if:callable(attr)/if:self.i18n/assign:item, lang_code {lead}
Split the (item, lang_code) tuples again for the location,
priority, lastmod and changefreq method calls.

## Sitemap._items#if:self.i18n/assign:items {lead}
Create (item, lang_code) tuples for all items and languages.
This is necessary to paginate with all languages already considered.

## Sitemap._location#if:self.i18n/with:translation.override(force_lang_code or lang_code) {lead}
Activate language from item-tuple or forced one before calling location.

## Sitemap.get_protocol#if:self.protocol is None and protocol is None {lead}
Determine protocol

## Sitemap.get_protocol#return {lead}
RemovedInDjango50Warning: when the deprecation ends, replace 'http'
with 'https'.

## Sitemap.get_domain#if:site is None {lead}
Determine domain

## Sitemap._urls#assign:all_items_lastmod {trail}
track if all items have a lastmod

## GenericSitemap.items#return {lead}
Make sure to return a clone; we don't want premature evaluation.
