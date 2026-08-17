---
style: plain
---

## <module> {doc}

 This module houses the error-checking routines used by the GDAL
 ctypes prototypes.


## arg_byref {lead}
Helper routines for retrieving pointers and/or values from
arguments passed in by reference.

## arg_byref {doc}
Returns the pointer argument's by-reference value.

## ptr_byref {doc}
Returns the pointer argument passed in by-reference.

## check_const_string {lead}
\### String checking Routines ###

## check_const_string {doc}

    Similar functionality to `check_string`, but does not free the pointer.
    

## check_string {doc}

    Checks the string output returned from the given function, and frees
    the string pointer allocated by OGR.  The `str_result` keyword
    may be used when the result is the string pointer, otherwise
    the OGR error code is assumed.  The `offset` keyword may be used
    to extract the string pointer passed in by-reference at the given
    slice offset in the function arguments.
    

## check_string#if:str_result/assign:ptr {lead}
For routines that return a string.

## check_string#if:str_result/else/call:check_err {lead}
Error-code return specified.

## check_string#if:str_result/else/assign:s {lead}
Getting the string value

## check_string#if:ptr {lead}
Correctly freeing the allocated memory behind GDAL pointer
with the VSIFree routine.

## check_envelope {lead~1}
\### DataSource, Layer error-checking ###

## check_envelope {lead~2}
\### Envelope checking ###

## check_envelope {doc}
Checks a function that returns an OGR Envelope by reference.

## check_geom {lead}
\### Geometry error-checking routines ###

## check_geom {doc}
Checks a function that returns a geometry.

## check_geom#if:isinstance(result, six.integer_types) {lead}
OGR_G_Clone may return an integer, even though the
restype is set to c_void_p

## check_geom_offset {doc}
Chcks the geometry at the given offset in the C parameter list.

## check_srs {lead}
\### Spatial Reference error-checking routines ###

## check_arg_errcode {lead}
\### Other error-checking routines ###

## check_arg_errcode {doc}

    The error code is returned in the last argument, by reference.
    Check its value with `check_err` before returning the result.
    

## check_errcode {doc}

    Check the error code returned (c_int).
    

## check_pointer {doc}
Makes sure the result pointer is valid.

## check_str_arg {doc}

    This is for the OSRGet[Angular|Linear]Units functions, which
    require that the returned string pointer not be freed.  This
    returns both the double and string values.
    
