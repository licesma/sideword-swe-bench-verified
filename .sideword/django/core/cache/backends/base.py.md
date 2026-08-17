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

    Construct the key used by all other methods. By default, prepend
    the `key_prefix`. KEY_FUNCTION can be used to specify an alternate
    function with custom key making behavior.
    

## get_key_func {doc}

    Function to decide which key function to use.

    Default to ``default_key_func``.
    

## BaseCache.get_backend_timeout {doc}

        Return the timeout value usable by this backend based upon the provided
        timeout.
        

## BaseCache.get_backend_timeout#if:timeout == DEFAULT_TIMEOUT/elif:timeout == 0/assign:timeout {lead}
ticket 21147 - avoid time.time() related precision issues

## BaseCache.make_key {doc}

        Construct the key used by all other methods. By default, use the
        key_func to generate a key (which, by default, prepends the
        `key_prefix' and 'version'). A different key function can be provided
        at the time of cache construction; alternatively, you can subclass the
        cache backend to provide custom key making behavior.
        

## BaseCache.validate_key {doc}

        Warn about keys that would not be portable to the memcached
        backend. This encourages (but does not force) writing backend-portable
        cache code.
        

## BaseCache.make_and_validate_key {doc}
Helper to make and validate keys.

## BaseCache.add {doc}

        Set a value in the cache if the key does not already exist. If
        timeout is given, use that timeout for the key; otherwise use the
        default cache timeout.

        Return True if the value was stored, False otherwise.
        

## BaseCache.get {doc}

        Fetch a given key from the cache. If the key does not exist, return
        default, which itself defaults to None.
        

## BaseCache.set {doc}

        Set a value in the cache. If timeout is given, use that timeout for the
        key; otherwise use the default cache timeout.
        

## BaseCache.touch {doc}

        Update the key's expiry time using timeout. Return True if successful
        or False if the key does not exist.
        

## BaseCache.delete {doc}

        Delete a key from the cache and return whether it succeeded, failing
        silently.
        

## BaseCache.get_many {doc}

        Fetch a bunch of keys from the cache. For certain backends (memcached,
        pgsql) this can be *much* faster when fetching multiple values.

        Return a dict mapping each key in keys to its value. If the given
        key is missing, it will be missing from the response dict.
        

## BaseCache.aget_many {doc}
See get_many().

## BaseCache.get_or_set {doc}

        Fetch a given key from the cache. If the key does not exist,
        add the key and set it to the default value. The default value can
        also be any callable. If timeout is given, use that timeout for the
        key; otherwise use the default cache timeout.

        Return the value of the key stored or retrieved.
        

## BaseCache.get_or_set#if:val is self._missing_key/return {lead}
Fetch the value again to avoid a race condition if another caller
added a value between the first get() and the add() above.

## BaseCache.aget_or_set {doc}
See get_or_set().

## BaseCache.aget_or_set#if:val is self._missing_key/return {lead}
Fetch the value again to avoid a race condition if another caller
added a value between the first aget() and the aadd() above.

## BaseCache.has_key {doc}

        Return True if the key is in the cache and has not expired.
        

## BaseCache.incr {doc}

        Add delta to value in the cache. If the key does not exist, raise a
        ValueError exception.
        

## BaseCache.aincr {doc}
See incr().

## BaseCache.decr {doc}

        Subtract delta from value in the cache. If the key does not exist, raise
        a ValueError exception.
        

## BaseCache.__contains__ {doc}

        Return True if the key is in the cache and has not expired.
        

## BaseCache.__contains__#return {lead}
This is a separate method, rather than just a copy of has_key(),
so that it always has the same functionality as has_key(), even
if a subclass overrides it.

## BaseCache.set_many {doc}

        Set a bunch of values in the cache at once from a dict of key/value
        pairs.  For certain backends (memcached), this is much more efficient
        than calling set() multiple times.

        If timeout is given, use that timeout for the key; otherwise use the
        default cache timeout.

        On backends that support it, return a list of keys that failed
        insertion, or an empty list if all keys were inserted successfully.
        

## BaseCache.delete_many {doc}

        Delete a bunch of values in the cache at once. For certain backends
        (memcached), this is much more efficient than calling delete() multiple
        times.
        

## BaseCache.clear {doc}
Remove *all* values from the cache at once.

## BaseCache.incr_version {doc}

        Add delta to the cache version for the supplied key. Return the new
        version.
        

## BaseCache.aincr_version {doc}
See incr_version().

## BaseCache.decr_version {doc}

        Subtract delta from the cache version for the supplied key. Return the
        new version.
        

## BaseCache.close {doc}
Close the cache connection
