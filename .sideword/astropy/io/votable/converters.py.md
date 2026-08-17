---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This module handles the conversion of various VOTABLE datatypes
to/from TABLEDATA_ and BINARY_ formats.


## <module>#import:re {lead}
STDLIB

## <module>#import:numpy~1 {lead}
THIRD-PARTY

## <module>#import:astropy.utils.xml.writer {lead}
ASTROPY

## <module>#import:.exceptions {lead}
LOCAL

## _make_masked_array {doc}

    Masked arrays of zero length that also have a mask of zero length
    cause problems in Numpy (at least in 1.6.2).  This function
    creates a masked array from data and a mask, unless it is zero
    length.
    

## _make_masked_array#if:len(data) {lead}
np.ma doesn't like setting mask to []

## bitarray_to_bool {doc}

    Converts a bit array (a string of bits in a bytes object) to a
    boolean Numpy array.

    Parameters
    ----------
    data : bytes
        The bit array.  The most significant byte is read first.

    length : int
        The number of bits to read.  The least significant bits in the
        data bytes beyond length will be ignored.

    Returns
    -------
    array : numpy bool array
    

## bool_to_bitarray {doc}

    Converts a numpy boolean array to a bit array (a string of bits in
    a bytes object).

    Parameters
    ----------
    value : numpy bool array

    Returns
    -------
    bit_array : bytes
        The first value in the input array will be the most
        significant bit in the result.  The length will be `floor((N +
        7) / 8)` where `N` is the length of `value`.
    

## Converter {doc}

    The base class for all converters.  Each subclass handles
    converting a specific VOTABLE data type to/from the TABLEDATA_ and
    BINARY_ on-disk representations.

    Parameters
    ----------
    field : `~astropy.io.votable.tree.Field`
        object describing the datatype

    config : dict
        The parser configuration dictionary

    pos : tuple
        The position in the XML file where the FIELD object was
        found.  Used for error messages.

    

## Converter.supports_empty_values {doc}

        Returns True when the field can be completely empty.
        

## Converter.parse {doc}

        Convert the string *value* from the TABLEDATA_ format into an
        object with the correct native in-memory datatype and mask flag.

        Parameters
        ----------
        value : str
            value in TABLEDATA format

        Returns
        -------
        native : tuple
            A two-element tuple of: value, mask.
            The value as a Numpy array or scalar, and *mask* is True
            if the value is missing.
        

## Converter.parse_scalar {doc}

        Parse a single scalar of the underlying type of the converter.
        For non-array converters, this is equivalent to parse.  For
        array converters, this is used to parse a single
        element of the array.

        Parameters
        ----------
        value : str
            value in TABLEDATA format

        Returns
        -------
        native : (2,) tuple
            (value, mask)
            The value as a Numpy array or scalar, and *mask* is True
            if the value is missing.
        

## Converter.output {doc}

        Convert the object *value* (in the native in-memory datatype)
        to a unicode string suitable for serializing in the TABLEDATA_
        format.

        Parameters
        ----------
        value
            The value, the native type corresponding to this converter

        mask : bool
            If `True`, will return the string representation of a
            masked value.

        Returns
        -------
        tabledata_repr : unicode
        

## Converter.binparse {doc}

        Reads some number of bytes from the BINARY_ format
        representation by calling the function *read*, and returns the
        native in-memory object representation for the datatype
        handled by *self*.

        Parameters
        ----------
        read : function
            A function that given a number of bytes, returns a byte
            string.

        Returns
        -------
        native : (2,) tuple
            (value, mask). The value as a Numpy array or scalar, and *mask* is
            True if the value is missing.
        

## Converter.binoutput {doc}

        Convert the object *value* in the native in-memory datatype to
        a string of bytes suitable for serialization in the BINARY_
        format.

        Parameters
        ----------
        value
            The value, the native type corresponding to this converter

        mask : bool
            If `True`, will return the string representation of a
            masked value.

        Returns
        -------
        bytes : bytes
            The binary representation of the value, suitable for
            serialization in the BINARY_ format.
        

## Char {doc}

    Handles the char datatype. (7-bit unsigned characters).

    Missing values are not handled for string or unicode types.
    

## Char.parse#try {lead}
Warn about non-ascii characters if warnings are enabled.

## Char.output#try {lead}
The output methods for Char assume that value is either str or bytes.
This method needs to return a str, but needs to warn if the str contains
non-ASCII characters.

## Char.output#try/if:isinstance(value, str)/else/assign:value {lead}
Check for non-ASCII chars in the bytes object.

## Char.output#try/finally/if:isinstance(value, bytes)/assign:value {lead}
Convert the bytes to str regardless of non-ASCII chars.

## UnicodeChar {doc}

    Handles the unicodeChar data type. UTF-16-BE.

    Missing values are not handled for string or unicode types.
    

## Array {doc}

    Handles both fixed and variable-lengths arrays.
    

## VarArray {doc}

    Handles variable lengths arrays (i.e. where *arraysize* is '*').
    

## ArrayVarArray {doc}

    Handles an array of variable-length arrays, i.e. where *arraysize*
    ends in '*'.
    

## ScalarVarArray {doc}

    Handles a variable-length array of numeric scalars.
    

## NumericArray {doc}

    Handles a fixed-length array of numeric scalars.
    

## NumericArray.output#if:mask.size <= 1/else {trail}
When mask is already array but value is scalar, this prevents broadcast

## Numeric {doc}

    The base class for all numeric data types.
    

## FloatingPoint {doc}

    The base class for floating-point datatypes.
    

## FloatingPoint._parse_permissive#try/except:ValueError/if:value.strip() != "" {lead}
IRSA VOTables use the word 'null' to specify empty values,
but this is not defined in the VOTable spec.

## FloatingPoint.output#call:vo_raise {lead}
Should never raise

## Double {doc}

    Handles the double datatype.  Double-precision IEEE
    floating-point.
    

## Float {doc}

    Handles the float datatype.  Single-precision IEEE floating-point.
    

## Integer {doc}

    The base class for all the integral datatypes.
    

## UnsignedByte {doc}

    Handles the unsignedByte datatype.  Unsigned 8-bit integer.
    

## Short {doc}

    Handles the short datatype.  Signed 16-bit integer.
    

## Int {doc}

    Handles the int datatype.  Signed 32-bit integer.
    

## Long {doc}

    Handles the long datatype.  Signed 64-bit integer.
    

## ComplexArrayVarArray {doc}

    Handles an array of variable-length arrays of complex numbers.
    

## ComplexVarArray {doc}

    Handles a variable-length array of complex numbers.
    

## ComplexArray {doc}

    Handles a fixed-size array of complex numbers.
    

## Complex {doc}

    The base class for complex numbers.
    

## FloatComplex {doc}

    Handle floatComplex datatype.  Pair of single-precision IEEE
    floating-point numbers.
    

## DoubleComplex {doc}

    Handle doubleComplex datatype.  Pair of double-precision IEEE
    floating-point numbers.
    

## BitArray {doc}

    Handles an array of bits.
    

## Bit {doc}

    Handles the bit datatype.
    

## BooleanArray {doc}

    Handles an array of boolean values.
    

## Boolean {doc}

    Handles the boolean datatype.
    

## get_converter {doc}

    Get an appropriate converter instance for a given field.

    Parameters
    ----------
    field : astropy.io.votable.tree.Field

    config : dict, optional
        Parser configuration dictionary

    pos : tuple
        Position in the input XML file.  Used for error messages.

    Returns
    -------
    converter : astropy.io.votable.converters.Converter
    

## get_converter#if:field.datatype not in ("char", "unicodeChar") and arraysize is not None {lead}
With numeric datatypes, special things need to happen for
arrays.

## numpy_to_votable_dtype {doc}

    Converts a numpy dtype and shape to a dictionary of attributes for
    a VOTable FIELD element and correspond to that type.

    Parameters
    ----------
    dtype : Numpy dtype instance

    shape : tuple

    Returns
    -------
    attributes : dict
        A dict containing 'datatype' and 'arraysize' keys that can be
        set on a VOTable FIELD element.
    

## table_column_to_votable_datatype {doc}

    Given a `astropy.table.Column` instance, returns the attributes
    necessary to create a VOTable FIELD element that corresponds to
    the type of the column.

    This necessarily must perform some heuristics to determine the
    type of variable length arrays fields, since they are not directly
    supported by Numpy.

    If the column has dtype of "object", it performs the following
    tests:

       - If all elements are byte or unicode strings, it creates a
         variable-length byte or unicode field, respectively.

       - If all elements are numpy arrays of the same dtype and with a
         consistent shape in all but the first dimension, it creates a
         variable length array of fixed sized arrays.  If the dtypes
         match, but the shapes do not, a variable length array is
         created.

    If the dtype of the input is not understood, it sets the data type
    to the most inclusive: a variable length unicodeChar array.

    Parameters
    ----------
    column : `astropy.table.Column` instance

    Returns
    -------
    attributes : dict
        A dict containing 'datatype' and 'arraysize' keys that can be
        set on a VOTable FIELD element.
    

## table_column_to_votable_datatype#if:column.dtype.char == "O"/return {lead}
All bets are off, do the most generic thing

## table_column_to_votable_datatype#assign:result {lead}
For fixed size string columns, datatype here will be unicodeChar,
but honor the original FIELD datatype if present.
