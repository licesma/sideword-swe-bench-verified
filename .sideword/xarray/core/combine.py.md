---
style: numpy
---

## _infer_tile_ids_from_nested_list {doc}

    Given a list of lists (of lists...) of objects, returns a iterator
    which returns a tuple containing the index of each object in the nested
    list structure as the key, and the object. This can then be called by the
    dict constructor to create a dictionary of the objects organised by their
    position in the original nested list.

    Recursively traverses the given structure, while keeping track of the
    current position. Should work for any type of object which isn't a list.

    Parameters
    ----------
    entry : list[list[obj, obj, ...], ...]
        List of lists of arbitrary depth, containing objects in the order
        they are to be concatenated.

    Returns
    -------
    combined_tile_ids : dict[tuple(int, ...), obj]
    

## _infer_concat_order_from_coords#assign:ds0 {lead}
All datasets have same variables because they've been grouped as such

## _infer_concat_order_from_coords#for:dim in ds0.dims/if:dim in ds0 {lead}
Check if dim is a coordinate dimension

## _infer_concat_order_from_coords#for:dim in ds0.dims/if:dim in ds0/assign:indexes~1 {lead}
Need to read coordinate values to do ordering

## _infer_concat_order_from_coords#for:dim in ds0.dims/if:dim in ds0/assign:indexes~2 {lead}
TODO (benbovy, flexible indexes): support flexible indexes?

## _infer_concat_order_from_coords#for:dim in ds0.dims/if:dim in ds0/if:not all(index.equals(indexes[0]) for index in indexes[1:]) {lead}
If dimension coordinate values are same on every dataset then
should be leaving this dimension alone (it's just a "bystander")

## _infer_concat_order_from_coords#for:dim in ds0.dims/if:dim in ds0/if:not all(index.equals(indexes[0]) for index in indexes[1:])/call:concat_dims.append {lead}
Infer order datasets should be arranged in along this dim

## _infer_concat_order_from_coords#for:dim in ds0.dims/if:dim in ds0/if:not all(index.equals(indexes[0]) for index in indexes[1:])/if:any(index.size == 0 for index in indexes) {lead}
Assume that any two datasets whose coord along dim starts
with the same value have the same coord values throughout.

## _infer_concat_order_from_coords#for:dim in ds0.dims/if:dim in ds0/if:not all(index.equals(indexes[0]) for index in indexes[1:])/call:_ensure_same_types {lead}
ensure series does not contain mixed types, e.g. cftime calendars

## _infer_concat_order_from_coords#for:dim in ds0.dims/if:dim in ds0/if:not all(index.equals(indexes[0]) for index in indexes[1:])/assign:rank {lead}
Sort datasets along dim
We want rank but with identical elements given identical
position indices - they should be concatenated along another
dimension, not along this one

## _infer_concat_order_from_coords#for:dim in ds0.dims/if:dim in ds0/if:not all(index.equals(indexes[0]) for index in indexes[1:])/assign:tile_ids {lead}
Append positions along extra dimension to structure which
encodes the multi-dimensional concatenation order

## _check_dimension_depth_tile_ids {doc}

    Check all tuples are the same length, i.e. check that all lists are
    nested to the same depth.
    

## _check_dimension_depth_tile_ids#return {lead}
return these just to be reused in _check_shape_tile_ids

## _check_shape_tile_ids {doc}
Check all lists along one dimension are same length.

## _combine_nd {doc}

    Combines an N-dimensional structure of datasets into one by applying a
    series of either concat and merge operations along each dimension.

    No checks are performed on the consistency of the datasets, concat_dims or
    tile_IDs, because it is assumed that this has already been done.

    Parameters
    ----------
    combined_ids : Dict[Tuple[int, ...]], xarray.Dataset]
        Structure containing all datasets to be concatenated with "tile_IDs" as
        keys, which specify position within the desired final combined result.
    concat_dims : sequence of str
        The dimensions along which the datasets should be concatenated. Must be
        in order, and the length must match the length of the tuples used as
        keys in combined_ids. If the string is a dimension name then concat
        along that dimension, if it is None then merge.

    Returns
    -------
    combined_ds : xarray.Dataset
    

## _combine_nd#for:concat_dim in concat_dims {lead}
Each iteration of this loop reduces the length of the tile_ids tuples
by one. It always combines along the first dimension, removing the first
element of the tuple

## _combine_all_along_first_dim#assign:combined_ids {lead}
Group into lines of datasets which must be combined along dim
need to sort by _new_tile_id first for groupby to work
TODO: is the sorted need?

## _combine_all_along_first_dim#assign:new_combined_ids {lead}
Combine all of these datasets along dim

## _combine_1d {doc}

    Applies either concat or merge to 1D list of datasets depending on value
    of concat_dim
    

## _nested_combine#if:not ids {lead}
Arrange datasets for concatenation
Use information from the shape of the user input

## _nested_combine#if:not ids/assign:combined_ids {lead}
Determine tile_IDs by structure of input in N-D
(i.e. ordering in list-of-lists)

## _nested_combine#if:not ids/else/assign:combined_ids {lead}
Already sorted so just use the ids already passed

## _nested_combine#call:_check_shape_tile_ids {lead}
Check that the inferred shape is combinable

## _nested_combine#assign:combined {lead}
Apply series of concatenate or merge operations along each dimension

## DATASET_HYPERCUBE {lead}
Define type for arbitrarily-nested list of lists recursively
Currently mypy cannot handle this but other linters can (https://stackoverflow.com/a/53845083/3154101)

## combine_nested#return {lead}
The IDs argument tells _nested_combine that datasets aren't yet sorted

## _combine_single_variable_hypercube {doc}

    Attempt to combine a list of Datasets into a hypercube using their
    coordinates.

    All provided Datasets must belong to a single variable, ie. must be
    assigned the same variable name. This precondition is not checked by this
    function, so the caller is assumed to know what it's doing.

    This function is NOT part of the public API.
    

## _combine_single_variable_hypercube#if:fill_value is None/call:_check_shape_tile_ids {lead}
check that datasets form complete hypercube

## _combine_single_variable_hypercube#if:fill_value is None/else/call:_check_dimension_depth_tile_ids {lead}
check only that all datasets have same dimension depth for these
vars

## _combine_single_variable_hypercube#assign:concatenated {lead}
Concatenate along all of concat_dims one by one to create single ds

## _combine_single_variable_hypercube#for:dim in concat_dims {lead}
Check the overall coordinates are monotonically increasing

## combine_by_coords {lead}
TODO remove empty list default param after version 0.21, see PR4696

## combine_by_coords#if:datasets is not None {lead}
TODO remove after version 0.21, see PR4696

## combine_by_coords#if:any(objs_are_unnamed_dataarrays)/if:all(objs_are_unnamed_dataarrays)/assign:temp_datasets {lead}
Combine into a single larger DataArray

## combine_by_coords#if:any(objs_are_unnamed_dataarrays)/if:all(objs_are_unnamed_dataarrays)/else/raise:ValueError {lead}
Must be a mix of unnamed dataarrays with either named dataarrays or with datasets
Can't combine these as we wouldn't know whether to merge or concatenate the arrays

## combine_by_coords#if:any(objs_are_unnamed_dataarrays)/else/assign:data_objects {lead}
Promote any named DataArrays to single-variable Datasets to simplify combining

## combine_by_coords#if:any(objs_are_unnamed_dataarrays)/else/assign:sorted_datasets {lead}
Group by data vars

## combine_by_coords#if:any(objs_are_unnamed_dataarrays)/else/assign:concatenated_grouped_by_data_vars {lead}
Perform the multidimensional combine on each group of data variables
before merging back together
