---
style: plain
---

## <module> {doc}
Memcached cache backend

## BaseMemcachedCache.LibraryValueNotFoundException {lead}
Exception type raised by the underlying client library for a
nonexistent key.

## BaseMemcachedCache._cache {doc}

        Implement transparent thread-safe access to a memcached client.
        

## BaseMemcachedCache.get_backend_timeout {doc}

        Memcached deals with long (> 30 days) timeouts in a special
        way. Call this function to obtain a safe value for your timeout.
        

## BaseMemcachedCache.get_backend_timeout#if:timeout is None/return {lead}
Using 0 in memcache sets a non-expiring timeout.

## BaseMemcachedCache.get_backend_timeout#if:timeout is None/elif:int(timeout) == 0/assign:timeout {lead}
Other cache backends treat 0 as set-and-expire. To achieve this
in memcache backends, a negative timeout must be passed.

## BaseMemcachedCache.get_backend_timeout#if:timeout > 2592000 {trail}
60*60*24*30, 30 days

## BaseMemcachedCache.get_backend_timeout#if:timeout > 2592000/assign:timeout {lead}
See https://github.com/memcached/memcached/wiki/Programming#expiration
"Expiration times can be set from 0, meaning "never expire", to
30 days. Any time higher than 30 days is interpreted as a Unix
timestamp date. If you want to expire an object on January 1st of
next year, this is how you do that."

This means that we have to switch to absolute timestamps.

## BaseMemcachedCache.set#if:not self._cache.set(key, value, self.get_backend_timeout(timeout))/call:self._cache.delete {lead}
make sure the key doesn't keep its old value in case of failure to set (memcached's 1MB limit)

## BaseMemcachedCache.close#call:self._cache.disconnect_all {lead}
Many clients don't clean up connections properly.

## BaseMemcachedCache.incr#if:delta < 0 {lead}
memcached doesn't support a negative delta

## BaseMemcachedCache.incr#try/except:self.LibraryValueNotFoundException {lead}
Normalize an exception raised by the underlying client library to
ValueError in the event of a nonexistent key when calling incr().

## BaseMemcachedCache.decr#if:delta < 0 {lead}
memcached doesn't support a negative delta

## BaseMemcachedCache.decr#try/except:self.LibraryValueNotFoundException {lead}
Normalize an exception raised by the underlying client library to
ValueError in the event of a nonexistent key when calling decr().

## MemcachedCache {doc}
An implementation of a cache binding using python-memcached

## MemcachedCache._missing_key {lead}
python-memcached doesn't support default values in get().
https://github.com/linsomniac/python-memcached/issues/159

## MemcachedCache.__init__#import:memcache {lead}
python-memcached ≥ 1.45 returns None for a nonexistent key in
incr/decr(), python-memcached < 1.45 raises ValueError.

## MemcachedCache.get#if:val is None {lead}
python-memcached doesn't support default values in get().
https://github.com/linsomniac/python-memcached/issues/159
Remove this method if that issue is fixed.

## MemcachedCache.delete#assign:key {lead}
python-memcached's delete() returns True when key doesn't exist.
https://github.com/linsomniac/python-memcached/issues/170
Call _deletetouch() without the NOT_FOUND in expected results.

## PyLibMCCache {doc}
An implementation of a cache binding using pylibmc

## PyLibMCCache.close#pass {lead}
libmemcached manages its own connections. Don't call disconnect_all()
as it resets the failover state and creates unnecessary reconnects.

## PyMemcacheCache {doc}
An implementation of a cache binding using pymemcache.
