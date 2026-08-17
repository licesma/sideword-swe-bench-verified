---
style: plain
---

## <module> {doc}
String formatting routines for __repr__.


## pretty_print {doc}
Given an object `x`, call `str(x)` and format the returned string so
    that it is numchars long, padding with trailing spaces or truncating with
    ellipses as necessary
    

## first_n_items {doc}
Returns the first n_desired items of an array

## first_n_items#if:n_desired < 1 {lead}
Unfortunately, we can't just do array.flat[:n_desired] here because it
might not be a numpy.ndarray. Moreover, access to elements of the array
could be very expensive (e.g. if it's only available over DAP), so go out
of our way to get them in a single call to __getitem__ using only slices.

## first_n_items#if:array.size == 0/return {lead}
work around for https://github.com/numpy/numpy/issues/5195

## last_n_items {doc}
Returns the last n_desired items of an array

## last_n_items#if:(n_desired == 0) or (array.size == 0) {lead}
Unfortunately, we can't just do array.flat[-n_desired:] here because it
might not be a numpy.ndarray. Moreover, access to elements of the array
could be very expensive (e.g. if it's only available over DAP), so go out
of our way to get them in a single call to __getitem__ using only slices.

## last_item {doc}
Returns the last item of an array in a list or an empty list.

## last_item#if:array.size == 0/return {lead}
work around for https://github.com/numpy/numpy/issues/5195

## format_timestamp {doc}
Cast given object to a Timestamp and return a nicely formatted string

## format_timestamp#try~1 {lead}
Timestamp is only valid for 1678 to 2262

## format_timestamp#try~2/except:ValueError/return {lead}
catch NaT and others that don't split nicely

## format_timedelta {doc}
Cast given object to a Timestamp and return a nicely formatted string

## format_timedelta#try/except:ValueError/return {lead}
catch NaT and others that don't split nicely

## format_item {doc}
Returns a succinct summary of an object as a string

## format_items {doc}
Returns a succinct summaries of all items in a sequence as strings

## format_array_flat {doc}
Return a formatted string for as many items in the flattened version of
    array that will fit within max_width characters.
    

## format_array_flat#assign:max_possibly_relevant {lead}
every item will take up at least two characters, but we always want to
print at least first and last items

## format_array_flat#assign:relevant_items {lead}
interleave relevant front and back items:
    [a, b, c] and [y, z] -> [a, z, b, y, c]

## format_array_flat#assign:pprint_str {lead}
note that num_back is 0 <--> array.size is 0 or 1
                        <--> relevant_back_items is []

## format_array_flat#if:len(pprint_str) > max_width {lead}
As a final check, if it's still too long even with the limit in values,
replace the end with an ellipsis
NB: this will still returns a full 3-character ellipsis when max_width < 3

## inline_dask_repr {doc}
Similar to dask.array.DataArray.__repr__, but without
    redundant information that's already printed by the repr
    function of the xarray wrapper.
    

## inline_sparse_repr {doc}
Similar to sparse.COO.__repr__, but without the redundant shape/dtype.

## inline_variable_array_repr {doc}
Build a one-line summary of a variable's data.

## inline_variable_array_repr#if:var._in_memory/else/return {lead}
internal xarray array type

## summarize_variable {doc}
Summarize a variable in one line, e.g., for the Dataset.__repr__.

## summarize_attr {doc}
Summary for __repr__ - use ``X.attrs[key]`` for full value.

## summarize_attr#assign:k_str {lead}
Indent key and add ':', then right-pad if col_width is not None

## summarize_attr#assign:v_str {lead}
Replace tabs and newlines, so we print on one line in known width

## summarize_attr#return {lead}
Finally, truncate to the desired display width

## _get_col_items {doc}
Get all column items to format, including both keys of `mapping`
    and MultiIndex levels if any.
    

## limit_lines {doc}

    If the string is more lines than the limit,
    this returns the middle lines replaced by an ellipsis
    

## short_numpy_repr#assign:options {lead}
default to lower precision so a full (abbreviated) line can fit on
one line with the default display_width

## short_data_repr {doc}
Format "data" for DataArray and Variable.

## short_data_repr#if:isinstance(array, np.ndarray)/else/return {lead}
internal xarray array type

## array_repr#if:hasattr(arr, "name") and arr.name is not None {lead}
used for DataArray, Variable and IndexVariable

## _diff_mapping_repr#for:k in a_keys & b_keys/try/if:not callable(compat) {lead}
compare xarray variable

## _diff_mapping_repr#for:k in a_keys & b_keys/try/except:AttributeError/if:is_array_like(a_mapping[k]) or is_array_like(b_mapping[k]) {lead}
compare attribute value

## diff_array_repr#assign:summary {lead}
used for DataArray, Variable and IndexVariable
