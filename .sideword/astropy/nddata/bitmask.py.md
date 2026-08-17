---
style: numpy
---

## <module> {doc}

A module that provides functions for manipulating bit masks and data quality
(DQ) arrays.



## _is_bit_flag {doc}

    Verifies if the input number is a bit flag (i.e., an integer number that is
    an integer power of 2).

    Parameters
    ----------
    n : int
        A positive integer number. Non-positive integers are considered not to
        be "flags".

    Returns
    -------
    bool
        ``True`` if input ``n`` is a bit flag and ``False`` if it is not.

    

## InvalidBitFlag {doc}
 Indicates that a value is not an integer that is a power of 2. 

## BitFlag {doc}
 Bit flags: integer values that are powers of 2. 

## interpret_bit_flags#if:_is_int(bit_flags)/elif:isinstance(bit_flags, str)/assign:bitflip_pos {lead}
check whether bitwise-NOT is present and if it is, check that it is
in the first position:

## interpret_bit_flags#if:_is_int(bit_flags)/elif:isinstance(bit_flags, str)/while:True {lead}
basic check for correct use of parenthesis:

## bitfield_to_boolean_mask#assign:ignore_mask~2 {lead}
filter out bits beyond the maximum supported by the data type:

## bitfield_to_boolean_mask#assign:ignore_mask~3 {lead}
invert the "ignore" mask:
