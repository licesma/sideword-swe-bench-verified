---
style: plain
---

## <module>#import:numpy {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}
Helpers for letting numpy functions interact with Masked arrays.

The module supplies helper routines for numpy functions that propagate
masks appropriately., for use in the ``__array_function__``
implementation of `~astropy.utils.masked.MaskedNDArray`.  They are not
very useful on their own, but the ones with docstrings are included in
the documentation so that there is a place to find out how the mask is
interpreted.



## __all__ {lead}
This module should not really be imported, but we define __all__
such that sphinx can typeset the functions with docstrings.
The latter are added to __all__ at the end.

## <module>#assign:MASKED_SAFE_FUNCTIONS~2 {lead}
Almost all from np.core.fromnumeric defer to methods so are OK.

## <module>#assign:MASKED_SAFE_FUNCTIONS~3/item:np.can_cast {lead}
built-in from multiarray

## <module>#assign:MASKED_SAFE_FUNCTIONS~3/item:np.array_repr {lead}
np.core.arrayprint

## <module>#assign:MASKED_SAFE_FUNCTIONS~3/item:np.linspace {lead}
np.core.function_base

## <module>#assign:MASKED_SAFE_FUNCTIONS~3/item:np.isclose {lead}
np.core.numeric

## <module>#assign:MASKED_SAFE_FUNCTIONS~3/item:np.stack {lead}
np.core.shape_base

## <module>#assign:MASKED_SAFE_FUNCTIONS~3/item:np.diff {lead}
np.lib.function_base

## <module>#assign:MASKED_SAFE_FUNCTIONS~3/item:np.diag_indices_from {lead}
np.lib.index_tricks

## <module>#assign:MASKED_SAFE_FUNCTIONS~3/item:np.dstack {lead}
np.lib.shape_base

## <module>#assign:MASKED_SAFE_FUNCTIONS~3/item:np.imag {lead}
np.lib.type_check (all but asfarray, nan_to_num)

## <module>#assign:MASKED_SAFE_FUNCTIONS~3/item:np.fix {lead}
np.lib.ufunclike

## <module>#assign:MASKED_SAFE_FUNCTIONS~3/item:np.i0 {lead}
np.lib.function_base

## IGNORED_FUNCTIONS#item:np.save {lead}
I/O - useless for Masked, since no way to store the mask.

## IGNORED_FUNCTIONS#item:np.poly {lead}
Polynomials

## <module>#if:NUMPY_LT_1_20~1/assign:IGNORED_FUNCTIONS {lead}
financial

## <module>#assign:IGNORED_FUNCTIONS~2 {lead}
TODO: some of the following could in principle be supported.

## <module>#assign:IGNORED_FUNCTIONS~2/item:np.cov {lead}
numpy.lib.function_base

## <module>#assign:IGNORED_FUNCTIONS~2/item:np.convolve {lead}
numpy.core.numeric

## <module>#assign:IGNORED_FUNCTIONS~2/item:np.histogram {lead}
numpy.lib.histograms

## <module>#assign:IGNORED_FUNCTIONS~2/item:np.dot {lead}
TODO!!

## <module>#assign:IGNORED_FUNCTIONS~3 {lead}
Really should do these...

## <module>#if:NUMPY_LT_1_23/assign:IGNORED_FUNCTIONS/item:np.alen {lead}
Deprecated, removed in numpy 1.23

## <module>#assign:UNSUPPORTED_FUNCTIONS~2 {lead}
Explicitly unsupported functions

## <module>#assign:UNSUPPORTED_FUNCTIONS~3 {lead}
No support for the functions also not supported by Quantity
(io, polynomial, etc.).

## _get_data_and_masks {doc}
Separate out arguments into tuples of data and masks.

    An all-False mask is created if an argument does not have a mask.
    

## datetime_as_string#decorator:dispatched_function {lead}
Following are simple ufunc-like functions which should just copy the mask.

## masked_a_helper#decorator:apply_to_both {lead}
Following are simple functions related to shapes, where the same function
should be applied to the data and the mask.  They cannot all share the
same helper, because the first arguments have different names.

## broadcast_to {doc}
Broadcast array to the given shape.

    Like `numpy.broadcast_to`, and applied to both unmasked data and mask.
    Note that ``subok`` is taken to mean whether or not subclasses of
    the unmasked data and mask are allowed, i.e., for ``subok=False``,
    a `~astropy.utils.masked.MaskedNDArray` will be returned.
    

## empty_like {doc}
Return a new array with the same shape and type as a given array.

    Like `numpy.empty_like`, but will add an empty mask.
    

## zeros_like {doc}
Return an array of zeros with the same shape and type as a given array.

    Like `numpy.zeros_like`, but will add an all-false mask.
    

## ones_like {doc}
Return an array of ones with the same shape and type as a given array.

    Like `numpy.ones_like`, but will add an all-false mask.
    

## full_like {doc}
Return a full array with the same shape and type as a given array.

    Like `numpy.full_like`, but with a mask that is also set.
    If ``fill_value`` is `numpy.ma.masked`, the data will be left unset
    (i.e., as created by `numpy.empty_like`).
    

## put {doc}
Replaces specified elements of an array with given values.

    Like `numpy.put`, but for masked array ``a`` and possibly masked
    value ``v``.  Masked indices ``ind`` are not supported.
    

## put#call:np.put {lead}
v_mask of None will be correctly interpreted as False.

## putmask {doc}
Changes elements of an array based on conditional and input values.

    Like `numpy.putmask`, but for masked array ``a`` and possibly masked
    ``values``.  Masked ``mask`` is not supported.
    

## place {doc}
Change elements of an array based on conditional and input values.

    Like `numpy.place`, but for masked array ``a`` and possibly masked
    ``values``.  Masked ``mask`` is not supported.
    

## copyto {doc}
Copies values from one array to another, broadcasting as necessary.

    Like `numpy.copyto`, but for masked destination ``dst`` and possibly
    masked source ``src``.
    

## bincount {doc}
Count number of occurrences of each value in array of non-negative ints.

    Like `numpy.bincount`, but masked entries in ``x`` will be skipped.
    Any masked entries in ``weights`` will lead the corresponding bin to
    be masked.
    

## bincount#if:isinstance(x, Masked) and x.ndim <= 1/if:weights is not None and weights.ndim == x.ndim {lead}
let other dimensions lead to errors.

## sort_complex#assign:b {lead}
Just a copy of function_base.sort_complex, to avoid the asarray.

## block#import:astropy.utils.masked {lead}
We need to override block since the numpy implementation can take two
different paths, one for concatenation, one for creating a large empty
result array in which parts are set.  Each assumes array input and
cannot be used directly.  Since it would be very costly to inspect all
arrays and then turn them back into a nested list, we just copy here the
second implementation, np.core.shape_base._block_slicing, since it is
shortest and easiest.

## broadcast_arrays {doc}
Broadcast arrays to a common shape.

    Like `numpy.broadcast_arrays`, applied to both unmasked data and masks.
    Note that ``subok`` is taken to mean whether or not subclasses of
    the unmasked data and masks are allowed, i.e., for ``subok=False``,
    `~astropy.utils.masked.MaskedNDArray` instances will be returned.
    

## insert {doc}
Insert values along the given axis before the given indices.

    Like `numpy.insert` but for possibly masked ``arr`` and ``values``.
    Masked ``obj`` is not supported.
    

## count_nonzero~1 {doc}
Counts the number of non-zero values in the array ``a``.

        Like `numpy.count_nonzero`, with masked values counted as 0 or `False`.
        

## count_nonzero~2 {doc}
Counts the number of non-zero values in the array ``a``.

        Like `numpy.count_nonzero`, with masked values counted as 0 or `False`.
        

## _masked_median_1d#assign:unmasked {lead}
TODO: need an in-place mask-sorting option.

## _masked_median#if:axis is None or a.ndim == 1 {lead}
As for np.nanmedian, but without a fast option as yet.

## _masked_quantile_1d {doc}

    Private function for rank 1 arrays. Compute quantile ignoring NaNs.
    See nanpercentile for parameter usage
    

## _masked_quantile#if:axis is None or a.ndim == 1 {lead}
As for np.nanmedian, but without a fast option as yet.

## _masked_quantile#if:axis is None or a.ndim == 1/else/if:q.ndim != 0 {lead}
apply_along_axis fills in collapsed axis with results.
Move that axis to the beginning to match percentile's
convention.

## choose {doc}
Construct an array from an index array and a set of arrays to choose from.

    Like `numpy.choose`.  Masked indices in ``a`` will lead to masked output
    values and underlying data values are ignored if out of bounds (for
    ``mode='raise'``).  Any values masked in ``choices`` will be propagated
    if chosen.

    

## choose#if:a_mask is not None and mode == 'raise'/assign:a_data {lead}
Avoid raising on masked indices.

## select {doc}
Return an array drawn from elements in choicelist, depending on conditions.

    Like `numpy.select`, with masks in ``choicelist`` are propagated.
    Any masks in ``condlist`` are ignored.

    

## piecewise {doc}
Evaluate a piecewise-defined function.

    Like `numpy.piecewise` but for masked input array ``x``.
    Any masks in ``condlist`` are ignored.

    

## piecewise#assign:n2 {lead}
Copied implementation from numpy.lib.function_base.piecewise,
just to ensure output is Masked.

## piecewise#if:np.isscalar(condlist) or ( not isinstance(condlist[0], (list, np.ndarray)) and x.ndim != 0) {lead}
undocumented: single condition is promoted to a list of one condition

## piecewise#if:n == n2 - 1 {trail}
compute the "otherwise" condition.

## piecewise#assign:y {lead}
The one real change...

## interp {doc}
One-dimensional linear interpolation.

    Like `numpy.interp`, but any masked points in ``xp`` and ``fp``
    are ignored.  Any masked values in ``x`` will still be evaluated,
    but masked on output.
    

## interp#if:isinstance(xp, Masked) or isinstance(fp, Masked)/if:xp.ndim == fp.ndim == 1/assign:m {lead}
Avoid making arrays 1-D; will just raise below.

## lexsort {doc}
Perform an indirect stable sort using a sequence of keys.

    Like `numpy.lexsort` but for possibly masked ``keys``.  Masked
    values are sorted towards the end for each key.
    

## lexsort#import:.core {lead}
Sort masks to the end.

## lexsort#for:key in keys/if:isinstance(key, Masked)/assign:new_key {lead}
If there are other keys below, want to be sure that
for masked values, those other keys set the order.

## apply_over_axes#assign:val {lead}
Copied straight from numpy/lib/shape_base, just to omit its
val = asarray(a); if only it had been asanyarray, or just not there
since a is assumed to an an array in the next line...
Which is what we do here - we can only get here if it is Masked.

## MaskedFormat {doc}
Formatter for masked array scalars.

    For use in `numpy.array2string`, wrapping the regular formatters such
    that if a value is masked, its formatted string is replaced.

    Typically initialized using the ``from_data`` class method.
    

## MaskedFormat.__init__#assign:ffs {lead}
Special case for structured void and subarray: we need to make all the
format functions for the items masked as well.
TODO: maybe is a separate class is more logical?

## MaskedFormat.__init__#if:ffs/assign:self.format_function.format_functions {lead}
StructuredVoidFormat: multiple format functions to be changed.

## MaskedFormat.__init__#if:ff/assign:self.format_function.format_function {lead}
SubarrayFormat: change format function for the elements.

## MaskedFormat.__call__#if:x.dtype.names/return {lead}
The replacement of x with a list is needed because the function
inside StructuredVoidFormat iterates over x, which works for an
np.void but not an array scalar.

## MaskedFormat.__call__#if:x.shape/return {lead}
For a subarray pass on the data directly, since the
items will be iterated on inside the function.

## MaskedFormat.__call__#assign:string {lead}
Single element: first just typeset it normally, replace with masked
string if needed.

## MaskedFormat.__call__#if:x.mask/assign:n {lead}
Strikethrough would be neat, but terminal needs a different
formatting than, say, jupyter notebook.
return "\x1B[9m"+string+"\x1B[29m"
return ''.join(s+'\u0336' for s in string)

## _array2string#import:numpy.core.arrayprint {lead}
Mostly copied from numpy.core.arrayprint, except:
- The format function is wrapped in a mask-aware class;
- Arrays scalars are not cast as arrays.

## _array2string#assign:format_function {lead}
find the right formatting function for the array

## _array2string#assign:next_line_prefix~1 {lead}
skip over "["

## _array2string#assign:next_line_prefix~2 {lead}
skip over array(

## array2string#import:numpy.core.arrayprint {lead}
Copied from numpy.core.arrayprint, but using _array2string above.

## array2string#if:a.size == 0 {lead}
treat as a null array if any of shape elements == 0

## array_str#return {lead}
Override to avoid special treatment of array scalars.

## _nanfunc_fill_values {lead}
For the nanfunctions, we just treat any nan as an additional mask.

## masked_nanfunc#if:fill_value is not None/assign:doc {lead}
sum, cumsum, prod, cumprod

## <module>#assign:__all__~2 {lead}
Add any dispatched or helper function that has a docstring to
__all__, so they will be typeset by sphinx. The logic is that for
those presumably the use of the mask is not entirely obvious.
