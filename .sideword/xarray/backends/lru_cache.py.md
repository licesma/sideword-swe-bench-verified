---
style: numpy
---

## LRUCache {doc}
Thread-safe LRUCache based on an OrderedDict.

    All dict operations (__getitem__, __setitem__, __contains__) update the
    priority of the relevant key and take O(1) time. The dict is iterated over
    in order from the oldest to newest key, which means that a complete pass
    over the dict should not affect the order of any entries.

    When a new item is set and the maximum size of the cache is exceeded, the
    oldest item is dropped and called with ``on_evict(key, value)``.

    The ``maxsize`` property can be used to view or adjust the capacity of
    the cache, e.g., ``cache.maxsize = new_size``.
    

## LRUCache.__init__ {doc}

        Parameters
        ----------
        maxsize : int
            Integer maximum number of items to hold in the cache.
        on_evict: callable, optional
            Function to call like ``on_evict(key, value)`` when items are
            evicted.
        

## LRUCache.__getitem__#with:self._lock {lead}
record recent use of the key by moving it to the front of the list

## LRUCache._enforce_size_limit {doc}
Shrink the cache if necessary, evicting the oldest items.
        

## LRUCache.__setitem__#with:self._lock/if:key in self._cache/del:self._cache[key] {lead}
insert the new value at the end

## LRUCache.__setitem__#with:self._lock/if:key in self._cache/elif:self._maxsize/call:self._enforce_size_limit {lead}
make room if necessary

## LRUCache.__setitem__#with:self._lock/if:key in self._cache/elif:self._on_evict is not None/call:self._on_evict {lead}
not saving, immediately evict

## LRUCache.__iter__#return {lead}
create a list, so accessing the cache during iteration cannot change
the iteration order

## LRUCache.maxsize~1 {doc}
Maximum number of items can be held in the cache.

## LRUCache.maxsize~2 {doc}
Resize the cache, evicting the oldest items if necessary.
