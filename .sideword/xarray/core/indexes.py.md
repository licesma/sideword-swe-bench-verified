---
style: numpy
---

## Index {doc}
Base class inherited by all xarray-compatible indexes.

    Do not use this class directly for creating index objects.

    

## Index.create_variables#if:variables is not None/return {lead}
pass through

## Index.to_pandas_index {doc}
Cast this xarray index to a pandas.Index object or raise a TypeError
        if this is not supported.

        This method is used by all xarray operations that expect/require a
        pandas.Index object.

        

## safe_cast_to_index {doc}
Given an array, safely cast it to a pandas.Index.

    If it is already a pandas.Index, return it unchanged.

    Unlike pandas.Index, if the array has dtype=object or dtype=timedelta64,
    this function will not attempt to do automatic type conversion but will
    always return an index with dtype=object.
    

## safe_cast_to_index#if:isinstance(array, pd.Index)/elif:isinstance(array, (DataArray, Variable))/assign:index {lead}
returns the original multi-index for pandas.MultiIndex level coordinates

## _query_slice#if:not isinstance(indexer, slice)/raise:KeyError {lead}
unlike pandas, in xarray we never want to silently convert a
slice indexer into an array indexer

## _asarray_tuplesafe {doc}

    Convert values into a numpy array of at most 1-dimension, while preserving
    tuples.

    Adapted from pandas.core.common._asarray_tuplesafe
    

## normalize_label#if:dtype is not None and dtype.kind == "f" and value.dtype.kind != "b"/assign:value {lead}
pd.Index built from coordinate with float precision != 64
see https://github.com/pydata/xarray/pull/3153 for details
bypass coercing dtype for boolean indexers (ignore index)
see https://github.com/pydata/xarray/issues/5727

## as_scalar#return {lead}
see https://github.com/pydata/xarray/pull/4292 for details

## get_indexer_nd {doc}
Wrapper around :meth:`pandas.Index.get_indexer` supporting n-dimensional
    labels
    

## PandasIndex {doc}
Wrap a pandas.Index as an xarray compatible index.

## PandasIndex.__init__#assign:index {lead}
make a shallow copy: cheap and because the index name may be updated
here or in other constructors (cannot use pd.Index.rename as this
constructor is also called from PandasMultiIndex)

## PandasIndex.from_variables#assign:data {lead~1}
TODO: (benbovy - explicit indexes): add __index__ to ExplicitlyIndexesNDArrayMixin?
this could be eventually used by Variable.to_index() and would remove the need to perform
the checks below.

## PandasIndex.from_variables#assign:data {lead~2}
preserve wrapped pd.Index (if any)

## PandasIndex.from_variables#if:isinstance(var._data, PandasMultiIndexingAdapter) {lead}
multi-index level variable: get level index

## PandasIndex.isel#if:isinstance(indxr, Variable)/if:indxr.dims != (self.dim,)/return {lead}
can't preserve a index if result has new dimensions

## PandasIndex.isel#if:not isinstance(indxr, slice) and is_scalar(indxr)/return {lead}
scalar indexer: drop index

## PandasIndex.sel#if:isinstance(label, slice)/else/if:isinstance(label, Variable) {lead}
attach dimension names and/or coordinates to positional indexer

## PandasIndex.join#if:how == "outer"/else/assign:index {lead}
how = "inner"

## PandasIndex.copy#if:deep/else/assign:index {lead}
index will be copied in constructor

## _check_dim_compat {doc}
Check that all multi-index variable candidates are 1-dimensional and
    either share the same (single) dimension or each have a different dimension.

    

## remove_unused_levels_categories {doc}

    Remove unused levels from MultiIndex and unused categories from CategoricalIndex
    

## remove_unused_levels_categories#if:isinstance(index, pd.MultiIndex)/if:any(isinstance(lev, pd.CategoricalIndex) for lev in index.levels) {lead}
if it contains CategoricalIndex, we need to remove unused categories
manually. See https://github.com/pandas-dev/pandas/issues/30846

## remove_unused_levels_categories#if:isinstance(index, pd.MultiIndex)/if:any(isinstance(lev, pd.CategoricalIndex) for lev in index.levels)/assign:index {lead}
TODO: calling from_array() reorders MultiIndex levels. It would
be best to avoid this, if possible, e.g., by using
MultiIndex.remove_unused_levels() (which does not reorder) on the
part of the MultiIndex that is not categorical, or by fixing this
upstream in pandas.

## PandasMultiIndex {doc}
Wrap a pandas.MultiIndex as an xarray compatible index.

## PandasMultiIndex.__init__#assign:names {lead}
default index level names

## PandasMultiIndex.stack {doc}
Create a new Pandas MultiIndex from the product of 1-d variables (levels) along a
        new dimension.

        Level variables must have a dimension distinct from each other.

        Keeps levels the same (doesn't refactorize them) so that it gives back the original
        labels after a stack/unstack roundtrip.

        

## PandasMultiIndex.from_variables_maybe_expand {doc}
Create a new multi-index maybe by expanding an existing one with
        new variables as index levels.

        The index and its corresponding coordinates may be created along a new dimension.
        

## PandasMultiIndex.from_variables_maybe_expand#if:len(current_variables) > 1/assign:data {lead}
expand from an existing multi-index

## PandasMultiIndex.from_variables_maybe_expand#if:len(current_variables) > 1/elif:len(current_variables) == 1/assign:var {lead}
expand from one 1D variable (no multi-index): convert it to an index level

## PandasMultiIndex.keep_levels {doc}
Keep only the provided levels and return a new multi-index with its
        corresponding coordinates.

        

## PandasMultiIndex.keep_levels#if:isinstance(index, pd.MultiIndex)/else/return {lead}
backward compatibility: rename the level coordinate to the dimension name

## PandasMultiIndex.reorder_levels {doc}
Re-arrange index levels using input order and return a new multi-index with
        its corresponding coordinates.

        

## PandasMultiIndex.sel#if:all([lbl in self.index.names for lbl in labels]) {lead}
label(s) given for multi-index level(s)

## PandasMultiIndex.sel#if:all([lbl in self.index.names for lbl in labels])/for:k, v in labels.items()/try/except:ValueError/raise:ValueError {lead}
label should be an item not an array-like

## PandasMultiIndex.sel#if:all([lbl in self.index.names for lbl in labels])/if:len(label_values) == self.index.nlevels and not has_slice/else/if:indexer.dtype.kind == "b" and indexer.sum() == 0 {lead}
GH2619. Raise a KeyError if nothing is chosen

## PandasMultiIndex.sel#if:all([lbl in self.index.names for lbl in labels])/else {lead}
assume one label value given for the multi-index "array" (dimension)

## PandasMultiIndex.sel#if:all([lbl in self.index.names for lbl in labels])/else/if:is_dict_like(label)/else/if:isinstance(label, Variable) {lead}
attach dimension names and/or coordinates to positional indexer

## PandasMultiIndex.sel#if:all([lbl in self.index.names for lbl in labels])/else/if:is_dict_like(label)/else/if:isinstance(label, Variable)/elif:isinstance(label, DataArray)/assign:coords {lead}
do not include label-indexer DataArray coordinates that conflict
with the level names of this index

## PandasMultiIndex.sel#if:new_index is not None/assign:new_vars {lead}
variable(s) attrs and encoding metadata are propagated
when replacing the indexes in the resulting xarray object

## PandasMultiIndex.sel#if:new_index is not None/assign:variables {lead}
add scalar variable for each dropped level

## PandasMultiIndex.join#if:how == "outer"/assign:other_index {lead}
bug in pandas? need to reset index.name

## PandasMultiIndex.join#if:how == "outer"/else/assign:index {lead}
how = "inner"

## PandasMultiIndex.rename#assign:new_names {lead}
pandas 1.3.0: could simply do `self.index.rename(names_dict)`

## create_default_index_implicit {doc}
Create a default index from a dimension variable.

    Create a PandasMultiIndex if the given variable wraps a pandas.MultiIndex,
    otherwise create a PandasIndex (note that this will become obsolete once we
    depreciate implicitly passing a pandas.MultiIndex as a coordinate).

    

## create_default_index_implicit#if:isinstance(array, pd.MultiIndex)/assign:duplicate_names {lead}
check for conflict between level names and variable names

## create_default_index_implicit#if:isinstance(array, pd.MultiIndex)/if:duplicate_names/if:len(duplicate_names) < len(index.index.names) {lead}
dirty workaround for an edge case where both the dimension
coordinate and the level coordinates are given for the same
multi-index object => do not raise an error
TODO: remove this check when removing the multi-index dimension coordinate

## T_PandasOrXarrayIndex {lead}
generic type that represents either a pandas or an xarray index

## Indexes {doc}
Immutable proxy for Dataset or DataArrary indexes.

    Keys are coordinate names and values may correspond to either pandas or
    xarray indexes.

    Also provides some utility methods.

    

## Indexes.__init__ {doc}
Constructor not for public consumption.

        Parameters
        ----------
        indexes : dict
            Indexes held by this object.
        variables : dict
            Indexed coordinate variables in this object.

        

## Indexes.get_unique {doc}
Return a list of unique indexes, preserving order.

## Indexes.is_multi {doc}
Return True if ``key`` maps to a multi-coordinate index,
        False otherwise.
        

## Indexes.get_all_coords {doc}
Return all coordinates having the same index.

        Parameters
        ----------
        key : hashable
            Index key.
        errors : {"raise", "ignore"}, default: "raise"
            If "raise", raises a ValueError if `key` is not in indexes.
            If "ignore", an empty tuple is returned instead.

        Returns
        -------
        coords : dict
            A dictionary of all coordinate variables having the same index.

        

## Indexes.get_all_dims {doc}
Return all dimensions shared by an index.

        Parameters
        ----------
        key : hashable
            Index key.
        errors : {"raise", "ignore"}, default: "raise"
            If "raise", raises a ValueError if `key` is not in indexes.
            If "ignore", an empty tuple is returned instead.

        Returns
        -------
        dims : dict
            A dictionary of all dimensions shared by an index.

        

## Indexes.group_by_index {doc}
Returns a list of unique indexes and their corresponding coordinates.

## Indexes.to_pandas_indexes {doc}
Returns an immutable proxy for Dataset or DataArrary pandas indexes.

        Raises an error if this proxy contains indexes that cannot be coerced to
        pandas.Index objects.

        

## Indexes.copy_indexes {doc}
Return a new dictionary with copies of indexes, preserving
        unique indexes.

        

## default_indexes {doc}
Default indexes for a Dataset/DataArray.

    Parameters
    ----------
    coords : Mapping[Any, xarray.Variable]
        Coordinate variables from which to draw default indexes.
    dims : iterable
        Iterable of dimension names.

    Returns
    -------
    Mapping from indexing keys (levels/dimension names) to indexes used for
    indexing along that dimension.
    

## indexes_equal {doc}
Check if two indexes are equal, possibly with cached results.

    If the two indexes are not of the same type or they do not implement
    equality, fallback to coordinate labels equality check.

    

## indexes_equal#if:cache is None/assign:cache {lead}
dummy cache

## indexes_all_equal {doc}
Check if indexes are all equal.

    If they are not of the same type or they do not implement this check, check
    if their coordinate variables are all equal instead.

    

## filter_indexes_from_coords {doc}
Filter index items given a (sub)set of coordinate names.

    Drop all multi-coordinate related index items for any key missing in the set
    of coordinate names.

    

## assert_no_index_corrupted {doc}
Assert removing coordinates or indexes will not corrupt indexes.

## assert_no_index_corrupted#for:index, index_coords in indexes.group_by_index() {lead}
An index may be corrupted when the set of its corresponding coordinate name(s)
partially overlaps the set of coordinate names to remove
