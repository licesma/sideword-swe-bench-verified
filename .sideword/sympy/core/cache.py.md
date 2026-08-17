---
style: plain
---

## <module> {doc}
 Caching facility for SymPy 

## _cache {doc}
 List of cached functions 

## _cache.print_cache {doc}
print cache info

## _cache.clear_cache {doc}
clear cache content

## CACHE {lead}
global cache registry:

## print_cache {lead}
make clear and print methods available

## __cacheit {post}
\#######################################

## __cacheit_debug {doc}
cacheit + code to check cache consistency

## __cacheit_debug.func_wrapper.wrapper#assign:r1 {lead}
always call function itself and compare it with cached version

## __cacheit_debug.func_wrapper.wrapper#expr:hash(r1), hash(r2) {lead}
try to see if the result is immutable

this works because:

hash([1,2,3])         -> raise TypeError
hash({'a':1, 'b':2})  -> raise TypeError
hash((1,[2,3]))       -> raise TypeError

hash((1,2,3))         -> just computes the hash

## __cacheit_debug.func_wrapper.wrapper#if:r1 != r2 {lead}
also see if returned values are the same

## USE_CACHE {lead}
SYMPY_USE_CACHE=yes/no/debug

## scs {lead}
SYMPY_CACHE_SIZE=some_integer/None
special cases :
 SYMPY_CACHE_SIZE=0    -> No caching
 SYMPY_CACHE_SIZE=None -> Unbounded caching

## <module>#if:USE_CACHE == 'no'/elif:USE_CACHE == 'debug'/assign:cacheit/arg:SYMPY_CACHE_SIZE {trail}
a lot slower

## cached_property {doc}
Decorator to cache property method
