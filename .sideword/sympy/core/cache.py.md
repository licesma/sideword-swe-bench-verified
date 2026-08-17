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

## <module>#try/if:not hasattr(fastcache, '__version__') {lead}
the version attribute __version__ is not present for all versions

## <module>#try/if:not hasattr(fastcache, '__version__')/raise:ImportError {post}
ensure minimum required version of fastcache is present

## <module>#try/import:platform {lead}
Do not use fastcache if running under pypy

## __cacheit.func_wrapper.wrapper {lead}
wraps here does not propagate all the necessary info
for py2.7, use update_wrapper below

## __cacheit.func_wrapper~1#call:update_wrapper {lead}
Some versions of update_wrapper erroneously assign the final
function of the wrapper chain to __wrapped__, see
https://bugs.python.org/issue17482 .
To work around this, we need to call update_wrapper first, then
assign to wrapper.__wrapped__.

## <module>#try {post}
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
