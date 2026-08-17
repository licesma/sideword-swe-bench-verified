---
style: numpy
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

## get_converters_and_unit#if:unit1 is None/try/except:UnitsError/assign:converters[1-changeable] {lead}
special case: would be OK if unitless number is zero, inf, nan

## can_have_arbitrary_unit {doc}
Test whether the items in value can have arbitrary units

    Numbers whose value does not change upon a unit change, i.e.,
    zero, infinity, or not-a-number

    Parameters
    ----------
    value : number or array

    Returns
    -------
    `True` if each member is either zero or not finite, `False` otherwise
    

## helper_onearg_test {lead}
SINGLE ARGUMENT UFUNC HELPERS

The functions below take a single argument, which is the quantity upon which
the ufunc is being used. The output of the helper function should be two
values: a list with a single converter to be used to scale the input before
it is being passed to the ufunc (or None if no conversion is needed), and
the unit the output will be in.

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

## UFUNC_HELPERS {lead}
list of ufuncs:
http://docs.scipy.org/doc/numpy/reference/ufuncs.html#available-ufuncs

## ufunc {lead}
isnat was introduced in numpy 1.14, gcd+lcm in 1.15

## onearg_test_ufuncs {lead~1}
SINGLE ARGUMENT UFUNCS

## onearg_test_ufuncs {lead~2}
ufuncs that return a boolean and do not care about the unit

## invariant_ufuncs {lead}
ufuncs that return a value with the same unit as the input

## <module>#if:isinstance(getattr(np, 'positive', None), np.ufunc) {lead}
positive was added in numpy 1.13

## dimensionless_to_dimensionless_ufuncs {lead}
ufuncs that require dimensionless input and and give dimensionless output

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

## <module>#if:isinstance(getattr(np.core.umath, '_arg', None), np.ufunc) {lead}
another private function in numpy; use getattr in case it disappears

## <module>#assign:UFUNC_HELPERS[np.multiply] {lead}
ufuncs handled as special cases

## <module>#if:isinstance(getattr(np, 'heaviside', None), np.ufunc) {lead}
heaviside only was added in numpy 1.13

## <module>#if:isinstance(getattr(np, 'float_power', None), np.ufunc) {lead}
float_power was added in numpy 1.12

## <module>#if:isinstance(getattr(np, 'divmod', None), np.ufunc) {lead}
divmod only was added in numpy 1.13

## <module>#try {lead}
UFUNCS FROM SCIPY.SPECIAL
available ufuncs in this module are at
https://docs.scipy.org/doc/scipy/reference/special.html

## dimensionless_to_dimensionless_sps_ufuncs {lead}
ufuncs that require dimensionless input and give dimensionless output

## <module>#try/else/if:minversion(scipy, "0.18") {lead}
TODO: Revert https://github.com/astropy/astropy/pull/7219 when astropy
      requires scipy>=0.18.
See https://github.com/astropy/astropy/issues/7159

## degree_to_dimensionless_sps_ufuncs {lead}
ufuncs that require input in degrees and give dimensionless output

## two_arg_dimensionless_sps_ufuncs {lead}
ufuncs that require 2 dimensionless inputs and give dimensionless output.
note: sps.jv and sps.jn are aliases in some scipy versions, which will
cause the same key to be written twice, but since both are handled by the
same helper there is no harm done.

## <module>#try/else/assign:UFUNC_HELPERS[sps.cbrt] {lead}
ufuncs handled as special cases

## converters_and_unit {doc}
Determine the required converters and the unit of the ufunc result.

    Converters are functions required to convert to a ufunc's expected unit,
    e.g., radian for np.sin; or to ensure units of two inputs are consistent,
    e.g., for np.add.  In these examples, the unit of the result would be
    dimensionless_unscaled for np.sin, and the same consistent unit for np.add.

    Parameters
    ----------
    function : `~numpy.ufunc`
        Numpy universal function
    method : str
        Method with which the function is evaluated, e.g.,
        '__call__', 'reduce', etc.
    *args : Quantity or other ndarray subclass
        Input arguments to the function

    Raises
    ------
    TypeError : when the specified function cannot be used with Quantities
        (e.g., np.logical_or), or when the routine does not know how to handle
        the specified function (in which case an issue should be raised on
        https://github.com/astropy/astropy).
    UnitTypeError : when the conversion to the required (or consistent) units
        is not possible.
    

## converters_and_unit#try {lead}
Check whether we support this ufunc, by getting the helper function
(defined above) which returns a list of function(s) that convert the
input(s) to the unit required for the ufunc, as well as the unit the
result will have (a tuple of units if there are multiple outputs).

## converters_and_unit#if:method == '__call__' or (method == 'outer' and function.nin == 2)/assign:units {lead}
Find out the units of the arguments passed to the ufunc; usually,
at least one is a quantity, but for two-argument ufuncs, the second
could also be a Numpy array, etc.  These are given unit=None.

## converters_and_unit#if:method == '__call__' or (method == 'outer' and function.nin == 2)/assign:converters, result_unit {lead}
Determine possible conversion functions, and the result unit.

## converters_and_unit#if:method == '__call__' or (method == 'outer' and function.nin == 2)/if:any(converter is False for converter in converters)/assign:maybe_arbitrary_arg {lead}
for two-argument ufuncs with a quantity and a non-quantity,
the quantity normally needs to be dimensionless, *except*
if the non-quantity can have arbitrary unit, i.e., when it
is all zero, infinity or NaN.  In that case, the non-quantity
can just have the unit of the quantity
(this allows, e.g., `q > 0.` independent of unit)

## converters_and_unit#if:method == '__call__' or (method == 'outer' and function.nin == 2)/if:any(converter is False for converter in converters)/try/except:TypeError/raise:TypeError {lead}
_can_have_arbitrary_unit failed: arg could not be compared
with zero or checked to be finite. Then, ufunc will fail too.

## converters_and_unit#if:method == '__call__' or (method == 'outer' and function.nin == 2)/if:result_unit is False {lead}
In the case of np.power and np.float_power, the unit itself needs to
be modified by an amount that depends on one of the input values,
so we need to treat this as a special case.
TODO: find a better way to deal with this.

## converters_and_unit#if:method == '__call__' or (method == 'outer' and function.nin == 2)/if:result_unit is False/if:units[0] is None or units[0] == dimensionless_unscaled/else/try/except:ValueError/try {lead}
Changing the unit does not work for, e.g., array-shaped
power, but this is OK if we're (scaled) dimensionless.

## converters_and_unit#if:method == '__call__' or (method == 'outer' and function.nin == 2)/else {trail}
methods for which the unit should stay the same

## converters_and_unit#if:method == '__call__' or (method == 'outer' and function.nin == 2)/else/if:method == 'at' and nin <= 2/call:converters.insert {lead}
ensure there is no 'converter' for indices (2nd argument)

## converters_and_unit#if:method == '__call__' or (method == 'outer' and function.nin == 2)/else/if:method == 'at' and nin <= 2/elif:method in {'reduce', 'accumulate', 'reduceat'} and nin == 2/if:method == 'reduceat'/assign:converters {lead}
add 'scale' for indices (2nd argument)

## converters_and_unit#if:method == '__call__' or (method == 'outer' and function.nin == 2)/else/if:unit is not None and result_unit is None {lead}
for all but __call__ method, scaling is not allowed

## check_output {doc}
Check that function output can be stored in the output array given.

    Parameters
    ----------
    output : array or `~astropy.units.Quantity` or tuple
        Array that should hold the function output (or tuple of such arrays).
    unit : `~astropy.units.Unit` or None, or tuple
        Unit that the output will have, or `None` for pure numbers (should be
        tuple of same if output is a tuple of outputs).
    inputs : tuple
        Any input arguments.  These should be castable to the output.
    function : callable
        The function that will be producing the output.  If given, used to
        give a more informative error message.

    Returns
    -------
    arrays : `~numpy.ndarray` view of ``output`` (or tuple of such views).

    Raises
    ------
    UnitTypeError : If ``unit`` is inconsistent with the class of ``output``

    TypeError : If the ``inputs`` cannot be cast safely to ``output``.
    

## check_output#if:output is None {lead}
``None`` indicates no actual array is needed.  This can happen, e.g.,
with np.modf(a, out=(None, b)).

## check_output#if:hasattr(output, '__quantity_subclass__')/if:unit is None {lead}
Check that we're not trying to store a plain Numpy array or a
Quantity with an inconsistent unit (e.g., not angular for Angle).

## check_output#if:hasattr(output, '__quantity_subclass__')/assign:output {lead}
Turn into ndarray, so we do not loop into array_wrap/array_ufunc
if the output is used to store results of a function.

## check_output#if:hasattr(output, '__quantity_subclass__')/else/if:not (unit is None or unit is dimensionless_unscaled) {lead}
output is not a Quantity, so cannot obtain a unit.

## check_output#if:not np.can_cast(np.result_type(*inputs), output.dtype, casting='same_kind') {lead}
check we can handle the dtype (e.g., that we are not int
when float is required).
