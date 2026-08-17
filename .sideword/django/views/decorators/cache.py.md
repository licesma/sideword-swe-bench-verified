---
style: plain
---

## cache_page {doc}

    Decorator for views that tries getting the page from the cache and
    populates the cache if the page isn't in the cache yet.

    The cache is keyed by the URL and some data from the headers.
    Additionally there is the key prefix that is used to distinguish different
    cache areas in a multi-site setup. You could use the
    get_current_site().domain, for example, as that is unique across a Django
    project.

    Additionally, all headers from the response's Vary header will be taken
    into account on caching -- just like the middleware does.
    

## cache_page#if:len(args) != 1 or callable(args[0]) {lead}
We also add some asserts to give better error messages in case people are
using other ways to call cache_page that no longer work.

## never_cache {doc}

    Decorator that adds headers to a response so that it will
    never be cached.
    
