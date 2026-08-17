---
style: plain
---

## <module> {doc}

 This module contains functions that generate ctypes prototypes for the
 GDAL routines.


## bool_output {doc}
Generate a ctypes function that returns a boolean value.

## double_output {doc}
Generate a ctypes function that returns a double value.

## geom_output {doc}

    Generate a function that returns a Geometry either by reference
    or directly (if the return_geom keyword is set to True).
    

## geom_output#assign:func.argtypes {lead}
Setting the argument types

## geom_output#if:not offset/assign:func.restype {lead}
When a geometry pointer is directly returned.

## geom_output#if:not offset/else/assign:func.restype {lead}
Error code returned, geometry is returned by-reference.

## int_output {doc}
Generate a ctypes function that returns an integer value.

## int64_output {doc}
Generate a ctypes function that returns a 64-bit integer value.

## srs_output {doc}

    Generate a ctypes prototype for the given function with
    the given C arguments that returns a pointer to an OGR
    Spatial Reference System.
    

## string_output {doc}

    Generate a ctypes prototype for the given function with the
    given argument types that returns a string from a GDAL pointer.
    The `const` flag indicates whether the allocated pointer should
    be freed via the GDAL library routine VSIFree -- but only applies
    only when `str_result` is True.
    

## string_output#if:str_result/assign:func.restype {lead}
Use subclass of c_char_p so the error checking routine
can free the memory at the pointer's address.

## string_output#if:str_result/else/assign:func.restype {lead}
Error code is returned

## string_output._check_str {lead}
Dynamically defining our error-checking function with the
given offset.

## void_output {doc}

    For functions that don't only return an error code that needs to
    be examined.
    

## void_output#if:errcheck/assign:func.restype {lead}
`errcheck` keyword may be set to False for routines that
return void, rather than a status code.

## voidptr_output {doc}
For functions that return c_void_p.

## chararray_output {doc}
For functions that return a c_char_p array.
