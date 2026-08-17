---
style: plain
---

## reindex_variables {doc}
Conform a dictionary of variables onto a new set of variables reindexed
    with dimension positional indexers and possibly filled with missing values.

    Not public API.

    

## reindex_variables#for:dim, indxr in dim_pos_indexers.items()/if:(indxr < 0).any() {lead}
Negative values in dim_pos_indexers mean values missing in the new index
See ``Index.reindex_like``.

## reindex_variables#for:name, var in variables.items()/if:needs_masking/elif:all(is_full_slice(k) for k in indxr)/assign:new_var {lead}
no reindexing necessary
here we need to manually deal with copying data, since
we neither created a new ndarray nor used fancy indexing

## Aligner {doc}
Implements all the complex logic for the re-indexing and alignment of Xarray
    objects.

    For internal use only, not public API.
    Usage:

    aligner = Aligner(*objects, **kwargs)
    aligner.align()
    aligned_objects = aligner.results

    

## Aligner._normalize_indexes {doc}
Normalize the indexes/indexers used for re-indexing or alignment.

        Return dictionaries of xarray Index objects and coordinate variables
        such that we can group matching indexes based on the dictionary keys.

        

## Aligner.assert_no_index_conflict {doc}
Check for uniqueness of both coordinate and dimension names across all sets
        of matching indexes.

        We need to make sure that all indexes used for re-indexing or alignment
        are fully compatible and do not conflict each other.

        Note: perhaps we could choose less restrictive constraints and instead
        check for conflicts among the dimension (position) indexers returned by
        `Index.reindex_like()` for each matching pair of object index / aligned
        index?
        (ref: https://github.com/pydata/xarray/issues/1603#issuecomment-442965602)

        

## Aligner._need_reindex {doc}
Whether or not we need to reindex variables for a set of
        matching indexes.

        We don't reindex when all matching indexes are equal for two reasons:
        - It's faster for the usual case (already aligned objects).
        - It ensures it's possible to do operations that don't require alignment
          on indexes with duplicate values (which cannot be reindexed with
          pandas). This is useful, e.g., for overwriting such duplicate indexes.

        

## Aligner._get_index_joiner#if:self.join in ["outer", "inner"]/elif:self.join == "override"/return {lead}
We rewrite all indexes and then use join='left'

## Aligner._get_index_joiner#if:self.join in ["outer", "inner"]/else/return {lead}
join='exact' return dummy lambda (error is raised)

## Aligner.align_indexes {doc}
Compute all aligned indexes and their corresponding coordinate variables.

## Aligner.align_indexes#for:key, idx in self.indexes.items() {lead}
Explicitly provided indexes that are not found in objects to align
may relate to unindexed dimensions so we add them too

## Aligner._get_indexes_and_vars#for:key, aligned_idx in self.aligned_indexes.items()/if:obj_idx is None/assign:index_vars_dims {lead}
add the index if it relates to unindexed dimensions in obj

## Aligner.align#if:not self.indexes and len(self.objects) == 1/assign:(obj,) {lead}
fast path for the trivial case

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

## reindex {doc}
Re-index either a Dataset or a DataArray.

    Not public API.

    

## reindex#assign:aligner {lead}
TODO: (benbovy - explicit indexes): uncomment?
--> from reindex docstrings: "any mis-matched dimension is simply ignored"
bad_keys = [k for k in indexers if k not in obj._indexes and k not in obj.dims]
if bad_keys:
    raise ValueError(
        f"indexer keys {bad_keys} do not correspond to any indexed coordinate "
        "or unindexed dimension in the object to reindex"
    )

## reindex_like {doc}
Re-index either a Dataset or a DataArray like another Dataset/DataArray.

    Not public API.

    

## reindex_like#if:not other._indexes/for:dim in other.dims {lead}
This check is not performed in Aligner.

## _broadcast_helper._set_dims#assign:var_dims_map {lead}
Add excluded dims to a copy of dims_map

## _broadcast_helper._set_dims#for:dim in exclude/with:suppress(ValueError)/assign:var_dims_map[dim] {lead}
ignore dim not in var.dims

## _broadcast_helper#if:isinstance(arg, DataArray) {lead}
remove casts once https://github.com/python/mypy/issues/12800 is resolved

## broadcast {lead}
TODO: this typing is too restrictive since it cannot deal with mixed
DataArray and Dataset types...? Is this a problem?
