---
style: plain
---

## _simple_domain_name_validator {doc}

    Validates that the given value contains no whitespaces to prevent common
    typos.
    

## SiteManager._get_site_by_request#try/if:host not in SITE_CACHE {lead}
First attempt to look up the site by host with or without port.

## SiteManager._get_site_by_request#try/except:Site.DoesNotExist/assign:domain, port {lead}
Fallback to looking up site after stripping port from the host.

## SiteManager.get_current {doc}

        Returns the current Site based on the SITE_ID in the project's settings.
        If SITE_ID isn't defined, it returns the site with domain matching
        request.get_host(). The ``Site`` object is cached the first time it's
        retrieved from the database.
        

## SiteManager.clear_cache {doc}
Clears the ``Site`` object cache.

## clear_site_cache {doc}

    Clears the cache (if primed) each time a site is saved or deleted
    
