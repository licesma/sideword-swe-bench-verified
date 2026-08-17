---
style: plain
---

## <module> {doc}
Memcached cache backend

## BaseMemcachedCache.LibraryValueNotFoundException {lead}
The exception type to catch from the underlying library for a key
that was not found. This is a ValueError for python-memcache,
pylibmc.NotFound for pylibmc, and cmemcache will return None without
raising an exception.

## BaseMemcachedCache._cache {doc}

        Implements transparent thread-safe access to a memcached client.
        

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

## BaseMemcachedCache.make_key#return {lead}
Python 2 memcache requires the key to be a byte string.

## BaseMemcachedCache.set#if:not self._cache.set(key, value, self.get_backend_timeout(timeout))/call:self._cache.delete {lead}
make sure the key doesn't keep its old value in case of failure to set (memcached's 1MB limit)

## BaseMemcachedCache.close#call:self._cache.disconnect_all {lead}
Many clients don't clean up connections properly.

## BaseMemcachedCache.incr#if:delta < 0 {lead}
memcached doesn't support a negative delta

## BaseMemcachedCache.incr#try/except:self.LibraryValueNotFoundException {lead}
python-memcache responds to incr on non-existent keys by
raising a ValueError, pylibmc by raising a pylibmc.NotFound
and Cmemcache returns None. In all cases,
we should raise a ValueError though.

## BaseMemcachedCache.decr#if:delta < 0 {lead}
memcached doesn't support a negative delta

## BaseMemcachedCache.decr#try/except:self.LibraryValueNotFoundException {lead}
python-memcache responds to incr on non-existent keys by
raising a ValueError, pylibmc by raising a pylibmc.NotFound
and Cmemcache returns None. In all cases,
we should raise a ValueError though.

## MemcachedCache {doc}
An implementation of a cache binding using python-memcached

## PyLibMCCache {doc}
An implementation of a cache binding using pylibmc

## PyLibMCCache.__init__#assign:legacy_behaviors {lead}
The contents of `OPTIONS` was formerly only used to set the behaviors
attribute, but is now passed directly to the Client constructor. As such,
any options that don't match a valid keyword argument are removed and set
under the `behaviors` key instead, to maintain backwards compatibility.

## PyLibMCCache.close#pass {lead}
libmemcached manages its own connections. Don't call disconnect_all()
as it resets the failover state and creates unnecessary reconnects.
