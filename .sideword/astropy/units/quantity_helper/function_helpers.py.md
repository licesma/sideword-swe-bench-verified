---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license. See LICENSE.rst except
for parts explicitly labelled as being (largely) copies of numpy
implementations; for those, see licenses/NUMPY_LICENSE.rst.

## <module> {doc}
Helpers for overriding numpy functions.

We override numpy functions in `~astropy.units.Quantity.__array_function__`.
In this module, the numpy functions are split in four groups, each of
which has an associated `set` or `dict`:

1. SUBCLASS_SAFE_FUNCTIONS (set), if the numpy implementation
   supports Quantity; we pass on to ndarray.__array_function__.
2. FUNCTION_HELPERS (dict), if the numpy implementation is usable
   after converting quantities to arrays with suitable units,
   and possibly setting units on the result.
3. DISPATCHED_FUNCTIONS (dict), if the function makes sense but
   requires a Quantity-specific implementation
4. UNSUPPORTED_FUNCTIONS (set), if the function does not make sense.

For the FUNCTION_HELPERS `dict`, the value is a function that does the
unit conversion.  It should take the same arguments as the numpy
function would (though one can use ``*args`` and ``**kwargs``) and
return a tuple of ``args, kwargs, unit, out``, where ``args`` and
``kwargs`` will be will be passed on to the numpy implementation,
``unit`` is a possible unit of the result (`None` if it should not be
converted to Quantity), and ``out`` is a possible output Quantity passed
in, which will be filled in-place.

For the DISPATCHED_FUNCTIONS `dict`, the value is a function that
implements the numpy functionality for Quantity input. It should
return a tuple of ``result, unit, out``, where ``result`` is generally
a plain array with the result, and ``unit`` and ``out`` are as above.
If unit is `None`, result gets returned directly, so one can also
return a Quantity directly using ``quantity_result, None, None``.



## ARRAY_FUNCTION_ENABLED {lead}
In 1.17, overrides are enabled by default, but it is still possible to
turn them off using an environment variable.  We use getattr since it
is planned to remove that possibility in later numpy versions.

## <module>#assign:SUBCLASS_SAFE_FUNCTIONS~2/item:np.round_ {trail}
Alias for np.round in NUMPY_LT_1_25, but deprecated since.

## <module>#assign:SUBCLASS_SAFE_FUNCTIONS~3 {lead}
Implemented as methods on Quantity:
np.ediff1d is from setops, but we support it anyway; the others
currently return NotImplementedError.
TODO: move latter to UNSUPPORTED? Would raise TypeError instead.

## <module>#assign:UNSUPPORTED_FUNCTIONS~3 {lead}
Could be supported if we had a natural logarithm unit.

## IGNORED_FUNCTIONS#item:np.save {lead}
I/O - useless for Quantity, since no way to store the unit.

## IGNORED_FUNCTIONS#item:np.poly {lead}
Polynomials

## IGNORED_FUNCTIONS#item:rfn.rec_join {lead}
functions taking record arrays (which are deprecated)

## <module>#if:NUMPY_LT_1_23/assign:IGNORED_FUNCTIONS/item:np.asscalar {lead}
Deprecated, removed in numpy 1.23

## FunctionAssigner.__call__ {doc}
Add a helper to a numpy function.

        Normally used as a decorator.

        If ``helps`` is given, it should be the numpy function helped (or an
        iterable of numpy functions helped).

        If ``helps`` is not given, it is assumed the function helped is the
        numpy function with the same name as the decorated function.
        

## like_helper#decorator:function_helper {lead}
Note that ones_like does *not* work by default since if one creates an empty
array with a unit, one cannot just fill it with unity.  Indeed, in this
respect, it is a bit of an odd function for Quantity. On the other hand, it
matches the idea that a unit is the same as the quantity with that unit and
value of 1. Also, it used to work without __array_function__.
zeros_like does work by default for regular quantities, because numpy first
creates an empty array with the unit and then fills it with 0 (which can have
any unit), but for structured dtype this fails (0 cannot have an arbitrary
structured unit), so we include it here too.

## _as_quantity {doc}
Convert argument to a Quantity (or raise NotImplementedError).

## _as_quantity#try/except:Exception/raise:NotImplementedError {lead}
If we cannot convert to Quantity, we should just bail.

## _as_quantities {doc}
Convert arguments to Quantity (or raise NotImplentedError).

## _as_quantities#try/return {lead}
Note: this should keep the dtype the same

## _as_quantities#try/except:Exception/raise:NotImplementedError {lead}
If we cannot convert to Quantity, we should just bail.

## _quantities2arrays {doc}
Convert to arrays in units of the first argument that has a unit.

    If unit_from_first, take the unit of the first argument regardless
    whether it actually defined a unit (e.g., dimensionless for arrays).
    

## _quantities2arrays#assign:q {lead}
Turn first argument into a quantity.

## _quantities2arrays#if:not unit_from_first and ( q.unit is q._default_unit and not hasattr(args[0], "unit") ) {lead}
If we care about the unit being explicit, then check whether this
argument actually had a unit, or was likely inferred.

## _quantities2arrays#if:not unit_from_first and ( q.unit is q._default_unit and not hasattr(args[0], "unit") )/for:arg in args[1:] {lead}
Here, the argument could still be things like [10*u.one, 11.*u.one]),
i.e., properly dimensionless.  So, we only override with anything
that has a unit not equivalent to dimensionless (fine to ignore other
dimensionless units pass, even if explicitly given).

## _quantities2arrays#if:not unit_from_first and ( q.unit is q._default_unit and not hasattr(args[0], "unit") )/for:arg in args[1:]/if:not trial.unit.is_equivalent(q.unit)/assign:q {lead}
Use any explicit unit not equivalent to dimensionless.

## _quantities2arrays#try {lead}
We use the private _to_own_unit method here instead of just
converting everything to quantity and then do .to_value(qs0.unit)
as we want to allow arbitrary unit for 0, inf, and nan.

## _iterable_helper {doc}
Convert arguments to Quantity, and treat possible 'out'.

## _iterable_helper#if:out is not None/if:isinstance(out, Quantity)/else/raise:NotImplementedError {lead}
TODO: for an ndarray output, we could in principle
try converting all Quantity to dimensionless.

## median#if:out is not None/assign:a {lead}
We may get here just because of out, so ensure input is Quantity.

## concatenate#assign:arrays, kwargs, unit, out {lead}
TODO: make this smarter by creating an appropriately shaped
empty output array and just filling it.

## block#assign:(arrays, list_ndim, result_ndim, final_size) {lead}
We need to override block since the numpy implementation can take two
different paths, one for concatenation, one for creating a large empty
result array in which parts are set.  Each assumes array input and
cannot be used directly.  Since it would be very costly to inspect all
arrays and then turn them back into a nested list, we just copy here the
second implementation, np.core.shape_base._block_slicing, since it is
shortest and easiest.

## block#assign:arrays, unit {lead}
Here, one line of difference!

## block#assign:dtype {lead}
Back to _block_slicing

## piecewise#assign:n2 {lead}
Copied implementation from numpy.lib.function_base.piecewise,
taking care of units of function outputs.

## piecewise#if:np.isscalar(condlist) or ( not isinstance(condlist[0], (list, np.ndarray)) and x.ndim != 0 ) {lead}
undocumented: single condition is promoted to a list of one condition

## piecewise#if:n == n2 - 1 {trail}
compute the "otherwise" condition.

## pad#for:key in "constant_values", "end_values" {lead}
pad dispatches only on array, so that must be a Quantity.

## close#assign:atol {lead}
Allow number without a unit as having the unit.

## _check_bins#if:check.ndim > 0/elif:isinstance(bins, Quantity)/raise:NotImplementedError {lead}
bins should be an integer (or at least definitely not a Quantity).

## histogram_bin_edges#assign:a {lead}
weights is currently unused

## histogram2d#try/except:TypeError/if:isinstance(bins, Quantity) {lead}
bins should be an integer (or at least definitely not a Quantity).

## histogramdd#try~1/assign:_, D {lead}
Sample is an ND-array.

## histogramdd#try~1/except:(AttributeError, ValueError)/assign:sample~1 {lead}
Sample is a sequence of 1D arrays.

## histogramdd#try~2/except:TypeError/import:astropy.units {lead}
bins should be an integer

## logspace#assign:stop {lead}
Get unit from end point as for linspace.

## geomspace#assign:(stop, start), unit {lead}
Get unit from end point as for linspace.

## setcheckop#assign:(ar2, ar1), unit {lead}
This tests whether ar1 is in ar2, so we should change the unit of
a1 to that of a2.

## apply_over_axes#assign:val {lead}
Copied straight from numpy/lib/shape_base, just to omit its
val = asarray(a); if only it had been asanyarray, or just not there
since a is assumed to an an array in the next line...
Which is what we do here - we can only get here if it is a Quantity.

## apply_over_axes#return {lead}
Returning unit is None to signal nothing should happen to
the output.

## array_repr#assign:cls_name {lead}
TODO: The addition of "unit='...'" doesn't worry about line
length.  Could copy & adapt _array_repr_implementation from
numpy.core.arrayprint.py

## array_str#assign:no_unit {lead}
TODO: The addition of the unit doesn't worry about line length.
Could copy & adapt _array_repr_implementation from
numpy.core.arrayprint.py

## array2string#assign:formatter {lead}
array2string breaks on quantities as it tries to turn individual
items into float, which works only for dimensionless.  Since the
defaults would not keep any unit anyway, this is rather pointless -
we're better off just passing on the array view.  However, one can
also work around this by passing on a formatter (as is done in Angle).
So, we do nothing if the formatter argument is present and has the
relevant formatter for our dtype.

## array2string#if:formatter is None/else/import:numpy.core.arrayprint {lead}
See whether it covers our dtype.

## array2string#if:formatter is None/else/with:np.printoptions(formatter=formatter)/try/except:Exception/pass {lead}
Shouldn't happen, but possibly we're just not being smart
enough, so let's pass things on as is.

## array2string#if:formatter is None/else/with:np.printoptions(formatter=formatter)/try/else/if:"numpy" in ff.__module__ {lead}
If the selected format function is that of numpy, we know
things will fail

## diag#return {lead}
Function works for *getting* the diagonal, but not *setting*.
So, override always.

## structured_to_unstructured#decorator:function_helper {lead}
======================= np.lib.recfunctions =======================

## structured_to_unstructured {doc}

    Convert a structured quantity to an unstructured one.
    This only works if all the units are compatible.

    

## _build_structured_unit {doc}
Build structured unit from dtype.

    Parameters
    ----------
    dtype : `numpy.dtype`
    unit : `astropy.units.Unit`

    Returns
    -------
    `astropy.units.Unit` or tuple
    

## _izip_units_flat {doc}
Returns an iterator of collapsing any nested unit structure.

    Parameters
    ----------
    iterable : Iterable[StructuredUnit | Unit] or StructuredUnit
        A structured unit or iterable thereof.

    Yields
    ------
    unit
    

## _izip_units_flat#assign:units {lead}
Make Structured unit (pass-through if it is already).

## _izip_units_flat#for:v in units.values() {lead}
Yield from structured unit.

## merge_arrays {doc}
Merge structured Quantities field by field.

    Like :func:`numpy.lib.recfunctions.merge_arrays`. Note that ``usemask`` and
    ``asrecarray`` are not supported at this time and will raise a ValueError if
    not `False`.
    

## merge_arrays#if:asrecarray/raise:ValueError {lead}
TODO? implement if Quantity ever supports rec.array

## merge_arrays#if:usemask/raise:ValueError {lead}
TODO: use MaskedQuantity for this case

## merge_arrays#if:isinstance(seqarrays, Quantity) {lead}
Do we have a single Quantity as input?

## merge_arrays#assign:seqarrays {lead}
Note: this also converts ndarray -> Quantity[dimensionless]
