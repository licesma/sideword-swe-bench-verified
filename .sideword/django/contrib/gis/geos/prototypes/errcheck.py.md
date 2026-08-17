---
style: plain
---

## <module> {doc}

 Error checking functions for GEOS ctypes prototype functions.


## free {lead}
Getting the `free` routine used to free the memory allocated for
string pointers returned by GEOS.

## last_arg_byref {doc}
Returns the last C argument's value by reference.

## check_dbl {doc}
Checks the status code and returns the double value passed in by reference.

## check_dbl#if:result != 1 {lead}
Checking the status code

## check_dbl#return {lead}
Double passed in by reference, return its value.

## check_geom {doc}
Error checking on routines that return Geometries.

## check_minus_one {doc}
Error checking on routines that should not return -1.

## check_predicate {doc}
Error checking for unary/binary predicate functions.

## check_predicate#assign:val/arg:result {trail}
getting the ordinal from the character

## check_sized_string {doc}

    Error checking for routines that return explicitly sized strings.

    This frees the memory allocated by GEOS at the result pointer.
    

## check_sized_string#assign:s {lead}
A c_size_t object is passed in by reference for the second
argument on these routines, and its needed to determine the
correct size.

## check_sized_string#call:free {lead}
Freeing the memory allocated within GEOS

## check_string {doc}

    Error checking for routines that return strings.

    This frees the memory allocated by GEOS at the result pointer.
    

## check_string#assign:s {lead}
Getting the string value at the pointer address.

## check_string#call:free {lead}
Freeing the memory allocated within GEOS

## check_zero {doc}
Error checking on routines that should not return 0.
