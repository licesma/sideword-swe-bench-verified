---
style: numpy
---

## IndexSelResult {doc}
Index query results.

    Attributes
    ----------
    dim_indexers: dict
        A dictionary where keys are array dimensions and values are
        location-based indexers.
    indexes: dict, optional
        New indexes to replace in the resulting DataArray or Dataset.
    variables : dict, optional
        New variables to replace in the resulting DataArray or Dataset.
    drop_coords : list, optional
        Coordinate(s) to drop in the resulting DataArray or Dataset.
    drop_indexes : list, optional
        Index(es) to drop in the resulting DataArray or Dataset.
    rename_dims : dict, optional
        A dictionary in the form ``{old_dim: new_dim}`` for dimension(s) to
        rename in the resulting DataArray or Dataset.

    

## IndexSelResult.as_tuple {doc}
Unlike ``dataclasses.astuple``, return a shallow copy.

        See https://stackoverflow.com/a/51802661

        

## merge_sel_results#if:duplicate_dims/assign:fmt_dims {lead}
TODO: this message is not right when combining indexe(s) queries with
location-based indexing on a dimension with no dimension-coordinate (failback)

## group_indexers_by_index {doc}
Returns a list of unique indexes and their corresponding indexers.

## group_indexers_by_index#for:key, label in indexers.items()/if:index is not None/else/assign:unique_indexes[None] {lead}
key is a dimension without a "dimension-coordinate"
failback to location-based selection
TODO: depreciate this implicit behavior and suggest using isel instead?

## map_index_queries {doc}
Execute index queries from a DataArray / Dataset and label-based indexers
    and return the (merged) query results.

    

## map_index_queries#if:method is None and tolerance is None {lead}
TODO benbovy - flexible indexes: remove when custom index options are available

## map_index_queries#for:index, labels in grouped_indexers/if:index is None/call:results.append {lead}
forward dimension indexers with no index/coordinate

## map_index_queries#for:k, v in merged.dim_indexers.items() {lead}
drop dimension coordinates found in dimension indexers
(also drop multi-index if any)
(.sel() already ensures alignment)

## expanded_indexer {doc}
Given a key for indexing an ndarray, return an equivalent key which is a
    tuple with length equal to the number of dimensions.

    The expansion is done by replacing all `Ellipsis` items with the right
    number of full slices and then padding the key with full slices so that it
    reaches the appropriate dimensionality.
    

## expanded_indexer#if:not isinstance(key, tuple)/assign:key {lead}
numpy treats non-tuple keys equivalent to tuples of length 1

## expanded_indexer#assign:found_ellipsis {lead}
handling Ellipsis right is a little tricky, see:
https://numpy.org/doc/stable/reference/arrays.indexing.html#advanced-indexing

## _normalize_slice {doc}
Ensure that given slice only contains positive start and stop values
    (stop can be -1 for full-size slices with negative steps, e.g. [-10::-1])

## slice_slice {doc}
Given a slice and the size of the dimension to which it will be applied,
    index it with another slice to return a new slice equivalent to applying
    the slices sequentially
    

## slice_slice#if:size_after_old_slice == 0/return {lead}
nothing left after applying first slice

## slice_slice#if:start < 0/return {lead}
nothing left after applying second slice
(can only happen for old_slice.step < 0, e.g. [10::-1], [20:])

## _index_indexer_1d#if:isinstance(applied_indexer, slice) and applied_indexer == slice(None)/return {lead}
shortcut for the usual case

## ExplicitIndexer {doc}
Base class for explicit indexer objects.

    ExplicitIndexer objects wrap a tuple of values given by their ``tuple``
    property. These tuples should always have length equal to the number of
    dimensions on the indexed array.

    Do not instantiate BaseIndexer objects directly: instead, use one of the
    sub-classes BasicIndexer, OuterIndexer or VectorizedIndexer.
    

## BasicIndexer {doc}
Tuple for basic indexing.

    All elements should be int or slice objects. Indexing follows NumPy's
    rules for basic indexing: each axis is independently sliced and axes
    indexed with an integer are dropped from the result.
    

## OuterIndexer {doc}
Tuple for outer/orthogonal indexing.

    All elements should be int, slice or 1-dimensional np.ndarray objects with
    an integer dtype. Indexing is applied independently along each axis, and
    axes indexed with an integer are dropped from the result. This type of
    indexing works like MATLAB/Fortran.
    

## VectorizedIndexer {doc}
Tuple for vectorized indexing.

    All elements should be slice or N-dimensional np.ndarray objects with an
    integer dtype and the same number of dimensions. Indexing follows proposed
    rules for np.ndarray.vindex, which matches NumPy's advanced indexing rules
    (including broadcasting) except sliced axes are always moved to the end:
    https://github.com/numpy/numpy/pull/6256
    

## ExplicitlyIndexed {doc}
Mixin to mark support for Indexer subclasses in indexing.

## ImplicitToExplicitIndexingAdapter {doc}
Wrap an array, converting tuples into the indicated explicit indexer.

## ImplicitToExplicitIndexingAdapter.__getitem__#if:isinstance(result, ExplicitlyIndexed)/else/return {lead}
Sometimes explicitly indexed arrays return NumPy arrays or
scalars.

## LazilyIndexedArray {doc}
Wrap an array to make basic and outer indexing lazy.

## LazilyIndexedArray.__init__ {doc}

        Parameters
        ----------
        array : array_like
            Array like object to index.
        key : ExplicitIndexer, optional
            Array indexer. If provided, it is assumed to already be in
            canonical expanded form.
        

## LazilyIndexedArray.__init__#if:isinstance(array, type(self)) and key is None/assign:key {lead}
unwrap

## LazilyOuterIndexedArray {lead}
keep an alias to the old name for external backends pydata/xarray#5111

## LazilyVectorizedIndexedArray {doc}
Wrap an array to make vectorized indexing lazy.

## LazilyVectorizedIndexedArray.__init__ {doc}

        Parameters
        ----------
        array : array_like
            Array like object to index.
        key : VectorizedIndexer
        

## LazilyVectorizedIndexedArray.__getitem__#if:all(isinstance(ind, integer_types) for ind in indexer.tuple) {lead}
If the indexed array becomes a scalar, return LazilyIndexedArray

## _wrap_numpy_scalars {doc}
Wrap NumPy scalars in 0d arrays.

## CopyOnWriteArray.__deepcopy__#return {lead}
CopyOnWriteArray is used to wrap backend array objects, which might
point to files on disk, so we can't rely on the default deepcopy
implementation.

## as_indexable {doc}

    This function always returns a ExplicitlyIndexed subclass,
    so that the vectorized indexing is always possible with the returned
    object.
    

## _outer_to_vectorized_indexer {doc}
Convert an OuterIndexer into an vectorized indexer.

    Parameters
    ----------
    key : Outer/Basic Indexer
        An indexer to convert.
    shape : tuple
        Shape of the array subject to the indexing.

    Returns
    -------
    VectorizedIndexer
        Tuple suitable for use to index a NumPy array with vectorized indexing.
        Each element is an array: broadcasting them together gives the shape
        of the result.
    

## _outer_to_vectorized_indexer#for:k, size in zip(key, shape)/if:isinstance(k, integer_types)/else {trail}
np.ndarray or slice

## _outer_to_numpy_indexer {doc}
Convert an OuterIndexer into an indexer for NumPy.

    Parameters
    ----------
    key : Basic/OuterIndexer
        An indexer to convert.
    shape : tuple
        Shape of the array subject to the indexing.

    Returns
    -------
    tuple
        Tuple suitable for use to index a NumPy array.
    

## _outer_to_numpy_indexer#if:len([k for k in key.tuple if not isinstance(k, slice)]) <= 1/return {lead}
If there is only one vector and all others are slice,
it can be safely used in mixed basic/advanced indexing.
Boolean index should already be converted to integer array.

## _combine_indexers {doc}
Combine two indexers.

    Parameters
    ----------
    old_key : ExplicitIndexer
        The first indexer for the original array
    shape : tuple of ints
        Shape of the original array to be indexed by old_key
    new_key
        The second indexer for indexing original[old_key]
    

## IndexingSupport.BASIC {lead}
for backends that support only basic indexer

## IndexingSupport.OUTER {lead}
for backends that support basic / outer indexer

## IndexingSupport.OUTER_1VECTOR {lead}
for backends that support outer indexer including at most 1 vector.

## IndexingSupport.VECTORIZED {lead}
for backends that support full vectorized indexer.

## explicit_indexing_adapter {doc}
Support explicit indexing by delegating to a raw indexing method.

    Outer and/or vectorized indexers are supported by indexing a second time
    with a NumPy array.

    Parameters
    ----------
    key : ExplicitIndexer
        Explicit indexing object.
    shape : Tuple[int, ...]
        Shape of the indexed array.
    indexing_support : IndexingSupport enum
        Form of indexing supported by raw_indexing_method.
    raw_indexing_method : callable
        Function (like ndarray.__getitem__) that when called with indexing key
        in the form of a tuple returns an indexed array.

    Returns
    -------
    Indexing result, in the form of a duck numpy-array.
    

## explicit_indexing_adapter#if:numpy_indices.tuple/assign:result {lead}
index the loaded np.ndarray

## _decompose_slice {doc}
convert a slice to successive two slices. The first slice always has
    a positive step.
    

## _decompose_slice#if:step > 0/return {lead}
If key already has a positive step, use it as is in the backend

## _decompose_slice#if:step > 0/else/assign:stop {lead}
determine stop precisely for step > 1 case
e.g. [98:2:-2] -> [98:3:-2]

## _decompose_vectorized_indexer#assign:indexer_elems {lead}
convert negative indices

## _decompose_vectorized_indexer#for:k, s in zip(indexer_elems, shape)/if:isinstance(k, slice)/assign:bk_slice, np_slice {lead}
If it is a slice, then we will slice it as-is
(but make its step positive) in the backend,
and then use all of it (slice(None)) for the in-memory portion.

## _decompose_vectorized_indexer#for:k, s in zip(indexer_elems, shape)/if:isinstance(k, slice)/else/assign:oind, vind {lead}
If it is a (multidimensional) np.ndarray, just pickup the used
keys without duplication and store them as a 1d-np.ndarray.

## _decompose_vectorized_indexer#assign:backend_indexer1, np_indexer1 {lead}
If the backend does not support outer indexing,
backend_indexer (OuterIndexer) is also decomposed.

## _decompose_outer_indexer#assign:pos_indexer {lead}
make indexer positive

## _decompose_outer_indexer#if:indexing_support is IndexingSupport.OUTER_1VECTOR/assign:gains {lead}
some backends such as h5py supports only 1 vector in indexers
We choose the most efficient axis

## _decompose_outer_indexer#if:indexing_support is IndexingSupport.OUTER_1VECTOR/for:i, (k, s) in enumerate(zip(indexer_elems, shape))/if:isinstance(k, np.ndarray) and i != array_index/call:backend_indexer.append {lead}
np.ndarray key is converted to slice that covers the entire
entries of this key.

## _decompose_outer_indexer#if:indexing_support is IndexingSupport.OUTER_1VECTOR/for:i, (k, s) in enumerate(zip(indexer_elems, shape))/if:isinstance(k, np.ndarray) and i != array_index/elif:isinstance(k, np.ndarray)/assign:pkey, ekey {lead}
Remove duplicates and sort them in the increasing order

## _decompose_outer_indexer#if:indexing_support is IndexingSupport.OUTER_1VECTOR/for:i, (k, s) in enumerate(zip(indexer_elems, shape))/if:isinstance(k, np.ndarray) and i != array_index/else {trail}
slice:  convert positive step slice for backend

## _decompose_outer_indexer#if:indexing_support == IndexingSupport.OUTER/for:k, s in zip(indexer_elems, shape)/if:isinstance(k, slice)/assign:bk_slice, np_slice {lead}
slice:  convert positive step slice for backend

## _decompose_outer_indexer#if:indexing_support == IndexingSupport.OUTER/for:k, s in zip(indexer_elems, shape)/if:isinstance(k, slice)/else/assign:oind, vind {lead}
Remove duplicates and sort them in the increasing order

## _decompose_outer_indexer#assert:indexing_support == IndexingSupport.BASIC {lead}
basic indexer

## _decompose_outer_indexer#for:k, s in zip(indexer_elems, shape)/if:isinstance(k, np.ndarray)/call:backend_indexer.append {lead}
np.ndarray key is converted to slice that covers the entire
entries of this key.

## _decompose_outer_indexer#for:k, s in zip(indexer_elems, shape)/if:isinstance(k, np.ndarray)/else {trail}
slice:  convert positive step slice for backend

## _arrayize_vectorized_indexer {doc}
Return an identical vindex but slices are replaced by arrays

## _arrayize_vectorized_indexer#for:v, size in zip(indexer.tuple, shape)/if:isinstance(v, np.ndarray)/else {trail}
slice

## _dask_array_with_chunks_hint {doc}
Create a dask array using the chunks hint for dimensions of size > 1.

## create_mask {doc}
Create a mask for indexing with a fill-value.

    Parameters
    ----------
    indexer : ExplicitIndexer
        Indexer with -1 in integer or ndarray value to indicate locations in
        the result that should be masked.
    shape : tuple
        Shape of the array being indexed.
    data : optional
        Data for which mask is being created. If data is a dask arrays, its chunks
        are used as a hint for chunks on the resulting mask. If data is a sparse
        array, the returned mask is also a sparse array.

    Returns
    -------
    mask : bool, np.ndarray, SparseArray or dask.array.Array with dtype=bool
        Same type as data. Has the same shape as the indexing result.
    

## _posify_mask_subindexer {doc}
Convert masked indices in a flat array to the nearest unmasked index.

    Parameters
    ----------
    index : np.ndarray
        One dimensional ndarray with dtype=int.

    Returns
    -------
    np.ndarray
        One dimensional ndarray with all values equal to -1 replaced by an
        adjacent non-masked element.
    

## _posify_mask_subindexer#if:not unmasked_locs.size/return {lead}
indexing unmasked_locs is invalid

## posify_mask_indexer {doc}
Convert masked values (-1) in an indexer to nearest unmasked values.

    This routine is useful for dask, where it can be much faster to index
    adjacent points than arbitrary points from the end of an array.

    Parameters
    ----------
    indexer : ExplicitIndexer
        Input indexer.

    Returns
    -------
    ExplicitIndexer
        Same type of input, with all values in ndarray keys equal to -1
        replaced by an adjacent non-masked element.
    

## is_fancy_indexer {doc}
Return False if indexer is a int, slice, a 1-dimensional list, or a 0 or
    1-dimensional ndarray; in all other cases return True
    

## NumpyIndexingAdapter {doc}
Wrap a NumPy array to use explicit indexing.

## NumpyIndexingAdapter.__init__#if:not isinstance(array, np.ndarray) {lead}
In NumpyIndexingAdapter we only allow to store bare np.ndarray

## NumpyIndexingAdapter._indexing_array_and_key#if:isinstance(key, OuterIndexer)/elif:isinstance(key, BasicIndexer)/assign:key {lead}
We want 0d slices rather than scalars. This is achieved by
appending an ellipsis (see
https://numpy.org/doc/stable/reference/arrays.indexing.html#detailed-notes).

## NumpyIndexingAdapter.__setitem__#try/except:ValueError/if:not array.flags.writeable and not array.flags.owndata {lead}
More informative exception if read-only view

## ArrayApiIndexingAdapter {doc}
Wrap an array API array to use explicit indexing.

## ArrayApiIndexingAdapter.__getitem__#if:isinstance(key, BasicIndexer)/elif:isinstance(key, OuterIndexer)/assign:key {lead}
manual orthogonal indexing (implemented like DaskIndexingAdapter)

## DaskIndexingAdapter {doc}
Wrap a dask array to support explicit indexing.

## DaskIndexingAdapter.__init__ {doc}
This adapter is created in Variable.__getitem__ in
        Variable._broadcast_indexes.
        

## DaskIndexingAdapter.__getitem__#if:not isinstance(key, VectorizedIndexer)/assign:rewritten_indexer {lead}
if possible, short-circuit when keys are effectively slice(None)
This preserves dask name and passes lazy array equivalence checks
(see duck_array_ops.lazy_array_equiv)

## DaskIndexingAdapter.__getitem__#if:isinstance(key, BasicIndexer)/else/try/except:NotImplementedError/assign:value {lead}
manual orthogonal indexing.
TODO: port this upstream into dask in a saner way.

## PandasIndexingAdapter {doc}
Wrap a pandas.Index to preserve dtypes and handle explicit indexing.

## PandasIndexingAdapter.__array__#if:isinstance(array, pd.PeriodIndex)/with:suppress(AttributeError)/assign:array {lead}
this might not be public API

## PandasIndexingAdapter._convert_scalar#if:item is pd.NaT/assign:item {lead}
work around the impossibility of casting NaT with asarray
note: it probably would be better in general to return
pd.Timestamp rather np.than datetime64 but this is easier
(for now)

## PandasIndexingAdapter._convert_scalar#if:item is pd.NaT/elif:isinstance(item, pd.Timestamp)/assign:item {lead}
Work around for GH: pydata/xarray#1932 and numpy/numpy#10668
numpy fails to convert pd.Timestamp to np.datetime64[ns]

## PandasIndexingAdapter._convert_scalar#return {lead}
as for numpy.ndarray indexing, we always want the result to be
a NumPy array.

## PandasIndexingAdapter.__getitem__#if:isinstance(key, tuple) and len(key) == 1/assign:(key,) {lead}
unpack key so it can index a pandas.Index object (pandas.Index
objects don't like tuples)

## PandasIndexingAdapter.__getitem__#if:getattr(key, "ndim", 0) > 1 {trail}
Return np-array if multidimensional

## PandasIndexingAdapter.transpose#return {trail}
self.array should be always one-dimensional

## PandasIndexingAdapter.copy#assign:array {lead}
Not the same as just writing `self.array.copy(deep=deep)`, as
shallow copies of the underlying numpy.ndarrays become deep ones
upon pickling
>>> len(pickle.dumps((self.array, self.array)))
4000281
>>> len(pickle.dumps((self.array, self.array.copy(deep=False))))
8000341

## PandasMultiIndexingAdapter {doc}
Handles explicit indexing for a pandas.MultiIndex.

    This allows creating one instance for each multi-index level while
    preserving indexing efficiency (memoized + might reuse another instance with
    the same multi-index).

    

## PandasMultiIndexingAdapter._get_array_subset#assign:threshold {lead}
used to speed-up the repr for big multi-indexes

## PandasMultiIndexingAdapter.copy#assign:array {lead}
see PandasIndexingAdapter.copy
