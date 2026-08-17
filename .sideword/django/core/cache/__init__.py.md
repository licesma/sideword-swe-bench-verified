---
style: plain
---

## <module> {doc}

Caching framework.

This package defines set of cache backends that all conform to a simple API.
In a nutshell, a cache is a set of values -- which can be any object that
may be pickled -- identified by string keys.  For the complete API, see
the abstract BaseCache class in django.core.cache.backends.base.

Client code should use the `cache` variable defined here to access the default
cache backend and look up non-default cache backends in the `caches` dict-like
object.

See docs/topics/cache.txt for information on the public API.


## _create_cache#try/try {lead}
Try to get the CACHES entry for the given backend name first

## _create_cache#try/try/except:KeyError/try/call:import_string {lead}
Trying to import the given backend, in case it's a dotted path

## CacheHandler {doc}

    A Cache Handler to manage access to Cache instances.

    Ensures only one instance of each alias exists per thread.
    

## DefaultCacheProxy {doc}

    Proxy access to the default Cache object's attributes.

    This allows the legacy `cache` object to be thread-safe using the new
    ``caches`` API.
    

## close_caches#for:cache in caches.all() {lead}
Some caches -- python-memcached in particular -- need to do a cleanup at the
end of a request cycle. If not implemented in a particular backend
cache.close is a no-op
