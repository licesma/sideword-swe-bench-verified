---
style: plain
---

## <module> {doc}

Cached, database-backed sessions.


## SessionStore {doc}

    Implement cached, database backed sessions.
    

## SessionStore.load#try/except:Exception/assign:data {lead}
Some backends (e.g. memcache) raise an exception on invalid
cache keys. If this happens, reset the session. See #17810.

## SessionStore.flush {doc}

        Remove the current session data from the database and regenerate the
        key.
        
