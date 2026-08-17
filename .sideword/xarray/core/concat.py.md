---
style: plain
---

## concat~3#import:.dataarray {lead}
TODO: add ignore_index arguments copied from pandas.concat
TODO: support concatenating scalar coordinates even if the concatenated
dimension already exists

## _calc_concat_dim_index {doc}
Infer the dimension name and 1d index / coordinate variable (if appropriate)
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

## _parse_datasets#for:ds in datasets/for:dim in ds.dims {lead}
preserves ordering of dimensions

## _dataset_concat {doc}

    Concatenate a sequence of datasets along a new or existing dimension
    

## _dataset_concat#assign:datasets~2 {lead}
Make sure we're working on a copy (we'll be loading variables)

## _dataset_concat#call:dim_coords.pop {lead}
we don't want the concat dimension in the result dataset yet

## _dataset_concat#if:(dim in coord_names or dim in data_names) and dim not in dim_names {lead}
case where concat dimension is a coordinate or data_var but not a dimension

## _dataset_concat#if:(dim in coord_names or dim in data_names) and dim not in dim_names/assign:datasets {lead}
TODO: Overriding type because .expand_dims has incorrect typing:

## _dataset_concat#assign:concat_over, equals, concat_dim_lengths {lead}
determine which variables to concatenate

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

## _dataset_concat.get_indexes {lead}
get the indexes to concatenate together, create a PandasIndex
for any scalar coordinate variable found with ``name`` matching ``dim``.
TODO: depreciate concat a mix of scalar and dimensional indexed coordinates?
TODO: (benbovy - explicit indexes): check index types and/or coordinates
of all datasets?

## _dataset_concat#for:name in datasets[0].variables {lead}
stack up each variable and/or index to fill-out the dataset (in order)
n.b. this loop preserves variable order, needed for groupby.

## _dataset_concat#for:name in datasets[0].variables/if:name in concat_over and name not in result_indexes/assign:indexes {lead}
Try concatenate the indexes, concatenate the variables when no index
is found on all datasets.

## _dataset_concat#for:name in datasets[0].variables/if:name in concat_over and name not in result_indexes/if:indexes/if:name in datasets[0]._indexes/else/assign:idx_vars {lead}
index created from a scalar coordinate

## _dataset_concat#for:name in datasets[0].variables/if:name in concat_over and name not in result_indexes/elif:name in result_vars/assign:result_vars[name] {lead}
preserves original variable order

## _dataset_concat#if:index is not None/if:dim_var is not None {lead}
add concat index / coordinate last to ensure that its in the final Dataset

## _dataset_concat#assign:result~4 {lead}
TODO: add indexes at Dataset creation (when it is supported)

## _dataarray_concat#for:n, arr in enumerate(arrays)/if:n == 0/elif:name != arr.name/if:compat == "identical"/else/assign:arr {lead}
TODO: Overriding type because .rename has incorrect typing:
