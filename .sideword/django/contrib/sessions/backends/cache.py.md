---
style: plain
---

## SessionStore {doc}

    A cache-based session store.
    

## SessionStore.load#try/except:Exception/assign:session_data {lead}
Some backends (e.g. memcache) raise an exception on invalid
cache keys. If this happens, reset the session. See #17810.

## SessionStore.create#for:i in range(10000) {lead}
Because a cache can fail silently (e.g. memcache), we don't know if
we are failing to create a new session because of a key collision or
because the cache is missing. So we try for a (large) number of times
and then raise an exception. That's the risk you shoulder if using
cache backing.
