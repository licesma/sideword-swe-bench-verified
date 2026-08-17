---
style: plain
---

## _specialchars {lead}
Special characters that are permitted in netCDF names except in the
0th position of the string

## _reserved_names {lead}
The following are reserved names in CDL and may not be used as names of
variables, dimension, attributes

## _nc3_dtype_coercions {lead}
These data-types aren't supported by netCDF3, so they are automatically
coerced instead as indicated by the "coerce_nc3_dtype" function

## STRING_ENCODING {lead}
encode all strings as UTF-8

## coerce_nc3_dtype {doc}
Coerce an array to a data type that can be stored in a netCDF-3 file

    This function performs the dtype conversions as specified by the
    ``_nc3_dtype_coercions`` mapping:
        int64  -> int32
        uint64 -> int32
        uint32 -> int32
        uint16 -> int16
        uint8  -> int8
        bool   -> int8

    Data is checked for equality, or equivalence (non-NaN values) using the
    ``(cast_array == original_array).all()``.
    

## coerce_nc3_dtype#if:dtype in _nc3_dtype_coercions/assign:cast_arr {lead}
TODO: raise a warning whenever casting the data-type instead?

## _isalnumMUTF8 {doc}
Return True if the given UTF-8 encoded character is alphanumeric
    or multibyte.

    Input is not checked!
    

## is_valid_nc3_name {doc}
Test whether an object can be validly converted to a netCDF-3
    dimension, variable or attribute name

    Earlier versions of the netCDF C-library reference implementation
    enforced a more restricted set of characters in creating new names,
    but permitted reading names containing arbitrary bytes. This
    specification extends the permitted characters in names to include
    multi-byte UTF-8 encoded Unicode and additional printing characters
    from the US-ASCII alphabet. The first character of a name must be
    alphanumeric, a multi-byte UTF-8 character, or '_' (reserved for
    special names with meaning to implementations, such as the
    "_FillValue" attribute). Subsequent characters may also include
    printing special characters, except for '/' which is not allowed in
    names. Names that have trailing space characters are also not
    permitted.
    
