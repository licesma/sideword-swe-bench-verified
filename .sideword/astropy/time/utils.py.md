---
style: numpy
---

## <module>#import:decimal {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}
Time utilities.

In particular, routines to do basic arithmetic on numbers represented by two
doubles, using the procedure of Shewchuk, 1997, Discrete & Computational
Geometry 18(3):305-363 -- http://www.cs.berkeley.edu/~jrs/papers/robustr.pdf

Furthermore, some helper routines to turn strings and other types of
objects into two values, and vice versa.


## day_frac {doc}
Return the sum of ``val1`` and ``val2`` as two float64s.

    The returned floats are an integer part and the fractional remainder,
    with the latter guaranteed to be within -0.5 and 0.5 (inclusive on
    either side, as the integer is rounded to even).

    The arithmetic is all done with exact floating point operations so no
    precision is lost to rounding error.  It is assumed the sum is less
    than about 1e16, otherwise the remainder will be greater than 1.0.

    Parameters
    ----------
    val1, val2 : array of float
        Values to be summed.
    factor : float, optional
        If given, multiply the sum by it.
    divisor : float, optional
        If given, divide the sum by it.

    Returns
    -------
    day, frac : float64
        Integer and fractional part of val1 + val2.
    

## day_frac#assign:sum12, err12 {lead}
Add val1 and val2 exactly, returning the result as two float64s.
The first is the approximate sum (with some floating point error)
and the second is the error of the float64 sum.

## day_frac#if:divisor is not None/assign:q2 {trail}
3-part float fine here; nothing can be lost

## day_frac#assign:day~1 {lead}
get integer fraction

## day_frac#assign:frac, check {lead}
Calculate remaining fraction. This can have gotten >0.5 or <-0.5, which means
we would lose one bit of precision. So, correct for that.  Here, we need
particular care for the case that frac=0.5 and check>0 or frac=-0.5 and check<0,
since in that case if check is large enough, rounding was done the wrong way.

## quantity_day_frac {doc}
Like ``day_frac``, but for quantities with units of time.

    The quantities are separately converted to days. Here, we need to take
    care with the conversion since while the routines here can do accurate
    multiplication, the conversion factor itself may not be accurate.  For
    instance, if the quantity is in seconds, the conversion factor is
    1./86400., which is not exactly representable as a float.

    To work around this, for conversion factors less than unity, rather than
    multiply by that possibly inaccurate factor, the value is divided by the
    conversion factor of a day to that unit (i.e., by 86400. for seconds).  For
    conversion factors larger than 1, such as 365.25 for years, we do just
    multiply.  With this scheme, one has precise conversion factors for all
    regular time units that astropy defines.  Note, however, that it does not
    necessarily work for all custom time units, and cannot work when conversion
    to time is via an equivalency.  For those cases, one remains limited by the
    fact that Quantity calculations are done in double precision, not in
    quadruple precision as for time.
    

## quantity_day_frac#if:val2 is not None/return {lead}
This summation is can at most lose 1 ULP in the second number.

## quantity_day_frac#try/except:Exception/return {lead}
Not a simple scaling, so cannot do the full-precision one.
But at least try normal conversion, since equivalencies may be set.

## two_sum {doc}

    Add ``a`` and ``b`` exactly, returning the result as two float64s.
    The first is the approximate sum (with some floating point error)
    and the second is the error of the float64 sum.

    Using the procedure of Shewchuk, 1997,
    Discrete & Computational Geometry 18(3):305-363
    http://www.cs.berkeley.edu/~jrs/papers/robustr.pdf

    Returns
    -------
    sum, err : float64
        Approximate sum of a + b and the exact floating point error
    

## two_sum#assign:eb~1 {trail}
bvirtual in Shewchuk

## two_sum#assign:ea~1 {trail}
avirtual in Shewchuk

## two_sum#assign:eb~2 {trail}
broundoff in Shewchuk

## two_sum#assign:ea~2 {trail}
aroundoff in Shewchuk

## two_product {doc}

    Multiple ``a`` and ``b`` exactly, returning the result as two float64s.
    The first is the approximate product (with some floating point error)
    and the second is the error of the float64 product.

    Uses the procedure of Shewchuk, 1997,
    Discrete & Computational Geometry 18(3):305-363
    http://www.cs.berkeley.edu/~jrs/papers/robustr.pdf

    Returns
    -------
    prod, err : float64
        Approximate product a * b and the exact floating point error
    

## split {doc}

    Split float64 in two aligned parts.

    Uses the procedure of Shewchuk, 1997,
    Discrete & Computational Geometry 18(3):305-363
    http://www.cs.berkeley.edu/~jrs/papers/robustr.pdf

    

## split#assign:c {trail}
2**27+1.

## _enough_decimal_places {trail}
to represent two doubles

## longdouble_to_twoval#assign:i, f {lead}
day_frac is independent of dtype, as long as the dtype
are the same and no factor or divisor is given.

## twoval_to_string1#if:val2 == 0.0/return {lead}
For some formats, only a single float is really used.
For those, let numpy take care of correct number of digits.
