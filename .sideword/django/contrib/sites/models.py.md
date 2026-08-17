---
style: plain
---

## _simple_domain_name_validator {doc}

    Validate that the given value contains no whitespaces to prevent common
    typos.
    

## SiteManager._get_site_by_request#try/if:host not in SITE_CACHE {lead}
First attempt to look up the site by host with or without port.

## SiteManager._get_site_by_request#try/except:Site.DoesNotExist/assign:domain, port {lead}
Fallback to looking up site after stripping port from the host.

## SiteManager.get_current {doc}

        Return the current Site based on the SITE_ID in the project's settings.
        If SITE_ID isn't defined, return the site with domain matching
        request.get_host(). The ``Site`` object is cached the first time it's
        retrieved from the database.
        

## SiteManager.clear_cache {doc}
Clear the ``Site`` object cache.

## clear_site_cache {doc}

    Clear the cache (if primed) each time a site is saved or deleted.
    
