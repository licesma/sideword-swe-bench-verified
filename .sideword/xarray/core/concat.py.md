---
style: numpy
---

## concat~3 {doc}
Concatenate xarray objects along a new or existing dimension.

    Parameters
    ----------
    objs : sequence of Dataset and DataArray
        xarray objects to concatenate together. Each object is expected to
        consist of variables and coordinates with matching shapes except for
        along the concatenated dimension.
    dim : str or DataArray or pandas.Index
        Name of the dimension to concatenate along. This can either be a new
        dimension name, in which case it is added along axis=0, or an existing
        dimension name, in which case the location of the dimension is
        unchanged. If dimension is provided as a DataArray or Index, its name
        is used as the dimension to concatenate along and the values are added
        as a coordinate.
    data_vars : {"minimal", "different", "all"} or list of str, optional
        These data variables will be concatenated together:
          * "minimal": Only data variables in which the dimension already
            appears are included.
          * "different": Data variables which are not equal (ignoring
            attributes) across all datasets are also concatenated (as well as
            all for which dimension already appears). Beware: this option may
            load the data payload of data variables into memory if they are not
            already loaded.
          * "all": All data variables will be concatenated.
          * list of str: The listed data variables will be concatenated, in
            addition to the "minimal" data variables.

        If objects are DataArrays, data_vars must be "all".
    coords : {"minimal", "different", "all"} or list of str, optional
        These coordinate variables will be concatenated together:
          * "minimal": Only coordinates in which the dimension already appears
            are included.
          * "different": Coordinates which are not equal (ignoring attributes)
            across all datasets are also concatenated (as well as all for which
            dimension already appears). Beware: this option may load the data
            payload of coordinate variables into memory if they are not already
            loaded.
          * "all": All coordinate variables will be concatenated, except
            those corresponding to other dimensions.
          * list of str: The listed coordinate variables will be concatenated,
            in addition to the "minimal" coordinates.
    compat : {"identical", "equals", "broadcast_equals", "no_conflicts", "override"}, optional
        String indicating how to compare non-concatenated variables of the same name for
        potential conflicts. This is passed down to merge.

        - "broadcast_equals": all values must be equal when variables are
          broadcast against each other to ensure common dimensions.
        - "equals": all values and dimensions must be the same.
        - "identical": all values, dimensions and attributes must be the
          same.
        - "no_conflicts": only values which are not null in both datasets
          must be equal. The returned dataset then contains the combination
          of all non-null values.
        - "override": skip comparing and pick variable from first dataset
    positions : None or list of integer arrays, optional
        List of integer arrays which specifies the integer positions to which
        to assign each dataset along the concatenated dimension. If not
        supplied, objects are concatenated in the provided order.
    fill_value : scalar, optional
        Value to use for newly missing values
    join : {"outer", "inner", "left", "right", "exact"}, optional
        String indicating how to combine differing indexes
        (excluding dim) in objects

        - "outer": use the union of object indexes
        - "inner": use the intersection of object indexes
        - "left": use indexes from the first object with each dimension
        - "right": use indexes from the last object with each dimension
        - "exact": instead of aligning, raise `ValueError` when indexes to be
          aligned are not equal
        - "override": if indexes are of same size, rewrite indexes to be
          those of the first object with that dimension. Indexes for the same
          dimension must have the same size in all objects.
    combine_attrs : {"drop", "identical", "no_conflicts", "override"}, \
                    default: "override"
        String indicating how to combine attrs of the objects being merged:

        - "drop": empty attrs on returned Dataset.
        - "identical": all attrs must be the same on every object.
        - "no_conflicts": attrs from all objects are combined, any that have
          the same name must also have the same value.
        - "override": skip comparing and copy attrs from the first dataset to
          the result.

    Returns
    -------
    concatenated : type of objs

    See also
    --------
    merge
    auto_combine
    

## concat~3#import:.dataarray {lead}
TODO: add ignore_index arguments copied from pandas.concat
TODO: support concatenating scalar coordinates even if the concatenated
dimension already exists

## _calc_concat_dim_coord {doc}

    Infer the dimension name and 1d coordinate variable (if appropriate)
    for concatenating along the new dimension.
    

## _calc_concat_over {doc}

    Determine which dataset variables need to be concatenated in the result,
    

## _calc_concat_over#assign:concat_over {lead}
Return values

## _calc_concat_over.process_subset_opt#if:isinstance(opt, str)/if:opt == "different"/for:k in getattr(datasets[0], subset) {lead}
all nonindexes that are not the same in each dataset

## _calc_concat_over.process_subset_opt#if:isinstance(opt, str)/if:opt == "different"/for:k in getattr(datasets[0], subset)/if:k not in concat_over/if:len(variables) == 1/break {lead}
coords="different" doesn't make sense when only one object
contains a particular variable.

## _calc_concat_over.process_subset_opt#if:isinstance(opt, str)/if:opt == "different"/for:k in getattr(datasets[0], subset)/if:k not in concat_over/for:var in variables[1:] {lead}
first check without comparing values i.e. no computes

## _calc_concat_over.process_subset_opt#if:isinstance(opt, str)/if:opt == "different"/for:k in getattr(datasets[0], subset)/if:k not in concat_over/for:var in variables[1:]/if:equals[k] is not True/break {lead}
exit early if we know these are not equal or that
equality cannot be determined i.e. one or all of
the variables wraps a numpy array

## _calc_concat_over.process_subset_opt#if:isinstance(opt, str)/if:opt == "different"/for:k in getattr(datasets[0], subset)/if:k not in concat_over/if:equals[k] is False/elif:equals[k] is None/assign:v_lhs {lead}
Compare the variable of all datasets vs. the one
of the first dataset. Perform the minimum amount of
loads in order to avoid multiple loads from disk
while keeping the RAM footprint low.

## _calc_concat_over.process_subset_opt#if:isinstance(opt, str)/if:opt == "different"/for:k in getattr(datasets[0], subset)/if:k not in concat_over/if:equals[k] is False/elif:equals[k] is None/assign:computed {lead}
We'll need to know later on if variables are equal.

## _calc_concat_over.process_subset_opt#if:isinstance(opt, str)/if:opt == "different"/for:k in getattr(datasets[0], subset)/if:k not in concat_over/if:equals[k] is False/elif:equals[k] is None/for:ds_rhs in datasets[1:]/if:not getattr(v_lhs, compat)(v_rhs)/for:ds, v in zip(datasets[1:], computed) {lead}
computed variables are not to be re-computed
again in the future

## _parse_datasets {lead}
determine dimensional coordinate names and a dict mapping name to DataArray

## _parse_datasets#assign:data_vars {trail}
list of data_vars

## _parse_datasets#assign:dim_coords {trail}
maps dim name to variable

## _parse_datasets#assign:dims_sizes {trail}
shared dimension sizes to expand variables

## _dataset_concat {doc}

    Concatenate a sequence of datasets along a new or existing dimension
    

## _dataset_concat#assign:datasets~1 {lead}
Make sure we're working on a copy (we'll be loading variables)

## _dataset_concat#call:dim_coords.pop {lead}
we don't want the concat dimension in the result dataset yet

## _dataset_concat#if:(dim in coord_names or dim in data_names) and dim not in dim_names {lead}
case where concat dimension is a coordinate or data_var but not a dimension

## _dataset_concat#assign:concat_over, equals, concat_dim_lengths {lead}
determine which variables to concatentate

## _dataset_concat#assign:variables_to_merge {lead}
determine which variables to merge, and then merge them according to compat

## _dataset_concat#assign:result_attrs {lead}
assign attrs and encoding from first dataset

## _dataset_concat#for:ds in datasets[1:] {lead}
check that global attributes are fixed across all datasets if necessary

## _dataset_concat.ensure_common_dims {lead}
we've already verified everything is consistent; now, calculate
shared dimension sizes so we can expand the necessary variables

## _dataset_concat.ensure_common_dims#assign:common_dims {lead}
ensure each variable with the given name shares the same
dimensions and the same shape for all of them except along the
concat dimension

## _dataset_concat#for:k in datasets[0].variables {lead}
stack up each variable to fill-out the dataset (in order)
n.b. this loop preserves variable order, needed for groupby.

## _dataset_concat#if:coord is not None/assign:result[coord.name] {lead}
add concat dimension last to ensure that its in the final Dataset
