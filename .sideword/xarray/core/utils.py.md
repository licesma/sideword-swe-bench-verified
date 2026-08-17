---
style: numpy
---

## <module> {doc}
Internal utilties; not for external use


## safe_cast_to_index {doc}
Given an array, safely cast it to a pandas.Index.

    If it is already a pandas.Index, return it unchanged.

    Unlike pandas.Index, if the array has dtype=object or dtype=timedelta64,
    this function will not attempt to do automatic type conversion but will
    always return an index with dtype=object.
    

## multiindex_from_product_levels {doc}
Creating a MultiIndex from a product without refactorizing levels.

    Keeping levels the same gives back the original labels when we unstack.

    Parameters
    ----------
    levels : sequence of pd.Index
        Values for each MultiIndex level.
    names : sequence of str, optional
        Names for each level.

    Returns
    -------
    pandas.MultiIndex
    

## maybe_wrap_array {doc}
Wrap a transformed array with __array_wrap__ is it can be done safely.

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
    

## either_dict_or_kwargs#if:pos_kwargs is not None/else/return {lead}
Need an explicit cast to appease mypy due to invariance; see
https://github.com/python/mypy/issues/6228

## is_scalar {doc}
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
    

## SortedKeysDict {doc}
An wrapper for dictionary-like objects that always iterates over its
    items in sorted order by key but is otherwise equivalent to the underlying
    mapping.
    

## OrderedSet {doc}
A simple ordered set.

    The API matches the builtin set, but it preserves insertion order of elements, like
    a dict. Note that, unlike in an OrderedDict, equality tests are not order-sensitive.
    

## OrderedSet.__init__#if:values is not None/assign:self {lead}
Disable type checking - both mypy and PyCharm believe that
we're altering the type of self in place (see signature of
MutableSet.__ior__)

## OrderedSet.__contains__ {lead}
Required methods for MutableSet

## OrderedSet.update {lead}
Additional methods

## OrderedSet.update#assign:self {lead}
See comment on __init__ re. type checking

## NdimSizeLenMixin {doc}
Mixin class that extends a class that defines a ``shape`` property to
    one that also defines ``ndim``, ``size`` and ``__len__``.
    

## NdimSizeLenMixin.size#return {lead}
cast to int so that shape = () gives size = 1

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
    

## hashable {doc}
Determine whether `v` can be hashed.
    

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

    Resolves a supplied list containing an ellispsis representing other items, to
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

## UncachedAccessor {doc}
 Acts like a property, but on both classes and class instances

    This class is necessary because some tools (e.g. pydoc and sphinx)
    inspect classes for which property returns itself and not the
    accessor.
    

## Default {lead}
Singleton type, as per https://github.com/python/typing/pull/240
