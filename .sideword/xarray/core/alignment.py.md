---
style: numpy
---

## _get_joiner#if:join == "outer"/elif:join == "exact"/return {lead}
We cannot return a function to "align" in this case, because it needs
access to the dimension name to give a good error message.

## _get_joiner#if:join == "outer"/elif:join == "override"/return {lead}
We rewrite all indexes and then use join='left'

## align#if:not indexes and len(objects) == 1/assign:(obj,) {lead}
fast path for the trivial case

## align#assign:joiner {lead}
We don't reindex over dimensions with all equal indexes for two reasons:
- It's faster for the usual case (already aligned objects).
- It ensures it's possible to do operations that don't require alignment
  on indexes with duplicate values (which cannot be reindexed with
  pandas). This is useful, e.g., for overwriting such duplicate indexes.

## align#for:obj in objects~2/if:not valid_indexers/assign:new_obj {lead}
fast path for no reindexing necessary

## deep_align {doc}
Align objects for merging, recursing into dictionary values.

    This function is not public API.
    

## deep_align#for:position, variables in enumerate(objects)/if:is_alignable(variables)/elif:is_dict_like(variables)/for:k, v in variables.items()/if:is_alignable(v) and k not in indexes/call:positions.append {lead}
Skip variables in indexes for alignment, because these
should to be overwritten instead:
https://github.com/pydata/xarray/issues/725
https://github.com/pydata/xarray/issues/3377
TODO(shoyer): doing this here feels super-hacky -- can we
move it explicitly into merge instead?

## deep_align#for:arg in out {lead}
something went wrong: we should have replaced all sentinel values

## reindex_like_indexers {doc}
Extract indexers to align target with other.

    Not public API.

    Parameters
    ----------
    target : Dataset or DataArray
        Object to be aligned.
    other : Dataset or DataArray
        Object to be aligned with.

    Returns
    -------
    Dict[Hashable, pandas.Index] providing indexes for reindex keyword
    arguments.

    Raises
    ------
    ValueError
        If any dimensions without labels have different sizes.
    

## reindex_variables {doc}
Conform a dictionary of aligned variables onto a new set of variables,
    filling in missing values with NaN.

    Not public API.

    Parameters
    ----------
    variables : dict-like
        Dictionary of xarray.Variable objects.
    sizes : dict-like
        Dictionary from dimension names to integer sizes.
    indexes : dict-like
        Dictionary of indexes associated with variables.
    indexers : dict
        Dictionary with keys given by dimension names and values given by
        arrays of coordinates tick labels. Any mis-matched coordinate values
        will be filled in with NaN, and any mis-matched dimension names will
        simply be ignored.
    method : {None, 'nearest', 'pad'/'ffill', 'backfill'/'bfill'}, optional
        Method to use for filling index values in ``indexers`` not found in
        this dataset:
          * None (default): don't fill gaps
          * pad / ffill: propagate last valid index value forward
          * backfill / bfill: propagate next valid index value backward
          * nearest: use nearest valid index value
    tolerance : optional
        Maximum distance between original and new labels for inexact matches.
        The values of the index at the matching locations must satisfy the
        equation ``abs(index[indexer] - target) <= tolerance``.
    copy : bool, optional
        If ``copy=True``, data in the return values is always copied. If
        ``copy=False`` and reindexing is unnecessary, or can be performed
        with only slice operations, then the output may share memory with
        the input. In either case, new xarray objects are always returned.
    fill_value : scalar, optional
        Value to use for newly missing values
    sparse: bool, optional
        Use an sparse-array

    Returns
    -------
    reindexed : dict
        Dict of reindexed variables.
    new_indexes : dict
        Dict of indexes associated with the reindexed variables.
    

## reindex_variables#assign:reindexed {lead}
create variables for the new dataset

## reindex_variables#assign:int_indexers {lead}
build up indexers for assignment along each dimension

## reindex_variables#for:dim, indexer in indexers.items()/if:dim in indexes/if:(int_indexer < 0).any() {lead}
We uses negative values from get_indexer_nd to signify
values that are missing in the index.

## reindex_variables#for:name, var in variables.items()/if:name not in indexers/if:needs_masking/elif:all(is_full_slice(k) for k in key)/assign:new_var {lead}
no reindexing necessary
here we need to manually deal with copying data, since
we neither created a new ndarray nor used fancy indexing

## _broadcast_helper._set_dims#assign:var_dims_map {lead}
Add excluded dims to a copy of dims_map

## _broadcast_helper._set_dims#for:dim in exclude/with:suppress(ValueError)/assign:var_dims_map[dim] {lead}
ignore dim not in var.dims
