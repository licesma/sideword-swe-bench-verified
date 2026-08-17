---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst
The idea for this module (but no code) was borrowed from the
quantities (http://pythonhosted.org/quantities/) package.

## <module> {doc}
Helper functions for Quantity.

In particular, this implements the logic that determines scaling and result
units for a given ufunc, given input units.


## get_converter {doc}
Like Unit._get_converter, except returns None if no scaling is needed,
    i.e., if the inferred scale is unity.
    

## get_converters_and_unit#if:unit2 is None {lead}
By default, we try adjusting unit2 to unit1, so that the result will
be unit1 as well. But if there is no second unit, we have to try
adjusting unit1 (to dimensionless, see below).

## get_converters_and_unit#if:unit2 is None/if:unit1 is None/return {lead}
No units for any input -- e.g., np.add(a1, a2, out=q)

## get_converters_and_unit#if:unit2 is None/assign:unit2 {lead}
swap units.

## get_converters_and_unit#if:unit2 is None/elif:unit2 is unit1/return {lead}
ensure identical units is fast ("==" is slow, so avoid that).

## get_converters_and_unit#if:unit1 is None {lead}
Try to get a converter from unit2 to unit1.

## get_converters_and_unit#if:unit1 is None/try/except:UnitsError/assign:converters[1 - changeable] {lead}
special case: would be OK if unitless number is zero, inf, nan

## helper_onearg_test {lead}
SINGLE ARGUMENT UFUNC HELPERS

The functions below take a single argument, which is the quantity upon which
the ufunc is being used. The output of the helper function should be two
values: a list with a single converter to be used to scale the input before
it is being passed to the ufunc (or None if no conversion is needed), and
the unit the output will be in.

## one_half {trail}
faster than Fraction(1, 2)

## helper_multiplication {lead}
TWO ARGUMENT UFUNC HELPERS

The functions below take a two arguments. The output of the helper function
should be two values: a tuple of two converters to be used to scale the
inputs before being passed to the ufunc (None if no conversion is needed),
and the unit the output will be in.

## helper_power#if:unit2 is None {lead}
TODO: find a better way to do this, currently need to signal that one
still needs to raise power of unit1 in main code

## helper_copysign#if:unit1 is None {lead}
if first arg is not a quantity, just return plain array

## helper_twoarg_invariant {lead}
This used to be a separate function that just called get_converters_and_unit.
Using it directly saves a few us; keeping the clearer name.

## helper_clip#assign:converters {lead}
Treat the array being clipped as primary.

## helper_clip#if:unit1 is None/else/for:unit in unit2, unit3/try/except:UnitsError/if:unit is None/call:converters.append {lead}
special case: OK if unitless number is zero, inf, nan

## <module>#assign:UNSUPPORTED_UFUNCS {lead}
list of ufuncs:
https://numpy.org/doc/stable/reference/ufuncs.html#available-ufuncs

## onearg_test_ufuncs {lead~1}
SINGLE ARGUMENT UFUNCS

## onearg_test_ufuncs {lead~2}
ufuncs that do not care about the unit and do not return a Quantity
(but rather a boolean, or -1, 0, or +1 for np.sign).

## invariant_ufuncs {lead}
ufuncs that return a value with the same unit as the input

## dimensionless_to_dimensionless_ufuncs {lead}
ufuncs that require dimensionless input and and give dimensionless output

## <module>#if:isinstance(getattr(np.core.umath, "erf", None), np.ufunc) {lead}
Default numpy does not ship an "erf" ufunc, but some versions hacked by
intel do.  This is bad, since it means code written for that numpy will
not run on non-hacked numpy.  But still, we might as well support it.

## dimensionless_to_radian_ufuncs {lead}
ufuncs that require dimensionless input and give output in radians

## degree_to_radian_ufuncs {lead}
ufuncs that require input in degrees and give output in radians

## radian_to_degree_ufuncs {lead}
ufuncs that require input in radians and give output in degrees

## radian_to_dimensionless_ufuncs {lead}
ufuncs that require input in radians and give dimensionless output

## <module>#assign:UFUNC_HELPERS[np.sqrt] {lead}
ufuncs handled as special cases

## two_arg_dimensionless_ufuncs {lead~1}
TWO ARGUMENT UFUNCS

## two_arg_dimensionless_ufuncs {lead~2}
two argument ufuncs that require dimensionless input and and give
dimensionless output

## twoarg_invariant_ufuncs {lead}
two argument ufuncs that return a value with the same unit as the input

## twoarg_comparison_ufuncs {lead}
two argument ufuncs that need compatible inputs and return a boolean

## twoarg_invtrig_ufuncs {lead}
two argument ufuncs that do inverse trigonometry

## <module>#if:isinstance(getattr(np.core.umath, "_arg", None), np.ufunc) {lead}
another private function in numpy; use getattr in case it disappears

## <module>#assign:UFUNC_HELPERS[np.multiply] {lead}
ufuncs handled as special cases

## <module>#if:isinstance(getattr(np.core.umath, "clip", None), np.ufunc) {lead}
Check for clip ufunc; note that np.clip is a wrapper function, not the ufunc.
