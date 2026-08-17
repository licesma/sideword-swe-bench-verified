---
style: numpy
---

## <module> {doc}
Internal utilities; not for external use

## <module> {lead~1}
Some functions in this module are derived from functions in pandas. For
reference, here is a copy of the pandas copyright notice:

## <module> {lead~2}
BSD 3-Clause License

## <module> {lead~3}
Copyright (c) 2008-2011, AQR Capital Management, LLC, Lambda Foundry, Inc. and PyData Development Team
All rights reserved.

## <module> {lead~4}
Copyright (c) 2011-2022, Open source contributors.

## <module>#import:__future__ {lead~1}
Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

## <module>#import:__future__ {lead~2}
* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.

## <module>#import:__future__ {lead~3}
* Redistributions in binary form must reproduce the above copyright notice,
  this list of conditions and the following disclaimer in the documentation
  and/or other materials provided with the distribution.

## <module>#import:__future__ {lead~4}
* Neither the name of the copyright holder nor the names of its
  contributors may be used to endorse or promote products derived from
  this software without specific prior written permission.

## <module>#import:__future__ {lead~5}
THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE
FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER
CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY,
OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.

## get_valid_numpy_dtype {doc}
Return a numpy compatible dtype from either
    a numpy array or a pandas.Index.

    Used for wrapping a pandas.Index as an xarray,Variable.

    

## get_valid_numpy_dtype#if:isinstance(array, pd.PeriodIndex)/elif:hasattr(array, "categories")/assign:dtype {lead}
category isn't a real numpy dtype

## maybe_coerce_to_str {doc}
maybe coerce a pandas Index back to a nunpy array of type str

    pd.Index uses object-dtype to store str - try to avoid this for coords
    

## maybe_wrap_array {doc}
Wrap a transformed array with __array_wrap__ if it can be done safely.

    This lets us treat arbitrary functions that take and return ndarray objects
    like ufuncs, as long as they return an array with the same shape.
    

## maybe_wrap_array#if:isinstance(new_array, np.ndarray) and new_array.shape == original.shape {lead}
in case func lost array's metadata

## equivalent {doc}
Compare two objects for equivalence (identity or equality), using
    array_equiv if either object is an ndarray. If both objects are lists,
    equivalent is sequentially called on all the elements.
    

## equivalent#import:. {lead}
TODO: refactor to avoid circular import

## peek_at {doc}
Returns the first value from iterable, as well as a new iterator with
    the same content as the original iterable
    

## update_safety_check {doc}
Check the safety of updating one dictionary with another.

    Raises ValueError if dictionaries have non-compatible values for any key,
    where compatibility is determined by identity (they are the same item) or
    the `compat` function.

    Parameters
    ----------
    first_dict, second_dict : dict-like
        All items in the second dictionary are checked against for conflicts
        against items in the first dictionary.
    compat : function, optional
        Binary operator to determine if two values are compatible. By default,
        checks for equivalence.
    

## remove_incompatible_items {doc}
Remove incompatible items from the first dictionary in-place.

    Items are retained if their keys are found in both dictionaries and the
    values are compatible.

    Parameters
    ----------
    first_dict, second_dict : dict-like
        Mappings to merge.
    compat : function, optional
        Binary operator to determine if two values are compatible. By default,
        checks for equivalence.
    

## is_dict_like {lead}
It's probably OK to give this as a TypeGuard; though it's not perfectly robust.

## either_dict_or_kwargs#if:pos_kwargs is None or pos_kwargs == {}/return {lead}
Need an explicit cast to appease mypy due to invariance; see
https://github.com/python/mypy/issues/6228

## <module>#try {lead}
See GH5624, this is a convoluted way to allow type-checking to use `TypeGuard` without
requiring typing_extensions as a required dependency to _run_ the code (it is required
to type-check).

## is_scalar~1 {doc}
Whether to treat a value as a scalar.

            Any non-iterable, string, or 0-D array
            

## is_scalar~2 {doc}
Whether to treat a value as a scalar.

        Any non-iterable, string, or 0-D array
        

## to_0d_object_array {doc}
Given a value, wrap it in a 0-D numpy.ndarray with dtype=object.

## to_0d_array {doc}
Given a value, wrap it in a 0-D numpy.ndarray.

## dict_equiv {doc}
Test equivalence of two dict-like objects. If any of the values are
    numpy arrays, compare them correctly.

    Parameters
    ----------
    first, second : dict-like
        Dictionaries to compare for equality
    compat : function, optional
        Binary operator to determine if two values are compatible. By default,
        checks for equivalence.

    Returns
    -------
    equals : bool
        True if the dictionaries are equal
    

## compat_dict_intersection {doc}
Return the intersection of two dictionaries as a new dictionary.

    Items are retained if their keys are found in both dictionaries and the
    values are compatible.

    Parameters
    ----------
    first_dict, second_dict : dict-like
        Mappings to merge.
    compat : function, optional
        Binary operator to determine if two values are compatible. By default,
        checks for equivalence.

    Returns
    -------
    intersection : dict
        Intersection of the contents.
    

## compat_dict_union {doc}
Return the union of two dictionaries as a new dictionary.

    An exception is raised if any keys are found in both dictionaries and the
    values are not compatible.

    Parameters
    ----------
    first_dict, second_dict : dict-like
        Mappings to merge.
    compat : function, optional
        Binary operator to determine if two values are compatible. By default,
        checks for equivalence.

    Returns
    -------
    union : dict
        union of the contents.
    

## Frozen {doc}
Wrapper around an object implementing the mapping interface to make it
    immutable. If you really want to modify the mapping, the mutable version is
    saved under the `mapping` attribute.
    

## HybridMappingProxy {doc}
Implements the Mapping interface. Uses the wrapped mapping for item lookup
    and a separate wrapped keys collection for iteration.

    Can be used to construct a mapping object from another dict-like object without
    eagerly accessing its items or when a mapping object is expected but only
    iteration over keys is actually used.

    Note: HybridMappingProxy does not validate consistency of the provided `keys`
    and `mapping`. It is the caller's responsibility to ensure that they are
    suitable for the task at hand.
    

## OrderedSet {doc}
A simple ordered set.

    The API matches the builtin set, but it preserves insertion order of elements, like
    a dict. Note that, unlike in an OrderedDict, equality tests are not order-sensitive.
    

## OrderedSet.__contains__ {lead}
Required methods for MutableSet

## OrderedSet.update {lead}
Additional methods

## NdimSizeLenMixin {doc}
Mixin class that extends a class that defines a ``shape`` property to
    one that also defines ``ndim``, ``size`` and ``__len__``.
    

## NdimSizeLenMixin.ndim {doc}

        Number of array dimensions.

        See Also
        --------
        numpy.ndarray.ndim
        

## NdimSizeLenMixin.size {doc}

        Number of elements in the array.

        Equal to ``np.prod(a.shape)``, i.e., the product of the array’s dimensions.

        See Also
        --------
        numpy.ndarray.size
        

## NDArrayMixin {doc}
Mixin class for making wrappers of N-dimensional arrays that conform to
    the ndarray interface required for the data argument to Variable objects.

    A subclass should set the `array` property and override one or more of
    `dtype`, `shape` and `__getitem__`.
    

## ReprObject {doc}
Object that prints as the given value, for use with sentinel values.

## close_on_error {doc}
Context manager to ensure that a file opened by xarray is closed if an
    exception is raised before the user sees the file object.
    

## is_remote_uri {doc}
Finds URLs of the form protocol:// or protocol::

    This also matches for http[s]://, which were the only remote URLs
    supported in <=v0.16.2.
    

## read_magic_number_from_file#if:isinstance(filename_or_obj, bytes) {lead}
check byte header to determine file type

## hashable {doc}
Determine whether `v` can be hashed.

## iterable {doc}
Determine whether `v` is iterable.

## iterable_of_hashable {doc}
Determine whether `v` is an Iterable of Hashables.

## decode_numpy_dict_values {doc}
Convert attribute values from numpy objects to native Python objects,
    for use in to_dict
    

## ensure_us_time_resolution {doc}
Convert val out of numpy time, for use in to_dict.
    Needed because of numpy bug GH#7619

## HiddenKeyDict {doc}
Acts like a normal dictionary, but hides certain keys.

## HiddenKeyDict.__init__ {lead}
``__init__`` method required to create instance from class.

## HiddenKeyDict.__setitem__ {lead}
The next five methods are requirements of the ABC.

## infix_dims {doc}

    Resolves a supplied list containing an ellipsis representing other items, to
    a generator with the 'realized' list of all items
    

## get_temp_dimname {doc}
Get an new dimension name based on new_dim, that is not used in dims.
    If the same name exists, we add an underscore(s) in the head.

    Example1:
        dims: ['a', 'b', 'c']
        new_dim: ['_rolling']
        -> ['_rolling']
    Example2:
        dims: ['a', 'b', 'c', '_rolling']
        new_dim: ['_rolling']
        -> ['__rolling']
    

## drop_dims_from_indexers {doc}
Depending on the setting of missing_dims, drop any dimensions from indexers that
    are not present in dims.

    Parameters
    ----------
    indexers : dict
    dims : sequence
    missing_dims : {"raise", "warn", "ignore"}
    

## drop_dims_from_indexers#if:missing_dims == "raise"/elif:missing_dims == "warn"/assign:indexers {lead}
don't modify input

## drop_missing_dims {doc}
Depending on the setting of missing_dims, drop any dimensions from supplied_dims that
    are not present in dims.

    Parameters
    ----------
    supplied_dims : dict
    dims : sequence
    missing_dims : {"raise", "warn", "ignore"}
    

## UncachedAccessor {doc}
Acts like a property, but on both classes and class instances

    This class is necessary because some tools (e.g. pydoc and sphinx)
    inspect classes for which property returns itself and not the
    accessor.
    

## Default {lead}
Singleton type, as per https://github.com/python/typing/pull/240

## contains_only_dask_or_numpy {doc}
Returns True if xarray object contains only numpy or dask arrays.

    Expects obj to be Dataset or DataArray

## module_available {doc}
Checks whether a module is installed without importing it.

    Use this for a lightweight check and lazy imports.

    Parameters
    ----------
    module : str
        Name of the module.

    Returns
    -------
    available : bool
        Whether the module is installed.
    

## find_stack_level {doc}
Find the first place in the stack that is not inside xarray.

    This is unless the code emanates from a test, in which case we would prefer
    to see the xarray source.

    This function is taken from pandas.

    Parameters
    ----------
    test_mode : bool
        Flag used for testing purposes to switch off the detection of test
        directories in the stack trace.

    Returns
    -------
    stacklevel : int
        First level in the stack that is not part of xarray.
    

## find_stack_level#assign:frame {lead}
https://stackoverflow.com/questions/17407119/python-inspect-stack-is-slow

## emit_user_level_warning {doc}
Emit a warning at the user level by inspecting the stack trace.
