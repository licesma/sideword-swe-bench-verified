---
style: plain
---

## GDALBase {doc}

    Base object for GDAL objects that has a pointer access property
    that controls access to the underlying C pointer.
    

## GDALBase._ptr {lead}
Initially the pointer is NULL.

## GDALBase.ptr_type {lead}
Default allowed pointer type.

## GDALBase._get_ptr {lead}
Pointer access property.

## GDALBase._get_ptr#if:self._ptr {lead}
Raise an exception if the pointer isn't valid don't
want to be passing NULL pointers to routines --
that's very bad.

## GDALBase._set_ptr#if:isinstance(ptr, six.integer_types) {lead}
Only allow the pointer to be set with pointers of the
compatible type or None (NULL).
