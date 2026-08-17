---
style: plain
---

## CPointerBase {doc}

    Base class for objects that have a pointer access property
    that controls access to the underlying C pointer.
    

## CPointerBase._ptr {trail}
Initially the pointer is NULL.

## CPointerBase.ptr~1#if:self._ptr {lead}
Raise an exception if the pointer isn't valid so that NULL pointers
aren't passed to routines -- that's very bad.

## CPointerBase.ptr~2#if:not (ptr is None or isinstance(ptr, self.ptr_type)) {lead}
Only allow the pointer to be set with pointers of the compatible
type or None (NULL).

## CPointerBase.__del__ {doc}

        Free the memory used by the C++ object.
        

## CPointerBase.__del__#if:self.destructor and self._ptr/try/except:(AttributeError, ImportError, TypeError)/pass {trail}
Some part might already have been garbage collected
