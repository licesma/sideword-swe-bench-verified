---
style: plain
---

## <module>#try/except:ImportError/import:collections {lead}
backport of Python's 3.3 lru_cache, written by Raymond Hettinger and
licensed under MIT license, from:
<http://code.activestate.com/recipes/578078-py26-and-py30-backport-of-python-33s-lru-cache/>
Should be removed when Django only supports Python 3.2 and above.

## _make_key {doc}
Make a cache key from optionally typed positional and keyword arguments

## lru_cache {doc}
Least-recently-used cache decorator.

        If *maxsize* is set to None, the LRU features are disabled and the cache
        can grow without bound.

        If *typed* is True, arguments of different types will be cached separately.
        For example, f(3.0) and f(3) will be treated as distinct calls with
        distinct results.

        Arguments to the cached function must be hashable.

        View the cache statistics named tuple (hits, misses, maxsize, currsize) with
        f.cache_info().  Clear the cache and statistics with f.cache_clear().
        Access the underlying function with f.__wrapped__.

        See:  https://en.wikipedia.org/wiki/Cache_algorithms#Least_Recently_Used
        

## lru_cache.decorating_function {lead}
Users should only access the lru_cache through its public API:
      cache_info, cache_clear, and f.__wrapped__
The internals of the lru_cache are encapsulated for thread safety and
to allow the implementation to change (including a possible C version).

## lru_cache.decorating_function#assign:stats/item:0~1 {trail}
make statistics updateable non-locally

## lru_cache.decorating_function#assign:HITS, MISSES/item:0 {trail}
names for the stats fields

## lru_cache.decorating_function#assign:cache_get {trail}
bound method to lookup key or return None

## lru_cache.decorating_function#assign:_len {trail}
localize the global len() function

## lru_cache.decorating_function#assign:lock {trail}
because linkedlist updates aren't threadsafe

## lru_cache.decorating_function#assign:root {trail}
root of the circular doubly linked list

## lru_cache.decorating_function#assign:root[:]/item:root~1 {trail}
initialize by pointing to self

## lru_cache.decorating_function#assign:nonlocal_root/item:root {trail}
make updateable non-locally

## lru_cache.decorating_function#assign:PREV, NEXT, KEY, RESULT/item:0 {trail}
names for the link fields

## lru_cache.decorating_function.wrapper~1#assign:result {lead}
no caching, just do a statistics update after a successful call

## lru_cache.decorating_function.wrapper~2#assign:key {lead}
simple caching without ordering or size limit

## lru_cache.decorating_function.wrapper~2#assign:result~1/arg:key {trail}
root used here as a unique not-found sentinel

## lru_cache.decorating_function.wrapper~3#assign:key {lead}
size limited caching that tracks accesses by recency

## lru_cache.decorating_function.wrapper~3#with:lock~1/if:link is not None/assign:root, {lead}
record recent use of the key by moving it to the front of the list

## lru_cache.decorating_function.wrapper~3#with:lock~2/if:key in cache/pass {lead}
getting here means that this same key was added to the
cache while the lock was released.  since the link
update is already done, we need only return the
computed result and update the count of misses.

## lru_cache.decorating_function.wrapper~3#with:lock~2/if:key in cache/elif:_len(cache) >= maxsize/assign:oldroot {lead}
use the old root to store the new key and result

## lru_cache.decorating_function.wrapper~3#with:lock~2/if:key in cache/elif:_len(cache) >= maxsize/assign:root {lead}
empty the oldest link and make it the new root

## lru_cache.decorating_function.wrapper~3#with:lock~2/if:key in cache/elif:_len(cache) >= maxsize/del:cache[oldkey] {lead}
now update the cache dictionary for the new links

## lru_cache.decorating_function.wrapper~3#with:lock~2/if:key in cache/else/assign:last {lead}
put result in a new link at the front of the list

## lru_cache.decorating_function.cache_info {doc}
Report cache statistics

## lru_cache.decorating_function.cache_clear {doc}
Clear the cache and cache statistics
