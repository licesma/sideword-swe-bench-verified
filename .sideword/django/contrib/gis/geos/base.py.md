---
style: plain
---

## GEOSBase {doc}

    Base object for GEOS objects that has a pointer access property
    that controls access to the underlying C pointer.
    

## GEOSBase._ptr {lead}
Initially the pointer is NULL.

## GEOSBase.ptr_type {lead}
Default allowed pointer type.

## GEOSBase._get_ptr {lead}
Pointer access property.

## GEOSBase._get_ptr#if:self._ptr {lead}
Raise an exception if the pointer isn't valid don't
want to be passing NULL pointers to routines --
that's very bad.

## GEOSBase._set_ptr#if:ptr is None or isinstance(ptr, self.ptr_type) {lead}
Only allow the pointer to be set with pointers of the
compatible type or None (NULL).

## GEOSBase.ptr {lead}
Property for controlling access to the GEOS object pointers.  Using
this raises an exception when the pointer is NULL, thus preventing
the C library from attempting to access an invalid memory location.
