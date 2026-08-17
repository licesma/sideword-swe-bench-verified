---
style: numpy
---

## <module>#import:builtins {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

Built-in mask mixin class.

The design uses `Masked` as a factory class which automatically
generates new subclasses for any data class that is itself a
subclass of a predefined masked class, with `MaskedNDArray`
providing such a predefined class for `~numpy.ndarray`.

Generally, any new predefined class should override the
``from_unmasked(data, mask, copy=False)`` class method that
creates an instance from unmasked data and a mask, as well as
the ``unmasked`` property that returns just the data.
The `Masked` class itself provides a base ``mask`` property,
which can also be overridden if needed.



## Masked {doc}
A scalar value or array of values with associated mask.

    The resulting instance will take its exact type from whatever the
    contents are, with the type generated on the fly as needed.

    Parameters
    ----------
    data : array-like
        The data for which a mask is to be added.  The result will be a
        a subclass of the type of ``data``.
    mask : array-like of bool, optional
        The initial mask to assign.  If not given, taken from the data.
    copy : bool
        Whether the data and mask should be copied. Default: `False`.

    

## Masked.__new__#if:cls is Masked/if:not kwargs and len(args) == 1 and isinstance(args[0], type) {lead}
Initializing with Masked itself means we're in "factory mode".

## Masked.__new__#if:cls is Masked/if:not kwargs and len(args) == 1 and isinstance(args[0], type)/return {lead}
Create a new masked class.

## Masked.__new__#if:cls is Masked/else/return {lead}
Otherwise we're a subclass and should just pass information on.

## Masked.__init_subclass__ {doc}
Register a Masked subclass.

        Parameters
        ----------
        base_cls : type, optional
            If given, it is taken to mean that ``cls`` can be used as
            a base for masked versions of all subclasses of ``base_cls``,
            so it is registered as such in ``_base_classes``.
        data_cls : type, optional
            If given, ``cls`` should will be registered as the masked version of
            ``data_cls``.  Will set the private ``cls._data_cls`` attribute,
            and auto-generate a docstring if not present already.
        **kwargs
            Passed on for possible further initialization by superclasses.

        

## Masked.from_unmasked#decorator:classmethod {lead}
This base implementation just uses the class initializer.
Subclasses can override this in case the class does not work
with this signature, or to provide a faster implementation.

## Masked.from_unmasked {doc}
Create an instance from unmasked data and a mask.

## Masked._get_masked_cls {doc}
Get the masked wrapper for a given data class.

        If the data class does not exist yet but is a subclass of any of the
        registered base data classes, it is automatically generated
        (except we skip `~numpy.ma.MaskedArray` subclasses, since then the
        masking mechanisms would interfere).
        

## Masked._get_masked_cls#if:masked_cls is None/for:mro_item in data_cls.__mro__ {lead}
Walk through MRO and find closest base data class.
Note: right now, will basically always be ndarray, but
one could imagine needing some special care for one subclass,
which would then get its own entry.  E.g., if MaskedAngle
defined something special, then MaskedLongitude should depend
on it.

## Masked._get_masked_cls#if:masked_cls is None/for:mro_item in data_cls.__mro__/else/return {lead}
Just hope that MaskedNDArray can handle it.
TODO: this covers the case where a user puts in a list or so,
but for those one could just explicitly do something like
_masked_classes[list] = MaskedNDArray.

## Masked._get_masked_cls#if:masked_cls is None/assign:masked_cls {lead}
Create (and therefore register) new Masked subclass for the
given data_cls.

## Masked._get_data_and_mask {doc}
Split data into unmasked and mask, if present.

        Parameters
        ----------
        data : array-like
            Possibly masked item, judged by whether it has a ``mask`` attribute.
            If so, checks for being an instance of `~astropy.utils.masked.Masked`
            or `~numpy.ma.MaskedArray`, and gets unmasked data appropriately.
        allow_ma_masked : bool, optional
            Whether or not to process `~numpy.ma.masked`, i.e., an item that
            implies no data but the presence of a mask.

        Returns
        -------
        unmasked, mask : array-like
            Unmasked will be `None` for `~numpy.ma.masked`.

        Raises
        ------
        ValueError
            If `~numpy.ma.masked` is passed in and ``allow_ma_masked`` is not set.

        

## Masked._get_mask {doc}
The mask.

        If set, replace the original mask, with whatever it is set with,
        using a view if no broadcasting or type conversion is required.
        

## Masked._mask {lead}
This will fail (correctly) if not broadcastable.

## Masked._set_mask#if:ma.shape != self.shape/elif:ma is mask/assign:self._mask {lead}
Even if not copying use a view so that shape setting
does not propagate.

## Masked.unmasked#decorator:property {lead}
Note: subclass should generally override the unmasked property.
This one assumes the unmasked data is stored in a private attribute.

## Masked.unmasked {doc}
The unmasked values.

        See Also
        --------
        astropy.utils.masked.Masked.filled
        

## Masked.filled {doc}
Get a copy of the underlying data, with masked values filled in.

        Parameters
        ----------
        fill_value : object
            Value to replace masked values with.

        See Also
        --------
        astropy.utils.masked.Masked.unmasked
        

## Masked._apply#if:callable(method) {lead}
Required method for NDArrayShapeMethods, to help provide __getitem__
and shape-changing methods.

## MaskedInfoBase.__init__#if:bound {lead}
If bound to a data object instance then create the dict of attributes
which stores the info attribute values.

## MaskedInfoBase.serialize_method {lead}
Specify how to serialize this object depending on context.

## MaskedNDArrayInfo {doc}

    Container for meta information like name, description, format.
    

## MaskedNDArrayInfo.attr_names {lead}
Add `serialize_method` attribute to the attrs that MaskedNDArrayInfo knows
about.  This allows customization of the way that MaskedColumn objects
get written to file depending on format.  The default is to use whatever
the writer would normally do, which in the case of FITS or ECSV is to use
a NULL value within the data itself.  If serialize_method is 'data_mask'
then the mask is explicitly written out as a separate column if there
are any masked values.  This is the same as for MaskedColumn.

## MaskedNDArrayInfo._represent_as_dict_primary_data {lead}
When `serialize_method` is 'data_mask', and data and mask are being written
as separate columns, use column names <name> and <name>.mask (instead
of default encoding as <name>.data and <name>.mask).

## MaskedNDArrayInfo._represent_as_dict#assign:method {lead}
If the serialize method for this context (e.g. 'fits' or 'ecsv') is
'data_mask', that means to serialize using an explicit mask column.

## MaskedNDArrayInfo._represent_as_dict#if:method == "data_mask"/if:np.any(masked_array.mask)/assign:out["mask"] {lead}
Only if there are actually masked elements do we add the ``mask`` column

## MaskedNDArrayInfo._construct_from_dict#call:map.setdefault {lead}
Override usual handling, since MaskedNDArray takes shape and buffer
as input, which is less useful here.
The map can contain either a MaskedColumn or a Column and a mask.
Extract the mask for the former case.

## MaskedArraySubclassInfo {doc}
Mixin class to create a subclasses such as MaskedQuantityInfo.

## MaskedArraySubclassInfo._represent_as_dict {lead}
This is used below in __init_subclass__, which also inserts a
'serialize_method' attribute in attr_names.

## MaskedArraySubclassInfo._represent_as_dict#assign:out {lead}
Use the data_cls as the class name for serialization,
so that we do not have to store all possible masked classes
in astropy.table.serialize.__construct_mixin_classes.

## _comparison_method {doc}

    Create a comparison operator for MaskedNDArray.

    Needed since for string dtypes the base operators bypass __array_ufunc__
    and hence return unmasked results.
    

## MaskedIterator {doc}

    Flat iterator object to iterate over Masked Arrays.

    A `~astropy.utils.masked.MaskedIterator` iterator is returned by ``m.flat``
    for any masked array ``m``.  It allows iterating over the array as if it
    were a 1-D array, either in a for-loop or by calling its `next` method.

    Iteration is done in C-contiguous style, with the last index varying the
    fastest. The iterator can also be indexed using basic slicing or
    advanced indexing.

    Notes
    -----
    The design of `~astropy.utils.masked.MaskedIterator` follows that of
    `~numpy.ma.core.MaskedIterator`.  It is not exported by the
    `~astropy.utils.masked` module.  Instead of instantiating directly,
    use the ``flat`` method in the masked array instance.
    

## MaskedIterator.__getitem__#if:not isinstance(out, np.ndarray) {lead}
For single elements, ndarray.flat.__getitem__ returns scalars; these
need a new view as a Masked array.

## MaskedIterator.__next__ {doc}

        Return the next value, or raise StopIteration.
        

## MaskedNDArray.__new__ {doc}
Get data class instance from arguments and then set mask.

## MaskedNDArray.__init_subclass__#if:"__new__" not in cls.__dict__ {lead}
For all subclasses we should set a default __new__ that passes on
arguments other than mask to the data class, and then sets the mask.

## MaskedNDArray.__init_subclass__.__new__ {doc}
Get data class instance from arguments and then set mask.

## MaskedNDArray.__init_subclass__.__new__#assign:self {lead}
Need to explicitly mention classes outside of class definition.

## MaskedNDArray.from_unmasked#decorator:classmethod {lead}
The two pieces typically overridden.

## MaskedNDArray.from_unmasked#assign:data {lead}
Note: have to override since __new__ would use ndarray.__new__
which expects the shape as its first argument, not an array.

## MaskedNDArray._get_masked_cls#if:data_cls is np.ndarray {lead}
Short-cuts

## MaskedNDArray._get_masked_cls#if:data_cls is np.ndarray/elif:data_cls is None {trail}
for .view()

## MaskedNDArray.flat {doc}
A 1-D iterator over the Masked array.

        This returns a ``MaskedIterator`` instance, which behaves the same
        as the `~numpy.flatiter` instance returned by `~numpy.ndarray.flat`,
        and is similar to Python's built-in iterator, except that it also
        allows assignment.
        

## MaskedNDArray._baseclass {doc}
Work-around for MaskedArray initialization.

        Allows the base class to be inferred correctly when a masked instance
        is used to initialize (or viewed as) a `~numpy.ma.MaskedArray`.

        

## MaskedNDArray.view {doc}
New view of the masked array.

        Like `numpy.ndarray.view`, but always returning a masked array subclass.
        

## MaskedNDArray.__array_finalize__#if:obj is None or obj.__class__ is np.ndarray {lead}
If we're a new object or viewing an ndarray, nothing has to be done.

## MaskedNDArray.__array_finalize__#assign:super_array_finalize {lead}
Logically, this should come from ndarray and hence be None, but
just in case someone creates a new mixin, we check.

## MaskedNDArray.__array_finalize__#if:self._mask is None/call:self._set_mask {lead}
Got here after, e.g., a view of another masked class.
Get its mask, or initialize ours.

## MaskedNDArray.shape~1 {doc}
The shape of the data and the mask.

        Usually used to get the current shape of an array, but may also be
        used to reshape the array in-place by assigning a tuple of array
        dimensions to it.  As with `numpy.reshape`, one of the new shape
        dimensions can be -1, in which case its value is inferred from the
        size of the array and the remaining dimensions.

        Raises
        ------
        AttributeError
            If a copy is required, of either the data or the mask.

        

## MaskedNDArray.shape~1#return {lead}
Redefinition to allow defining a setter and add a docstring.

## MaskedNDArray.shape~2#try {lead}
Reshape array proper in try/except just in case some broadcasting
or so causes it to fail.

## MaskedNDArray.shape~2#try/except:Exception/if:"could not broadcast" in exc.args[0] {lead}
Given that the mask reshaping succeeded, the only logical
reason for an exception is something like a broadcast error in
in __array_finalize__, or a different memory ordering between
mask and data.  For those, give a more useful error message;
otherwise just raise the error.

## MaskedNDArray.__eq__#assign:other {lead}
For structured arrays, we treat this as a reduction over the fields,
where masked fields are skipped and thus do not influence the result.

## MaskedNDArray.__ne__#assign:other {lead}
For structured arrays, we treat this as a reduction over the fields,
where masked fields are skipped and thus do not influence the result.

## MaskedNDArray._combine_masks {doc}
Combine masks, possibly storing it in some output.

        Parameters
        ----------
        masks : tuple of array of bool or None
            Input masks.  Any that are `None` or `False` are ignored.
            Should broadcast to each other.
        out : output mask array, optional
            Possible output array to hold the result.
        where : array of bool, optional
            Which elements of the output array to fill.
        copy : bool optional
            Whether to ensure a copy is made. Only relevant if a single
            input mask is not `None`, and ``out`` is not given.
        

## MaskedNDArray.__array_ufunc__#if:out is not None/for:d, m in zip(out_unmasked, out_masks)/if:m is None/if:d is not None {lead}
TODO: allow writing to unmasked output if nothing is masked?

## MaskedNDArray.__array_ufunc__#assign:where {lead}
TODO: where is only needed for __call__ and reduce;
this is very fast, but still worth separating out?

## MaskedNDArray.__array_ufunc__#if:ufunc.signature/if:"axes" in kwargs {lead}
We're dealing with a gufunc. For now, only deal with
np.matmul and gufuncs for which the mask of any output always
depends on all core dimension values of all inputs.
Also ignore axes keyword for now...
TODO: in principle, it should be possible to generate the mask
purely based on the signature.

## MaskedNDArray.__array_ufunc__#if:ufunc.signature/if:ufunc is np.matmul/assign:unmasked {lead}
np.matmul is tricky and its signature cannot be parsed by
_parse_gufunc_signature.

## MaskedNDArray.__array_ufunc__#if:ufunc.signature/if:ufunc is np.matmul/else/assign:in_sig, out_sig {lead}
Parse signature with private numpy function. Note it
cannot handle spaces in tuples, so remove those.

## MaskedNDArray.__array_ufunc__#if:ufunc.signature/if:ufunc is np.matmul/else/for:sig, mask in zip(in_sig, masks)/if:mask is not None/if:sig/assign:mask {lead}
Input has core dimensions.  Assume that if any
value in those is masked, the output will be
masked too (TODO: for multiple core dimensions
this may be too strong).

## MaskedNDArray.__array_ufunc__#if:ufunc.signature/if:ufunc is np.matmul/else/for:os in out_sig/if:os/assign:result_mask {lead}
Output has core dimensions.  Assume all those
get the same mask.

## MaskedNDArray.__array_ufunc__#if:ufunc.signature/elif:method == "__call__"/assign:mask {lead}
Regular ufunc call.
Combine the masks from the input, possibly selecting elements.

## MaskedNDArray.__array_ufunc__#if:ufunc.signature/elif:method == "__call__"/if:where_mask is not None {lead}
If relevant, also mask output elements for which where was masked.

## MaskedNDArray.__array_ufunc__#if:ufunc.signature/elif:method == "outer"/assign:m0, m1 {lead}
Must have two arguments; adjust masks as will be done for data.

## MaskedNDArray.__array_ufunc__#if:ufunc.signature/elif:method in {"reduce", "accumulate"}/assign:mask {lead}
Reductions like np.add.reduce (sum).
Treat any masked where as if the input element was masked.

## MaskedNDArray.__array_ufunc__#if:ufunc.signature/elif:method in {"reduce", "accumulate"}/if:mask is not False/if:method == "reduce" {lead}
By default, we simply propagate masks, since for
things like np.sum, it makes no sense to do otherwise.
Individual methods need to override as needed.

## MaskedNDArray.__array_ufunc__#if:ufunc.signature/elif:method in {"reduce", "accumulate"}/if:mask is not False/if:method == "reduce"/if:where_unmasked is not True/assign:mask {lead}
Mask also whole rows in which no elements were selected;
those will have been left as unmasked above.

## MaskedNDArray.__array_ufunc__#if:ufunc.signature/elif:method in {"reduce", "accumulate"}/if:mask is not False/if:method == "reduce"/else/assign:axis {lead}
Accumulate

## MaskedNDArray.__array_ufunc__#if:ufunc.signature/elif:method in {"reduce", "accumulate"}/if:mask is not False/elif:out is None/return {lead}
Can only get here if neither input nor output was masked, but
perhaps where was masked (possible in "not NUMPY_LT_1_25" and
in NUMPY_LT_1_21 (latter also allowed axis).
We don't support this.

## MaskedNDArray.__array_ufunc__#if:result is None/return {lead}
This happens for the "at" method.

## MaskedNDArray.__array_function__#if:function in MASKED_SAFE_FUNCTIONS {lead}
TODO: go through functions systematically to see which ones
work and/or can be supported.

## MaskedNDArray.__array_function__#if:function in MASKED_SAFE_FUNCTIONS/else/return {lead}
By default, just pass it through for now.

## MaskedNDArray._not_implemented_or_raise#if:any(issubclass(t, np.ndarray) and not issubclass(t, Masked) for t in types) {lead}
Our function helper or dispatcher found that the function does not
work with Masked.  In principle, there may be another class that
knows what to do with us, for which we should return NotImplemented.
But if there is ndarray (or a non-Masked subclass of it) around,
it quite likely coerces, so we should just break.

## MaskedNDArray._masked_result#if:out is None/return {lead}
Note that we cannot count on result being the same class as
'self' (e.g., comparison of quantity results in an ndarray, most
operations on Longitude and Latitude result in Angle or
Quantity), so use Masked to determine the appropriate class.

## MaskedNDArray._masked_result#assert:isinstance(out, Masked) {lead}
TODO: remove this sanity check once test cases are more complete.

## MaskedNDArray._masked_result#if:out._mask is not mask {lead}
If we have an output, the result was written in-place, so we should
also write the mask in-place (if not done already in the code).

## MaskedNDArray._reduce_defaults {lead}
Below are ndarray methods that need to be overridden as masked elements
need to be skipped and/or an initial value needs to be set.

## MaskedNDArray._reduce_defaults {doc}
Get default where and initial for masked reductions.

        Generally, the default should be to skip all masked elements.  For
        reductions such as np.minimum.reduce, we also need an initial value,
        which can be determined using ``initial_func``.

        

## MaskedNDArray.trace#assign:diagonal {lead}
Unfortunately, cannot override the call to diagonal inside trace, so
duplicate implementation in numpy/core/src/multiarray/calculation.c.

## MaskedNDArray.choose#return {lead}
Let __array_function__ take care since choices can be masked too.

## MaskedNDArray.argmin~1#assign:at_min {lead}
Todo: should this return a masked integer array, with masks
if all elements were masked?

## MaskedNDArray.argmin~2#assign:at_min {lead}
Todo: should this return a masked integer array, with masks
if all elements were masked?

## MaskedNDArray.argsort {doc}
Returns the indices that would sort an array.

        Perform an indirect sort along the given axis on both the array
        and the mask, with masked items being sorted to the end.

        Parameters
        ----------
        axis : int or None, optional
            Axis along which to sort.  The default is -1 (the last axis).
            If None, the flattened array is used.
        kind : str or None, ignored.
            The kind of sort.  Present only to allow subclasses to work.
        order : str or list of str.
            For an array with fields defined, the fields to compare first,
            second, etc.  A single field can be specified as a string, and not
            all fields need be specified, but unspecified fields will still be
            used, in dtype order, to break ties.

        Returns
        -------
        index_array : ndarray, int
            Array of indices that sorts along the specified ``axis``.  Use
            ``np.take_along_axis(self, index_array, axis=axis)`` to obtain
            the sorted array.

        

## MaskedNDArray.argsort#if:self.dtype.names/if:order is None {lead}
As done inside the argsort implementation in multiarray/methods.c.

## MaskedNDArray.sort {doc}
Sort an array in-place. Refer to `numpy.sort` for full documentation.

## MaskedNDArray.sort#assign:indices {lead}
TODO: probably possible to do this faster than going through argsort!

## MaskedNDArray.argpartition#return {lead}
TODO: should be possible to do this faster than with a full argsort!

## MaskedNDArray.partition#return {lead}
TODO: should be possible to do this faster than with a full argsort!

## MaskedNDArray.clip {doc}
Return an array whose values are limited to ``[min, max]``.

        Like `~numpy.clip`, but any masked values in ``min`` and ``max``
        are ignored for clipping.  The mask of the input array is propagated.
        

## MaskedNDArray.clip#assign:dmin, mmin {lead}
TODO: implement this at the ufunc level.

## MaskedNDArray.clip#if:mmin is None and mmax is None/return {lead}
Fast path for unmasked max, min.

## MaskedNDArray.mean#assign:is_float16_result {lead}
Implementation based on that in numpy/core/_methods.py
Cast bool, unsigned int, and int to float64 by default,
and do float16 at higher precision.

## MaskedNDArray.mean#assign:n~2 {lead}
catch the case when an axis is fully masked to prevent div by zero:

## MaskedNDArray.mean#assign:result.unmasked[neq0] {lead}
correct fully-masked slice results to what is expected for 0/0 division

## MaskedNDArray.var#assign:n~1 {lead}
Simplified implementation based on that in numpy/core/_methods.py

## MaskedNDArray.var#if:dtype is None and issubclass(self.dtype.type, (np.integer, np.bool_)) {lead}
Cast bool, unsigned int, and int to float64 by default.

## MaskedNDArray.var#assign:x~2 {trail}
Conjugate just returns x if not complex.

## MaskedNDArray.__bool__#assign:result {lead}
First get result from array itself; this will error if not a scalar.

## MaskedNDArray.__str__ {lead}
Following overrides needed since somehow the ndarray implementation
does not actually call these.

## MaskedRecarray.__array_finalize__ {lead}
Explicit definition since we need to override some methods.

## MaskedRecarray.__array_finalize__#call:super().__array_finalize__ {lead}
recarray.__array_finalize__ does not do super, so we do it
explicitly.

## MaskedRecarray.getfield {lead}
__getattribute__, __setattr__, and field use these somewhat
obscrure ndarray methods.  TODO: override in MaskedNDArray?
