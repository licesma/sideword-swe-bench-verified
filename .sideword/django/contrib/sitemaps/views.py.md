---
style: plain
---

## sitemap#if:all_sites_lastmod and lastmod is not None/assign:response['Last-Modified'] {lead}
if lastmod is defined for all sites, set header so as
ConditionalGetMiddleware is able to send 304 NOT MODIFIED
