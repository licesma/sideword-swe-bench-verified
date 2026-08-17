---
style: plain
---

## check_result_variables#assign:missing {lead}
check that coords and data variables are as expected

## dataarray_to_dataset#if:obj.name is None {lead}
only using _to_temp_dataset would break
func = lambda x: x.to_dataset()
since that relies on preserving name.

## make_meta {doc}
If obj is a DataArray or Dataset, return a new object of the same type and with
    the same variables and dtypes, but where all variables have size 0 and numpy
    backend.
    If obj is neither a DataArray nor Dataset, return it unaltered.
    

## infer_template {doc}
Infer return object by running the function on meta objects.

## make_dict {doc}
Map variable name to numpy(-like) data
    (Dataset.to_dict() is too complicated).
    

## map_blocks._wrapper {doc}

        Wrapper function that receives datasets in args; converts to dataarrays when necessary;
        passes these to the user function `func` and checks returned objects for expected shapes/sizes/etc.
        

## map_blocks._wrapper#assign:missing_dimensions {lead}
check all dims are present

## map_blocks._wrapper#for:name, index in result._indexes.items() {lead}
check that index lengths and values are as expected

## map_blocks._wrapper#call:check_result_variables {lead}
check that all expected variables were returned

## map_blocks#assign:xarray_indices, xarray_objs {lead}
there should be a better way to group this. partition?

## map_blocks#assign:aligned {lead}
all xarray objects must be aligned. This is consistent with apply_ufunc.

## map_blocks#assign:input_chunks {lead}
check that chunk sizes are compatible

## map_blocks#if:template is None/assign:template {lead}
infer template by providing zero-shaped arrays

## map_blocks#if:template is None/else/assign:indexes {lead}
template xarray object has been provided with proper sizes and chunk shapes

## map_blocks#assign:graph {lead}
We're building a new HighLevelGraph hlg. We'll have one new layer
for each variable in the dataset, which is the result of the
func applied to the values.

## map_blocks#assign:ichunk {lead}
map dims to list of chunk indexes

## map_blocks#assign:input_chunk_bounds {lead}
mapping from chunk index to slice bounds

## map_blocks.subset_dataset_to_block {doc}

        Creates a task that subsets an xarray dataset to a block determined by chunk_index.
        Block extents are determined by input_chunk_bounds.
        Also subtasks that subset the constituent variables of a dataset.
        

## map_blocks.subset_dataset_to_block#assign:data_vars {lead}
this will become [[name1, variable1],
                  [name2, variable2],
                  ...]
which is passed to dict and then to Dataset

## map_blocks.subset_dataset_to_block#for:name, variable in dataset.variables.items()/if:dask.is_dask_collection(variable.data) {lead}
make a task that creates tuple of (dims, chunk)

## map_blocks.subset_dataset_to_block#for:name, variable in dataset.variables.items()/if:dask.is_dask_collection(variable.data)/assign:chunk {lead}
recursively index into dask_keys nested list to get chunk

## map_blocks.subset_dataset_to_block#for:name, variable in dataset.variables.items()/if:dask.is_dask_collection(variable.data)/else/assign:subsetter {lead}
non-dask array possibly with dimensions chunked on other variables
index into variable appropriately

## map_blocks.subset_dataset_to_block#for:name, variable in dataset.variables.items()/if:name in dataset._coord_names {lead}
this task creates dict mapping variable name to above tuple

## map_blocks#for:chunk_tuple in itertools.product(*ichunk.values()) {lead}
iterate over all possible chunk combinations

## map_blocks#for:chunk_tuple in itertools.product(*ichunk.values())/assign:chunk_index {lead}
mapping from dimension name to chunk index

## map_blocks#for:chunk_tuple in itertools.product(*ichunk.values())/assign:expected {lead}
expected["shapes", "coords", "data_vars", "indexes"] are used to
raise nice error messages in _wrapper

## map_blocks#for:chunk_tuple in itertools.product(*ichunk.values())/assign:expected["shapes"] {lead}
input chunk 0 along a dimension maps to output chunk 0 along the same dimension
even if length of dimension is changed by the applied function

## map_blocks#for:chunk_tuple in itertools.product(*ichunk.values())/assign:var_key_map {lead}
mapping from variable name to dask graph key

## map_blocks#for:chunk_tuple in itertools.product(*ichunk.values())/for:name, variable in template.variables.items()/for:dim in variable.dims/if:dim in chunk_index/else/assign:key {lead}
unchunked dimensions in the input have one chunk in the result
output can have new dimensions with exactly one chunk

## map_blocks#for:chunk_tuple in itertools.product(*ichunk.values())/for:name, variable in template.variables.items()/assign:new_layers[gname_l][key] {lead}
We're adding multiple new layers to the graph:
The first new layer is the result of the computation on
the array.
Then we add one layer per variable, which extracts the
result for that variable, and depends on just the first new
layer.

## map_blocks#assign:hlg~2 {lead}
This adds in the getitems for each variable in the dataset.

## map_blocks#assign:result~1 {lead}
TODO: benbovy - flexible indexes: make it work with custom indexes
this will need to pass both indexes and coords to the Dataset constructor

## map_blocks#for:name, gname_l in var_key_map.items()/for:dim in dims/if:dim in output_chunks/elif:dim in template.dims/call:var_chunks.append {lead}
new unindexed dimension
