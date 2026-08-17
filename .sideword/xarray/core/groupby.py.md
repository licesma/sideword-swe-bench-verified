---
style: numpy
---

## unique_value_groups {doc}
Group an array by its unique values.

    Parameters
    ----------
    ar : array-like
        Input array. This will be flattened if it is not already 1-D.
    sort : bool, optional
        Whether or not to sort unique values.

    Returns
    -------
    values : np.ndarray
        Sorted, unique values as returned by `np.unique`.
    indices : list of lists of int
        Each element provides the integer indices in `ar` with values given by
        the corresponding value in `unique_values`.
    

## unique_value_groups#for:n, g in enumerate(inverse)/if:g >= 0/call:groups[g].append {lead}
pandas uses -1 to mark NaN, but doesn't include them in values

## _consolidate_slices {doc}
Consolidate adjacent slices in a list of slices.
    

## _inverse_permutation_indices {doc}
Like inverse_permutation, but also handles slices.

    Parameters
    ----------
    positions : list of ndarray or slice
        If slice objects, all are assumed to be slices.

    Returns
    -------
    np.ndarray of indices or None, if no permutation is necessary.
    

## _DummyGroup {doc}
Class for keeping track of grouped dimensions without coordinates.

    Should not be user visible.
    

## _ensure_1d#if:group.ndim != 1/assign:orig_dims {lead}
try to stack the dims of the group into a single dim

## _ensure_1d#if:group.ndim != 1/assign:inserted_dims {lead}
these dimensions get created by the stack operation

## _ensure_1d#if:group.ndim != 1/assign:group {lead}
the copy is necessary here, otherwise read only array raises error
in pandas: https://github.com/pydata/pandas/issues/12813

## _apply_loffset {doc}

    (copied from pandas)
    if loffset is set, offset the result index

    This is NOT an idempotent routine, it will be applied
    exactly once to the result.

    Parameters
    ----------
    result : Series or DataFrame
        the result of resample
    

## GroupBy {doc}
A object that implements the split-apply-combine pattern.

    Modeled after `pandas.GroupBy`. The `GroupBy` object can be iterated over
    (unique_value, grouped_array) pairs, but the main way to interact with a
    groupby object are with the `apply` or `reduce` methods. You can also
    directly call numpy methods like `mean` or `std`.

    You should create a GroupBy object by using the `DataArray.groupby` or
    `Dataset.groupby` methods.

    See Also
    --------
    Dataset.groupby
    DataArray.groupby
    

## GroupBy.__init__ {doc}
Create a GroupBy object

        Parameters
        ----------
        obj : Dataset or DataArray
            Object to group.
        group : DataArray
            Array with the group values.
        squeeze : bool, optional
            If "group" is a coordinate of object, `squeeze` controls whether
            the subarrays have a dimension of length 1 along that coordinate or
            if the dimension is squeezed out.
        grouper : pandas.Grouper, optional
            Used for grouping values along the `group` array.
        bins : array-like, optional
            If `bins` is specified, the groups will be discretized into the
            specified bins by `pandas.cut`.
        restore_coord_dims : bool, default: True
            If True, also restore the dimension order of multi-dimensional
            coordinates.
        cut_kwargs : dict, optional
            Extra keyword arguments to pass to `pandas.cut`

        

## GroupBy.__init__#if:not isinstance(group, (DataArray, IndexVariable))/if:group.name not in obj.coords and group.name in obj.dims/assign:group {lead}
DummyGroups should not appear on groupby results

## GroupBy.__init__#if:grouper is not None/if:not index.is_monotonic/raise:ValueError {lead}
TODO: sort instead of raising an error

## GroupBy.__init__#if:grouper is not None/elif:group.dims == (group.name,) and _unique_and_monotonic(group)/assign:group_indices {lead}
no need to factorize

## GroupBy.__init__#if:grouper is not None/elif:group.dims == (group.name,) and _unique_and_monotonic(group)/if:not squeeze/assign:group_indices {lead}
use slices to do views instead of fancy indexing
equivalent to: group_indices = group_indices.reshape(-1, 1)

## GroupBy.__init__#if:grouper is not None/else/if:group.isnull().any()/assign:obj {lead}
drop any NaN valued groups.
also drop obj values where group was NaN
Use where instead of reindex to account for duplicate coordinate labels.

## GroupBy.__init__#if:grouper is not None/else/assign:group_as_index {lead}
look through group to find the unique values

## GroupBy._obj {lead}
specification for the groupby operation

## GroupBy._groups {lead}
cached attributes

## GroupBy.groups#if:self._groups is None {lead}
provided to mimic pandas.groupby

## GroupBy._iter_grouped {doc}
Iterate over each element in this group

## GroupBy._maybe_restore_empty_groups {doc}
Our index contained empty groups (e.g., from a resampling). If we
        reduced on that dimension, we want to restore the full index.
        

## GroupBy._maybe_unstack {doc}
This gets called if we are applying on an array with a
        multidimensional group.

## GroupBy.fillna {doc}
Fill missing values in this object by group.

        This operation follows the normal broadcasting and alignment rules that
        xarray uses for binary arithmetic, except the result is aligned to this
        object (``join='left'``) instead of aligned to the intersection of
        index coordinates (``join='inner'``).

        Parameters
        ----------
        value
            Used to fill all matching missing values by group. Needs
            to be of a valid type for the wrapped object's fillna
            method.

        Returns
        -------
        same type as the grouped object

        See also
        --------
        Dataset.fillna
        DataArray.fillna
        

## GroupBy.where {doc}
Return elements from `self` or `other` depending on `cond`.

        Parameters
        ----------
        cond : DataArray or Dataset
            Locations at which to preserve this objects values. dtypes have to be `bool`
        other : scalar, DataArray or Dataset, optional
            Value to use for locations in this object where ``cond`` is False.
            By default, inserts missing values.

        Returns
        -------
        same type as the grouped object

        See also
        --------
        Dataset.where
        

## GroupBy._first_or_last#if:isinstance(self._group_indices[0], integer_types)/return {lead}
NB. this is currently only used for reductions along an existing
dimension

## GroupBy.first {doc}
Return the first element of each group along the group dimension
        

## GroupBy.last {doc}
Return the last element of each group along the group dimension
        

## GroupBy.assign_coords {doc}
Assign coordinates by group.

        See also
        --------
        Dataset.assign_coords
        Dataset.swap_dims
        

## DataArrayGroupBy {doc}
GroupBy object specialized to grouping DataArray objects
    

## DataArrayGroupBy._iter_grouped_shortcut {doc}
Fast version of `_iter_grouped` that yields Variables without
        metadata
        

## DataArrayGroupBy._concat_shortcut#assign:stacked {lead}
nb. don't worry too much about maintaining this method -- it does
speed things up, but it's not very interpretable and there are much
faster alternatives (e.g., doing the grouped aggregation in a
compiled language)

## DataArrayGroupBy._restore_dim_order.lookup_order#if:dimension in self._obj.dims/else/assign:axis {trail}
some arbitrarily high value

## DataArrayGroupBy.map {doc}
Apply a function to each array in the group and concatenate them
        together into a new array.

        `func` is called like `func(ar, *args, **kwargs)` for each array `ar`
        in this group.

        Apply uses heuristics (like `pandas.GroupBy.apply`) to figure out how
        to stack together the array. The rule is:

        1. If the dimension along which the group coordinate is defined is
           still in the first grouped array after applying `func`, then stack
           over this dimension.
        2. Otherwise, stack over the new dimension given by name of this
           grouping (the argument to the `groupby` function).

        Parameters
        ----------
        func : callable
            Callable to apply to each array.
        shortcut : bool, optional
            Whether or not to shortcut evaluation under the assumptions that:

            (1) The action of `func` does not depend on any of the array
                metadata (attributes or coordinates) but only on the data and
                dimensions.
            (2) The action of `func` creates arrays with homogeneous metadata,
                that is, with the same dimensions and attributes.

            If these conditions are satisfied `shortcut` provides significant
            speedup. This should be the case for many common groupby operations
            (e.g., applying numpy ufuncs).
        *args : tuple, optional
            Positional arguments passed to `func`.
        **kwargs
            Used to call `func(ar, **kwargs)` for each array `ar`.

        Returns
        -------
        applied : DataArray or DataArray
            The result of splitting, applying and combining this array.
        

## DataArrayGroupBy.apply {doc}

        Backward compatible implementation of ``map``

        See Also
        --------
        DataArrayGroupBy.map
        

## DataArrayGroupBy._combine {doc}
Recombine the applied objects like the original.

## DataArrayGroupBy._combine#if:isinstance(combined, type(self._obj))/assign:combined {lead}
only restore dimension order for arrays

## DataArrayGroupBy._combine#if:coord is not None and dim not in applied_example.dims {lead}
assign coord when the applied function does not return that coord

## DataArrayGroupBy.reduce {doc}
Reduce the items in this group by applying `func` along some
        dimension(s).

        Parameters
        ----------
        func : callable
            Function which can be called in the form
            `func(x, axis=axis, **kwargs)` to return the result of collapsing
            an np.ndarray over an integer valued axis.
        dim : ..., str or sequence of str, optional
            Dimension(s) over which to apply `func`.
        axis : int or sequence of int, optional
            Axis(es) over which to apply `func`. Only one of the 'dimension'
            and 'axis' arguments can be supplied. If neither are supplied, then
            `func` is calculated over all dimension for each group item.
        keep_attrs : bool, optional
            If True, the datasets's attributes (`attrs`) will be copied from
            the original object to the new one.  If False (default), the new
            object will be returned without attributes.
        **kwargs : dict
            Additional keyword arguments passed on to `func`.

        Returns
        -------
        reduced : Array
            Array with summarized data and the indicated dimension(s)
            removed.
        

## DatasetGroupBy.map {doc}
Apply a function to each Dataset in the group and concatenate them
        together into a new Dataset.

        `func` is called like `func(ds, *args, **kwargs)` for each dataset `ds`
        in this group.

        Apply uses heuristics (like `pandas.GroupBy.apply`) to figure out how
        to stack together the datasets. The rule is:

        1. If the dimension along which the group coordinate is defined is
           still in the first grouped item after applying `func`, then stack
           over this dimension.
        2. Otherwise, stack over the new dimension given by name of this
           grouping (the argument to the `groupby` function).

        Parameters
        ----------
        func : callable
            Callable to apply to each sub-dataset.
        args : tuple, optional
            Positional arguments to pass to `func`.
        **kwargs
            Used to call `func(ds, **kwargs)` for each sub-dataset `ar`.

        Returns
        -------
        applied : Dataset or DataArray
            The result of splitting, applying and combining this dataset.
        

## DatasetGroupBy.map#assign:applied {lead}
ignore shortcut if set (for now)

## DatasetGroupBy.apply {doc}

        Backward compatible implementation of ``map``

        See Also
        --------
        DatasetGroupBy.map
        

## DatasetGroupBy._combine {doc}
Recombine the applied objects like the original.

## DatasetGroupBy._combine#if:coord is not None and dim not in applied_example.dims {lead}
assign coord when the applied function does not return that coord

## DatasetGroupBy.reduce {doc}
Reduce the items in this group by applying `func` along some
        dimension(s).

        Parameters
        ----------
        func : callable
            Function which can be called in the form
            `func(x, axis=axis, **kwargs)` to return the result of collapsing
            an np.ndarray over an integer valued axis.
        dim : ..., str or sequence of str, optional
            Dimension(s) over which to apply `func`.
        axis : int or sequence of int, optional
            Axis(es) over which to apply `func`. Only one of the 'dimension'
            and 'axis' arguments can be supplied. If neither are supplied, then
            `func` is calculated over all dimension for each group item.
        keep_attrs : bool, optional
            If True, the datasets's attributes (`attrs`) will be copied from
            the original object to the new one.  If False (default), the new
            object will be returned without attributes.
        **kwargs : dict
            Additional keyword arguments passed on to `func`.

        Returns
        -------
        reduced : Array
            Array with summarized data and the indicated dimension(s)
            removed.
        

## DatasetGroupBy.assign {doc}
Assign data variables by group.

        See also
        --------
        Dataset.assign
        
