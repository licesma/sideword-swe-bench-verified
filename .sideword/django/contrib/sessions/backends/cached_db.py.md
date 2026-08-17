---
style: plain
---

## <module> {doc}

Cached, database-backed sessions.


## SessionStore {doc}

    Implements cached, database backed sessions.
    

## SessionStore.load#try/except:Exception/assign:data {lead}
Some backends (e.g. memcache) raise an exception on invalid
cache keys. If this happens, reset the session. See #17810.

## SessionStore.load#if:data is None/try {lead}
Duplicate DBStore.load, because we need to keep track
of the expiry date to set it properly in the cache.

## SessionStore.flush {doc}

        Removes the current session data from the database and regenerates the
        key.
        
