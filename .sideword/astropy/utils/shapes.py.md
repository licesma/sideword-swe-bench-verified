---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}
The ShapedLikeNDArray mixin class and shape-related functions.

## NDArrayShapeMethods {doc}
Mixin class to provide shape-changing methods.

    The class proper is assumed to have some underlying data, which are arrays
    or array-like structures. It must define a ``shape`` property, which gives
    the shape of those data, as well as an ``_apply`` method that creates a new
    instance in which a `~numpy.ndarray` method has been applied to those.

    Furthermore, for consistency with `~numpy.ndarray`, it is recommended to
    define a setter for the ``shape`` property, which, like the
    `~numpy.ndarray.shape` property allows in-place reshaping the internal data
    (and, unlike the ``reshape`` method raises an exception if this is not
    possible).

    This class only provides the shape-changing methods and is meant in
    particular for `~numpy.ndarray` subclasses that need to keep track of
    other arrays.  For other classes, `~astropy.utils.shapes.ShapedLikeNDArray`
    is recommended.

    

## NDArrayShapeMethods.__getitem__ {lead}
Note to developers: if new methods are added here, be sure to check that
they work properly with the classes that use this, such as Time and
BaseRepresentation, i.e., look at their ``_apply`` methods and add
relevant tests.  This is particularly important for methods that imply
copies rather than views of data (see the special-case treatment of
'flatten' in Time).

## NDArrayShapeMethods.copy {doc}
Return an instance containing copies of the internal data.

        Parameters are as for :meth:`~numpy.ndarray.copy`.
        

## NDArrayShapeMethods.reshape {doc}
Returns an instance containing the same data with a new shape.

        Parameters are as for :meth:`~numpy.ndarray.reshape`.  Note that it is
        not always possible to change the shape of an array without copying the
        data (see :func:`~numpy.reshape` documentation). If you want an error
        to be raise if the data is copied, you should assign the new shape to
        the shape attribute (note: this may not be implemented for all classes
        using ``NDArrayShapeMethods``).
        

## NDArrayShapeMethods.ravel {doc}
Return an instance with the array collapsed into one dimension.

        Parameters are as for :meth:`~numpy.ndarray.ravel`. Note that it is
        not always possible to unravel an array without copying the data.
        If you want an error to be raise if the data is copied, you should
        should assign shape ``(-1,)`` to the shape attribute.
        

## NDArrayShapeMethods.flatten {doc}
Return a copy with the array collapsed into one dimension.

        Parameters are as for :meth:`~numpy.ndarray.flatten`.
        

## NDArrayShapeMethods.transpose {doc}
Return an instance with the data transposed.

        Parameters are as for :meth:`~numpy.ndarray.transpose`.  All internal
        data are views of the data of the original.
        

## NDArrayShapeMethods.T {doc}
Return an instance with the data transposed.

        Parameters are as for :attr:`~numpy.ndarray.T`.  All internal
        data are views of the data of the original.
        

## NDArrayShapeMethods.swapaxes {doc}
Return an instance with the given axes interchanged.

        Parameters are as for :meth:`~numpy.ndarray.swapaxes`:
        ``axis1, axis2``.  All internal data are views of the data of the
        original.
        

## NDArrayShapeMethods.diagonal {doc}
Return an instance with the specified diagonals.

        Parameters are as for :meth:`~numpy.ndarray.diagonal`.  All internal
        data are views of the data of the original.
        

## NDArrayShapeMethods.squeeze {doc}
Return an instance with single-dimensional shape entries removed.

        Parameters are as for :meth:`~numpy.ndarray.squeeze`.  All internal
        data are views of the data of the original.
        

## NDArrayShapeMethods.take {doc}
Return a new instance formed from the elements at the given indices.

        Parameters are as for :meth:`~numpy.ndarray.take`, except that,
        obviously, no output array can be given.
        

## ShapedLikeNDArray {doc}
Mixin class to provide shape-changing methods.

    The class proper is assumed to have some underlying data, which are arrays
    or array-like structures. It must define a ``shape`` property, which gives
    the shape of those data, as well as an ``_apply`` method that creates a new
    instance in which a `~numpy.ndarray` method has been applied to those.

    Furthermore, for consistency with `~numpy.ndarray`, it is recommended to
    define a setter for the ``shape`` property, which, like the
    `~numpy.ndarray.shape` property allows in-place reshaping the internal data
    (and, unlike the ``reshape`` method raises an exception if this is not
    possible).

    This class also defines default implementations for ``ndim`` and ``size``
    properties, calculating those from the ``shape``.  These can be overridden
    by subclasses if there are faster ways to obtain those numbers.

    

## ShapedLikeNDArray.shape#decorator:property {lead}
Note to developers: if new methods are added here, be sure to check that
they work properly with the classes that use this, such as Time and
BaseRepresentation, i.e., look at their ``_apply`` methods and add
relevant tests.  This is particularly important for methods that imply
copies rather than views of data (see the special-case treatment of
'flatten' in Time).

## ShapedLikeNDArray.shape {doc}
The shape of the underlying data.

## ShapedLikeNDArray._apply {doc}
Create a new instance, with ``method`` applied to underlying data.

        The method is any of the shape-changing methods for `~numpy.ndarray`
        (``reshape``, ``swapaxes``, etc.), as well as those picking particular
        elements (``__getitem__``, ``take``, etc.). It will be applied to the
        underlying arrays (e.g., ``jd1`` and ``jd2`` in `~astropy.time.Time`),
        with the results used to create a new instance.

        Parameters
        ----------
        method : str
            Method to be applied to the instance's internal data arrays.
        args : tuple
            Any positional arguments for ``method``.
        kwargs : dict
            Any keyword arguments for ``method``.

        

## ShapedLikeNDArray.ndim {doc}
The number of dimensions of the instance and underlying arrays.

## ShapedLikeNDArray.size {doc}
The size of the object, as calculated from its shape.

## ShapedLikeNDArray.__bool__ {doc}
Any instance should evaluate to True, except when it is empty.

## ShapedLikeNDArray.__iter__.self_iter {lead}
We cannot just write a generator here, since then the above error
would only be raised once we try to use the iterator, rather than
upon its definition using iter(self).

## ShapedLikeNDArray._APPLICABLE_FUNCTIONS {lead}
Functions that change shape or essentially do indexing.

## ShapedLikeNDArray._METHOD_FUNCTIONS {lead}
Functions that themselves defer to a method. Those are all
defined in np.core.fromnumeric, but exclude alen as well as
sort and partition, which make copies before calling the method.

## ShapedLikeNDArray#assign:_METHOD_FUNCTIONS[np.copy] {lead}
Add np.copy, which we may as well let defer to our method.

## ShapedLikeNDArray.__array_function__ {lead}
Could be made to work with a bit of effort:
np.where, np.compress, np.extract,
np.diag_indices_from, np.triu_indices_from, np.tril_indices_from
np.tile, np.repeat (need .repeat method)
TODO: create a proper implementation.
Furthermore, some arithmetic functions such as np.mean, np.median,
could work for Time, and many more for TimeDelta, so those should
override __array_function__.

## ShapedLikeNDArray.__array_function__ {doc}
Wrap numpy functions that make sense.

## ShapedLikeNDArray.__array_function__#if:function in self._APPLICABLE_FUNCTIONS/if:function is np.broadcast_to/call:kwargs.setdefault {lead}
Ensure that any ndarray subclasses used are
properly propagated.

## ShapedLikeNDArray.__array_function__#if:self is args[0] and function in self._METHOD_FUNCTIONS {lead}
For functions that defer to methods, use the corresponding
method/attribute if we have it.  Otherwise, fall through.

## ShapedLikeNDArray.__array_function__#if:self is args[0] and function in self._METHOD_FUNCTIONS/if:method is not None/if:callable(method)/else/return {lead}
For np.shape, etc., just return the attribute.

## ShapedLikeNDArray.__array_function__#return {lead}
Fall-back, just pass the arguments on since perhaps the function
works already (see above).

## check_broadcast {doc}

    Determines whether two or more Numpy arrays can be broadcast with each
    other based on their shape tuple alone.

    Parameters
    ----------
    *shapes : tuple
        All shapes to include in the comparison.  If only one shape is given it
        is passed through unmodified.  If no shapes are given returns an empty
        `tuple`.

    Returns
    -------
    broadcast : `tuple`
        If all shapes are mutually broadcastable, returns a tuple of the full
        broadcast shape.
    

## check_broadcast#for:dims in zip_longest(*reversed_shapes, fillvalue=1)/for:idx, dim in enumerate(dims)/if:max_dim == 1/assign:max_dim {lead}
The first dimension of size greater than 1

## unbroadcast {doc}

    Given an array, return a new array that is the smallest subset of the
    original array that can be re-broadcasted back to the original array.

    See https://stackoverflow.com/questions/40845769/un-broadcasting-numpy-arrays
    for more details.
    

## unbroadcast#assign:first_not_unity {lead}
Remove leading ones, which are not needed in numpy broadcasting.

## simplify_basic_index {doc}

    Given a Numpy basic index, return a tuple of integers and slice objects
    with no default values (`None`) if possible.

    If one of the dimensions has a slice and the step is negative and the stop
    value of the slice was originally `None`, the new stop value of the slice
    may still be set to `None`.

    For more information on valid basic indices, see
    https://numpy.org/doc/stable/user/basics.indexing.html#basic-indexing

    Parameters
    ----------
    basic_index
        A valid Numpy basic index
    shape
        The shape of the array being indexed
    

## simplify_basic_index#if:not isinstance(basic_index, (tuple, list)) {trail}
We just have a single int

## simplify_basic_index#if:Ellipsis in new_index/assign:e_ind {lead}
Replace the Ellipsis with the correct number of slice(None)s

## simplify_basic_index#for:i in range(ndim)/if:i < len(new_index)/if:isinstance(slc, slice)/if:indices[1] == -1 {lead}
The following case is the only one where slice(*indices) does
not give the 'correct' answer because it will set stop to -1
which means the last element in the array.
