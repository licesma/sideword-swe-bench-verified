---
style: plain
---

## <module> {doc}

Reimplementations of constructs introduced in later versions of Python than
we support. Also some functions that are needed SymPy-wide and are located
here for easy import.


## unicode {lead}
String / unicode compatibility

## get_function_code {lead}
Moved definitions

## <module>#if:PY3/else/assign:unicode {lead}
String / unicode compatibility

## <module>#if:PY3/else/assign:get_function_code {lead}
Moved definitions

## exec_ {doc}
Execute code in a namespace.

## unwrap {doc}
Get the object wrapped by *func*.

       Follows the chain of :attr:`__wrapped__` attributes returning the last
       object in the chain.

       *stop* is an optional callback accepting an object in the wrapper chain
       as its sole argument that allows the unwrapping to be terminated early if
       the callback returns a true value. If the callback never returns a true
       value, the last object in the chain is returned as usual. For example,
       :func:`signature` uses this to stop unwrapping if any object in the
       chain has a ``__signature__`` attribute defined.

       :exc:`ValueError` is raised if a cycle is encountered.

        

## unwrap#assign:f {trail}
remember the original func for error reporting

## unwrap#assign:memo/item:id(f)/arg:f {trail}
Memoise by id to tolerate non-hashable objects

## with_metaclass.metaclass {lead}
This requires a bit of explanation: the basic idea is to make a dummy
metaclass for one level of class instantiation that replaces itself with
the actual metaclass.
Code copied from the 'six' library.

## NotIterable {lead}
These are in here because telling if something is an iterable just by calling
hasattr(obj, "__iter__") behaves differently in Python 2 and Python 3.  In
particular, hasattr(str, "__iter__") is False in Python 2 and True in Python 3.
I think putting them here also makes it easier to use them in the core.

## NotIterable {doc}

    Use this as mixin when creating a class which is not supposed to
    return true when iterable() is called on its instances because
    calling list() on the instance, for example, would result in
    an infinite loop.
    

## <module>#try~1/except:ImportError {trail}
Python 2.7

## <module>#try~2/import:string {lead}
Python 2.7

## default_sort_key#if:iterable(item, exclude=string_types)/if:isinstance(item, dict)/else/assign:args {lead}
e.g. tuple, list

## default_sort_key#if:iterable(item, exclude=string_types)/if:unordered/assign:args {lead}
e.g. dict, set

## default_sort_key#if:iterable(item, exclude=string_types)/else/if:not isinstance(item, string_types)/try/except:SympifyError/pass {lead}
e.g. lambda x: x

## default_sort_key#if:iterable(item, exclude=string_types)/else/if:not isinstance(item, string_types)/try/else/if:isinstance(item, Basic)/return {lead}
e.g int -> Integer

## default_sort_key#if:iterable(item, exclude=string_types)/else/if:not isinstance(item, string_types)/try/else/if:isinstance(item, Basic) {post}
e.g. UndefinedFunction

## default_sort_key#if:iterable(item, exclude=string_types)/else/assign:cls_index, args {lead}
e.g. str

## _nodes {doc}

    A helper for ordered() which returns the node count of ``e`` which
    for Basic objects is the number of Basic nodes in the expression tree
    but for other objects is 1 (unless the object is an iterable or dict
    for which the sum of nodes is returned).
    

## _getenv {lead~1}
If HAS_GMPY is 0, no supported version of gmpy is available. Otherwise,
HAS_GMPY contains the major version number of gmpy; i.e. 1 for gmpy, and
2 for gmpy2.

## _getenv {lead~2}
Versions of gmpy prior to 1.03 do not work correctly with int(largempz)
For example, int(gmpy.mpz(2**256)) would raise OverflowError.
See issue 4980.

## _getenv {lead~3}
Minimum version of gmpy changed to 1.13 to allow a single code base to also
work with gmpy2.

## <module>#if:GROUND_TYPES != 'python'/if:GROUND_TYPES != 'gmpy1' {lead}
Don't try to import gmpy2 if ground types is set to gmpy1. This is
primarily intended for testing.

## SYMPY_INTS {lead}
SYMPY_INTS is a tuple containing the base types for valid integer types.

## <module>#import:collections~2 {lead}
lru_cache compatible with py2.7 copied directly from
  https://code.activestate.com/
  recipes/578078-py26-and-py30-backport-of-python-33s-lru-cache/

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

## lru_cache.decorating_function.wrapper~3#try {lead}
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

## lru_cache {post}
\## End of backported lru_cache

## <module>#if:sys.version_info[:2] >= (3, 3)/import:functools {lead}
3.2 has an lru_cache with an incompatible API

## <module>#try~3/except:ImportError {trail}
Python 2.7
