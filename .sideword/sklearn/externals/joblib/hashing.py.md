---
style: numpy
---

## <module> {doc}

Fast cryptographic hash of Python objects, with a special case for fast
hashing of numpy arrays.


## <module>#import:pickle {lead}
Author: Gael Varoquaux <gael dot varoquaux at normalesup dot org>
Copyright (c) 2009 Gael Varoquaux
License: BSD Style, 3 clauses.

## _ConsistentSet {doc}
 Class used to ensure the hash of Sets is preserved
        whatever the order of its items.
    

## _ConsistentSet.__init__#try {lead}
Forces order of elements in set to ensure consistent hash.

## _ConsistentSet._sequence {lead}
Trying first to order the set assuming the type of elements is
consistent and orderable.
This fails on python 3 when elements are unorderable
but we keep it in a try as it's faster.

## _ConsistentSet.__init__#try/except:(TypeError, decimal.InvalidOperation)/assign:self._sequence {lead}
If elements are unorderable, sorting them using their hash.
This is slower but works in any case.

## _MyHash {doc}
 Class used to hash objects that won't normally pickle 

## Hasher {doc}
 A subclass of pickler, to do cryptographic hashing, rather than
        pickling.
    

## Hasher.__init__#assign:protocol {lead}
By default we want a pickle protocol that only changes with
the major python version and not the minor one

## Hasher._hash {lead}
Initialise the hash obj

## Hasher.save#if:isinstance(obj, (types.MethodType, type({}.pop)))/if:hasattr(obj, '__func__') {lead}
the Pickler cannot pickle instance methods; here we decompose
them into components that make them uniquely identifiable

## Hasher.save#if:isinstance(obj, (types.MethodType, type({}.pop)))/if:type(inst) == type(pickle)/elif:inst is None/assign:obj {lead}
type(None) or type(module) do not pickle

## Hasher.memoize#if:isinstance(obj, _bytes_or_unicode) {lead}
We want hashing to be sensitive to value instead of reference.
For example we want ['aa', 'aa'] and ['aa', 'aaZ'[:2]]
to hash to the same value and that's why we disable memoization
for strings

## Hasher.save_global {lead}
The dispatch table of the pickler is not accessible in Python
3, as these lines are only bugware for IPython, we skip them.

## Hasher.save_global#assign:kwargs {lead}
We have to override this method in order to deal with objects
defined interactively in IPython that are not injected in
__main__

## Hasher.save_global#try/except:pickle.PicklingError/if:module == '__main__'/if:not hasattr(mod, my_name)/call:setattr {lead}
IPython doesn't inject the variables define
interactively in __main__

## Hasher#assign:dispatch[type(len)] {lead}
builtin

## Hasher#assign:dispatch[type(object)] {lead}
type

## Hasher#assign:dispatch[type(Pickler)] {lead}
classobj

## Hasher#assign:dispatch[type(pickle.dump)] {lead}
function

## Hasher._batch_setitems#try {lead}
forces order of keys in dict to ensure consistent hash.

## Hasher._batch_setitems#try/call:Pickler._batch_setitems {lead}
Trying first to compare dict assuming the type of keys is
consistent and orderable.
This fails on python 3 when keys are unorderable
but we keep it in a try as it's faster.

## Hasher._batch_setitems#try/except:TypeError/call:Pickler._batch_setitems {lead}
If keys are unorderable, sorting them using their hash. This is
slower but works in any case.

## Hasher.save_set#call:Pickler.save {lead}
forces order of items in Set to ensure consistent hash

## NumpyHasher {doc}
 Special case the hasher for when numpy is loaded.
    

## NumpyHasher.__init__ {doc}

            Parameters
            ----------
            hash_name: string
                The hash algorithm to be used
            coerce_mmap: boolean
                Make no difference between np.memmap and np.ndarray
                objects.
        

## NumpyHasher.__init__#import:numpy {lead}
delayed import of numpy, to avoid tight coupling

## NumpyHasher.save {doc}
 Subclass the save method, to hash ndarray subclass, rather
            than pickling them. Off course, this is a total abuse of
            the Pickler class.
        

## NumpyHasher.save#if:isinstance(obj, self.np.ndarray) and not obj.dtype.hasobject/if:obj.shape == () {lead}
Compute a hash of the object
The update function of the hash requires a c_contiguous buffer.

## NumpyHasher.save#if:isinstance(obj, self.np.ndarray) and not obj.dtype.hasobject/if:obj.shape == ()/assign:obj_c_contiguous {lead}
0d arrays need to be flattened because viewing them as bytes
raises a ValueError exception.

## NumpyHasher.save#if:isinstance(obj, self.np.ndarray) and not obj.dtype.hasobject/if:obj.shape == ()/else/assign:obj_c_contiguous {lead}
Cater for non-single-segment arrays: this creates a
copy, and thus aleviates this issue.
XXX: There might be a more efficient way of doing this

## NumpyHasher.save#if:isinstance(obj, self.np.ndarray) and not obj.dtype.hasobject/call:self._hash.update {lead}
memoryview is not supported for some dtypes, e.g. datetime64, see
https://github.com/numpy/numpy/issues/4983. The
workaround is to view the array as bytes before
taking the memoryview.

## NumpyHasher.save#if:isinstance(obj, self.np.ndarray) and not obj.dtype.hasobject/if:self.coerce_mmap and isinstance(obj, self.np.memmap) {lead}
We store the class, to be able to distinguish between
Objects with the same binary content, but different
classes.

## NumpyHasher.save#if:isinstance(obj, self.np.ndarray) and not obj.dtype.hasobject/if:self.coerce_mmap and isinstance(obj, self.np.memmap)/assign:klass {lead}
We don't make the difference between memmap and
normal ndarrays, to be able to reload previously
computed results with memmap.

## NumpyHasher.save#if:isinstance(obj, self.np.ndarray) and not obj.dtype.hasobject/if:self.coerce_mmap and isinstance(obj, self.np.memmap)/else {post}
We also return the dtype and the shape, to distinguish
different views on the same data with different dtypes.

## NumpyHasher.save#if:isinstance(obj, self.np.ndarray) and not obj.dtype.hasobject/assign:obj {lead}
The object will be pickled by the pickler hashed at the end.

## NumpyHasher.save#if:isinstance(obj, self.np.ndarray) and not obj.dtype.hasobject/elif:isinstance(obj, self.np.dtype)/assign:klass {lead}
Atomic dtype objects are interned by their default constructor:
np.dtype('f8') is np.dtype('f8')
This interning is not maintained by a
pickle.loads + pickle.dumps cycle, because __reduce__
uses copy=True in the dtype constructor. This
non-deterministic behavior causes the internal memoizer
of the hasher to generate different hash values
depending on the history of the dtype object.
To prevent the hash from being sensitive to this, we use
.descr which is a full (and never interned) description of
the array dtype according to the numpy doc.

## hash {doc}
 Quick calculation of a hash to identify uniquely Python objects
        containing numpy arrays.


        Parameters
        -----------
        hash_name: 'md5' or 'sha1'
            Hashing algorithm used. sha1 is supposedly safer, but md5 is
            faster.
        coerce_mmap: boolean
            Make no difference between np.memmap and np.ndarray
    
