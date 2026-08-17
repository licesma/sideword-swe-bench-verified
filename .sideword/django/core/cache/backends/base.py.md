---
style: plain
---

## <module> {doc}
Base Cache class.

## DEFAULT_TIMEOUT {lead}
Stub class to ensure not passing in a `timeout` argument results in
the default timeout

## MEMCACHE_MAX_KEY_LENGTH {lead}
Memcached does not accept keys longer than this.

## default_key_func {doc}

    Default function to generate keys.

    Constructs the key used by all other methods. By default it prepends
    the `key_prefix'. KEY_FUNCTION can be used to specify an alternate
    function with custom key making behavior.
    

## get_key_func {doc}

    Function to decide which key function to use.

    Defaults to ``default_key_func``.
    

## BaseCache.get_backend_timeout {doc}

        Returns the timeout value usable by this backend based upon the provided
        timeout.
        

## BaseCache.get_backend_timeout#if:timeout == DEFAULT_TIMEOUT/elif:timeout == 0/assign:timeout {lead}
ticket 21147 - avoid time.time() related precision issues

## BaseCache.make_key {doc}
Constructs the key used by all other methods. By default it
        uses the key_func to generate a key (which, by default,
        prepends the `key_prefix' and 'version'). A different key
        function can be provided at the time of cache construction;
        alternatively, you can subclass the cache backend to provide
        custom key making behavior.
        

## BaseCache.add {doc}

        Set a value in the cache if the key does not already exist. If
        timeout is given, that timeout will be used for the key; otherwise
        the default cache timeout will be used.

        Returns True if the value was stored, False otherwise.
        

## BaseCache.get {doc}

        Fetch a given key from the cache. If the key does not exist, return
        default, which itself defaults to None.
        

## BaseCache.set {doc}

        Set a value in the cache. If timeout is given, that timeout will be
        used for the key; otherwise the default cache timeout will be used.
        

## BaseCache.delete {doc}

        Delete a key from the cache, failing silently.
        

## BaseCache.get_many {doc}

        Fetch a bunch of keys from the cache. For certain backends (memcached,
        pgsql) this can be *much* faster when fetching multiple values.

        Returns a dict mapping each key in keys to its value. If the given
        key is missing, it will be missing from the response dict.
        

## BaseCache.get_or_set {doc}

        Fetch a given key from the cache. If the key does not exist,
        the key is added and set to the default value. The default value can
        also be any callable. If timeout is given, that timeout will be used
        for the key; otherwise the default cache timeout will be used.

        Return the value of the key stored or retrieved.
        

## BaseCache.get_or_set#if:val is None and default is not None/return {lead}
Fetch the value again to avoid a race condition if another caller
added a value between the first get() and the add() above.

## BaseCache.has_key {doc}

        Returns True if the key is in the cache and has not expired.
        

## BaseCache.incr {doc}

        Add delta to value in the cache. If the key does not exist, raise a
        ValueError exception.
        

## BaseCache.decr {doc}

        Subtract delta from value in the cache. If the key does not exist, raise
        a ValueError exception.
        

## BaseCache.__contains__ {doc}

        Returns True if the key is in the cache and has not expired.
        

## BaseCache.__contains__#return {lead}
This is a separate method, rather than just a copy of has_key(),
so that it always has the same functionality as has_key(), even
if a subclass overrides it.

## BaseCache.set_many {doc}

        Set a bunch of values in the cache at once from a dict of key/value
        pairs.  For certain backends (memcached), this is much more efficient
        than calling set() multiple times.

        If timeout is given, that timeout will be used for the key; otherwise
        the default cache timeout will be used.
        

## BaseCache.delete_many {doc}

        Delete a bunch of values in the cache at once. For certain backends
        (memcached), this is much more efficient than calling delete() multiple
        times.
        

## BaseCache.clear {doc}
Remove *all* values from the cache at once.

## BaseCache.validate_key {doc}

        Warn about keys that would not be portable to the memcached
        backend. This encourages (but does not force) writing backend-portable
        cache code.
        

## BaseCache.incr_version {doc}
Adds delta to the cache version for the supplied key. Returns the
        new version.
        

## BaseCache.decr_version {doc}
Subtracts delta from the cache version for the supplied key. Returns
        the new version.
        

## BaseCache.close {doc}
Close the cache connection
