---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}
Converters for Quantity.

## UfuncHelpers {doc}
Registry of unit conversion functions to help ufunc evaluation.

    Based on dict for quick access, but with a missing method to load
    helpers for additional modules such as scipy.special and erfa.

    Such modules should be registered using ``register_module``.
    

## UfuncHelpers.UNSUPPORTED {trail}
Upper-case for backwards compatibility

## UfuncHelpers.register_module {doc}
Register (but do not import) a set of ufunc helpers.

        Parameters
        ----------
        module : str
            Name of the module with the ufuncs (e.g., 'scipy.special').
        names : iterable of str
            Names of the module ufuncs for which helpers are available.
        importer : callable
            Function that imports the ufuncs and returns a dict of helpers
            keyed by those ufuncs.  If the value is `None`, the ufunc is
            explicitly *not* supported.
        

## UfuncHelpers.import_module {doc}
Import the helpers from the given module using its helper function.

        Parameters
        ----------
        module : str
            Name of the module. Has to have been registered beforehand.
        

## UfuncHelpers.__missing__ {doc}
Called if a ufunc is not found.

        Check if the ufunc is in any of the available modules, and, if so,
        import the helpers for that module.
        

## UfuncHelpers.__missing__#with:self._lock/if:ufunc in self {lead}
Check if it was loaded while we waited for the lock

## UfuncHelpers.__missing__#with:self._lock/for:module, module_info in list(self.modules.items())/if:ufunc.__name__ in module_info["names"]/try {lead}
A ufunc with the same name is supported by this module.
Of course, this doesn't necessarily mean it is the
right module. So, we try let the importer do its work.
If it fails (e.g., for `scipy.special`), then that's
fine, just raise the TypeError.  If it succeeds, but
the ufunc is not found, that is also fine: we will
enter __missing__ again and either find another
module or get the TypeError there.

## UfuncHelpers.__setitem__#with:self._lock {lead}
Implementation note: in principle, we could just let `None`
mean that something is not implemented, but this means an
extra if clause for the output, slowing down the common
path where a ufunc is supported.

## can_have_arbitrary_unit {doc}
Test whether the items in value can have arbitrary units.

    Numbers whose value does not change upon a unit change, i.e.,
    zero, infinity, or not-a-number

    Parameters
    ----------
    value : number or array

    Returns
    -------
    bool
        `True` if each member is either zero or not finite, `False` otherwise
    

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
    *args :  `~astropy.units.Quantity` or ndarray subclass
        Input arguments to the function

    Raises
    ------
    TypeError : when the specified function cannot be used with Quantities
        (e.g., np.logical_or), or when the routine does not know how to handle
        the specified function (in which case an issue should be raised on
        https://github.com/astropy/astropy).
    UnitTypeError : when the conversion to the required (or consistent) units
        is not possible.
    

## converters_and_unit#assign:ufunc_helper {lead}
Check whether we support this ufunc, by getting the helper function
(defined in helpers) which returns a list of function(s) that convert the
input(s) to the unit required for the ufunc, as well as the unit the
result will have (a tuple of units if there are multiple outputs).

## converters_and_unit#if:method == "__call__" or (method == "outer" and function.nin == 2)/assign:units {lead}
Find out the units of the arguments passed to the ufunc; usually,
at least one is a quantity, but for two-argument ufuncs, the second
could also be a Numpy array, etc.  These are given unit=None.

## converters_and_unit#if:method == "__call__" or (method == "outer" and function.nin == 2)/assign:converters, result_unit {lead}
Determine possible conversion functions, and the result unit.

## converters_and_unit#if:method == "__call__" or (method == "outer" and function.nin == 2)/if:any(converter is False for converter in converters)/try {lead}
for multi-argument ufuncs with a quantity and a non-quantity,
the quantity normally needs to be dimensionless, *except*
if the non-quantity can have arbitrary unit, i.e., when it
is all zero, infinity or NaN.  In that case, the non-quantity
can just have the unit of the quantity
(this allows, e.g., `q > 0.` independent of unit)

## converters_and_unit#if:method == "__call__" or (method == "outer" and function.nin == 2)/if:any(converter is False for converter in converters)/try/for:i, converter in enumerate(converters) {lead}
Don't fold this loop in the test above: this rare case
should not make the common case slower.

## converters_and_unit#if:method == "__call__" or (method == "outer" and function.nin == 2)/if:any(converter is False for converter in converters)/try/except:TypeError/raise:TypeError {lead}
_can_have_arbitrary_unit failed: arg could not be compared
with zero or checked to be finite. Then, ufunc will fail too.

## converters_and_unit#if:method == "__call__" or (method == "outer" and function.nin == 2)/if:result_unit is False {lead}
In the case of np.power and np.float_power, the unit itself needs to
be modified by an amount that depends on one of the input values,
so we need to treat this as a special case.
TODO: find a better way to deal with this.

## converters_and_unit#if:method == "__call__" or (method == "outer" and function.nin == 2)/if:result_unit is False/if:units[0] is None or units[0] == dimensionless_unscaled/else/try/except:ValueError/try {lead}
Changing the unit does not work for, e.g., array-shaped
power, but this is OK if we're (scaled) dimensionless.

## converters_and_unit#if:method == "__call__" or (method == "outer" and function.nin == 2)/else {trail}
methods for which the unit should stay the same

## converters_and_unit#if:method == "__call__" or (method == "outer" and function.nin == 2)/else/if:method == "at" and nin <= 2/call:converters.insert {lead}
ensure there is no 'converter' for indices (2nd argument)

## converters_and_unit#if:method == "__call__" or (method == "outer" and function.nin == 2)/else/if:method == "at" and nin <= 2/elif:method in {"reduce", "accumulate", "reduceat"} and nin == 2/if:method == "reduceat"/assign:converters {lead}
add 'scale' for indices (2nd argument)

## converters_and_unit#if:method == "__call__" or (method == "outer" and function.nin == 2)/else/if:unit is not None and result_unit is None {lead}
for all but __call__ method, scaling is not allowed

## converters_and_unit#if:method == "__call__" or (method == "outer" and function.nin == 2)/else/if:converters[0] is not None or ( unit is not None and unit is not result_unit and (not result_unit.is_equivalent(unit) or result_unit.to(unit) != 1.0) )/raise:UnitsError {lead}
NOTE: this cannot be the more logical UnitTypeError, since
then things like np.cumprod will not longer fail (they check
for TypeError).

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
    arrays : ndarray view or tuple thereof
        The view(s) is of ``output``.

    Raises
    ------
    UnitTypeError : If ``unit`` is inconsistent with the class of ``output``

    TypeError : If the ``inputs`` cannot be cast safely to ``output``.
    

## check_output#if:output is None {lead}
``None`` indicates no actual array is needed.  This can happen, e.g.,
with np.modf(a, out=(None, b)).

## check_output#if:hasattr(output, "__quantity_subclass__")/if:unit is None {lead}
Check that we're not trying to store a plain Numpy array or a
Quantity with an inconsistent unit (e.g., not angular for Angle).

## check_output#if:hasattr(output, "__quantity_subclass__")/if:inputs and not output.dtype.names {lead}
check we can handle the dtype (e.g., that we are not int
when float is required).  Note that we only do this for Quantity
output; for array output, we defer to numpy's default handling.
Also, any structured dtype are ignored (likely erfa ufuncs).
TODO: make more logical; is this necessary at all?

## check_output#if:hasattr(output, "__quantity_subclass__")/return {lead}
Turn into ndarray, so we do not loop into array_wrap/array_ufunc
if the output is used to store results of a function.

## check_output#if:hasattr(output, "__quantity_subclass__")/else/if:not (unit is None or unit is dimensionless_unscaled) {lead}
output is not a Quantity, so cannot obtain a unit.
