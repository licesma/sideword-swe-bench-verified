---
style: numpy
---

## <module> {doc}

High-level table operations:

- join()
- setdiff()
- hstack()
- vstack()
- dstack()


## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## _get_list_of_tables {doc}

    Check that tables is a Table or sequence of Tables.  Returns the
    corresponding list of Tables.
    

## _get_list_of_tables#if:not isinstance(tables, Sequence) {lead}
Make sure we have a list of things

## _get_list_of_tables#if:len(tables) == 0 {lead}
Make sure there is something to stack

## _get_list_of_tables#for:ii, val in enumerate(tables) {lead}
Convert inputs (Table, Row, or anything column-like) to Tables.
Special case that Quantity converts to a QTable.

## _get_out_class {doc}

    From a list of input objects ``objs`` get merged output object class.

    This is just taken as the deepest subclass. This doesn't handle complicated
    inheritance schemes, but as a special case, classes which share ``info``
    are taken to be compatible.
    

## join_skycoord.join_func#assign:idxs1, idxs2, d2d, d3d {lead}
Call the appropriate SkyCoord method to find pairs within distance

## join_skycoord.join_func#assign:ids1 {lead~1}
Now convert that into unique identifiers for each near-pair. This is
taken to be transitive, so that if points 1 and 2 are "near" and points
1 and 3 are "near", then 1, 2, and 3 are all given the same identifier.
This identifier will then be used in the table join matching.

## join_skycoord.join_func#assign:ids1 {lead~2}
Identifiers for each column, initialized to all zero.

## join_skycoord.join_func#assign:id_ {lead}
Start the identifier count at 1

## join_skycoord.join_func#for:idx1, idx2 in zip(idxs1, idxs2)/if:ids1[idx1] > 0 {lead}
If this col1 point is previously identified then set corresponding
col2 point to same identifier.  Likewise for col2 and col1.

## join_skycoord.join_func#for:idx1, idx2 in zip(idxs1, idxs2)/if:ids1[idx1] > 0/else/assign:ids1[idx1] {lead}
Not yet seen so set identifier for col1 and col2

## join_skycoord.join_func#for:ids in (ids1, ids2) {lead}
Fill in unique identifiers for points with no near neighbor

## join_skycoord.join_func#return {lead}
End of enclosure join_func()

## join_distance.join_func#if:isinstance(distance, Quantity)/assign:col1 {lead}
Convert to np.array with common unit

## join_distance.join_func#if:isinstance(distance, Quantity)/else/assign:col1 {lead}
Convert to np.array to allow later in-place shape changing

## join_distance.join_func#if:col1.ndim == 1 {lead}
Ensure columns are pure np.array and are 2-D for use with KDTree

## join_distance.join_func#assign:kd1 {lead}
Cross-match col1 and col2 within dist using KDTree

## join_distance.join_func#assign:ids1 {lead~1}
Output of above is nears which is a list of lists, where the outer
list corresponds to each item in col1, and where the inner lists are
indexes into col2 of elements within the distance tolerance.  This
identifies col1 / col2 near pairs.

## join_distance.join_func#assign:ids1 {lead~2}
Now convert that into unique identifiers for each near-pair. This is
taken to be transitive, so that if points 1 and 2 are "near" and points
1 and 3 are "near", then 1, 2, and 3 are all given the same identifier.
This identifier will then be used in the table join matching.

## join_distance.join_func#assign:ids1 {lead~3}
Identifiers for each column, initialized to all zero.

## join_distance.join_func#assign:id_ {lead}
Start the identifier count at 1

## join_distance.join_func#for:idx1, idxs2 in enumerate(nears)/for:idx2 in idxs2/if:ids1[idx1] > 0 {lead}
If this col1 point is previously identified then set corresponding
col2 point to same identifier.  Likewise for col2 and col1.

## join_distance.join_func#for:idx1, idxs2 in enumerate(nears)/for:idx2 in idxs2/if:ids1[idx1] > 0/else/assign:ids1[idx1] {lead}
Not yet seen so set identifier for col1 and col2

## join_distance.join_func#for:ids in (ids1, ids2) {lead}
Fill in unique identifiers for points with no near neighbor

## join_distance.join_func#return {lead}
End of enclosure join_func()

## join {doc}

    Perform a join of the left table with the right table on specified keys.

    Parameters
    ----------
    left : `~astropy.table.Table`-like object
        Left side table in the join. If not a Table, will call ``Table(left)``
    right : `~astropy.table.Table`-like object
        Right side table in the join. If not a Table, will call ``Table(right)``
    keys : str or list of str
        Name(s) of column(s) used to match rows of left and right tables.
        Default is to use all columns which are common to both tables.
    join_type : str
        Join type ('inner' | 'outer' | 'left' | 'right' | 'cartesian'), default is 'inner'
    keys_left : str or list of str or list of column-like, optional
        Left column(s) used to match rows instead of ``keys`` arg. This can be
        be a single left table column name or list of column names, or a list of
        column-like values with the same lengths as the left table.
    keys_right : str or list of str or list of column-like, optional
        Same as ``keys_left``, but for the right side of the join.
    uniq_col_name : str or None
        String generate a unique output column name in case of a conflict.
        The default is '{col_name}_{table_name}'.
    table_names : list of str or None
        Two-element list of table names used when generating unique output
        column names.  The default is ['1', '2'].
    metadata_conflicts : str
        How to proceed with metadata conflicts. This should be one of:
            * ``'silent'``: silently pick the last conflicting meta-data value
            * ``'warn'``: pick the last conflicting meta-data value, but emit a warning (default)
            * ``'error'``: raise an exception.
    join_funcs : dict, None
        Dict of functions to use for matching the corresponding key column(s).
        See `~astropy.table.join_skycoord` for an example and details.

    Returns
    -------
    joined_table : `~astropy.table.Table` object
        New table containing the result of the join operation.
    

## join#if:not isinstance(left, Table) {lead}
Try converting inputs to Table as needed

## join#call:_merge_table_meta {lead}
Merge the column and table meta data. Table subclasses might override
these methods for custom merge behavior.

## setdiff#for:tbl, tbl_str in ((table1, 'table1'), (table2, 'table2')) {lead}
Check that all keys are in table1 and table2

## setdiff#assign:t1 {lead}
Make a light internal copy of both tables

## setdiff#assign:t1['__index1__']/arg:len(table1)/arg:table1 {trail}
Keep track of rows indices

## setdiff#assign:t2 {lead}
Make a light internal copy to avoid touching table2

## setdiff#assign:t2['__index2__'] {lead}
Dummy column to recover rows after join

## setdiff#assign:t2['__index2__']/arg:len(t2)/arg:t2 {trail}
dummy column

## setdiff#if:hasattr(t12['__index2__'], 'mask') {lead}
If t12 index2 is masked then that means some rows were in table1 but not table2.

## setdiff#if:hasattr(t12['__index2__'], 'mask')/assign:diff {lead}
Define bool mask of table1 rows not in table2

## setdiff#if:hasattr(t12['__index2__'], 'mask')/assign:idx {lead}
Get the row indices of table1 for those rows

## setdiff#if:hasattr(t12['__index2__'], 'mask')/assign:t12_diff {lead}
Select corresponding table1 rows straight from table1 to ensure
correct table and column types.

## dstack#if:len(tables) == 1/return {trail}
no point in stacking a single table

## dstack#for:name, col in out.columns.items()/assign:new_shape {lead}
Reshape to so each original column is now in a row.
If entries are not 0-dim then those additional shape dims
are just carried along.
[x x x y y y] => [[x x x],
                  [y y y]]

## dstack#for:name, col in out.columns.items()/assign:axes {lead}
Transpose the table and row axes to get to
[[x, y],
 [x, y]
 [x, y]]

## dstack#for:name, col in out.columns.items()/call:out.columns.__setitem__ {lead}
This temporarily makes `out` be corrupted (columns of different
length) but it all works out in the end.

## vstack#assign:tables/arg:tables {trail}
validates input

## vstack#if:len(tables) == 1/return {trail}
no point in stacking a single table

## vstack#call:_merge_table_meta {lead}
Merge table metadata

## hstack#assign:tables/arg:tables {trail}
validates input

## hstack#if:len(tables) == 1/return {trail}
no point in stacking a single table

## unique#for:key in keys[:] {lead}
Check for columns with masked values

## get_col_name_map {doc}

    Find the column names mapping when merging the list of tables
    ``arrays``.  It is assumed that col names in ``common_names`` are to be
    merged into a single column while the rest will be uniquely represented
    in the output.  The args ``uniq_col_name`` and ``table_names`` specify
    how to rename columns in case of conflicts.

    Returns a dict mapping each output column name to the input(s).  This takes the form
    {outname : (col_name_0, col_name_1, ...), ... }.  For key columns all of input names
    will be present, while for the other non-key columns the value will be (col_name_0,
    None, ..) or (None, col_name_1, ..) etc.
    

## get_col_name_map#for:idx, array in enumerate(arrays)/for:name in array.colnames/if:name in common_names/if:name not in col_name_list {lead}
If name is in the list of common_names then insert into
the column name list, but just once.

## get_col_name_map#for:idx, array in enumerate(arrays)/for:name in array.colnames/if:name in common_names/else/assign:others {lead}
If name is not one of the common column outputs, and it collides
with the names in one of the other arrays, then rename

## get_col_name_map#assign:col_name_count {lead}
Check for duplicate output column names

## get_col_name_map#assign:col_name_map~2 {lead}
Convert col_name_map to a regular dict with tuple (immutable) values

## get_descrs {doc}

    Find the dtypes descrs resulting from merging the list of arrays' dtypes,
    using the column name mapping ``col_name_map``.

    Return a list of descrs for the output.
    

## get_descrs#for:out_name, in_names in col_name_map.items()/assign:in_cols {lead}
List of input arrays that contribute to this output column

## get_descrs#for:out_name, in_names in col_name_map.items()/assign:names {lead}
List of names of the columns that contribute to this output column.

## get_descrs#for:out_name, in_names in col_name_map.items()/try {lead}
Output dtype is the superset of all dtypes in in_arrays

## get_descrs#for:out_name, in_names in col_name_map.items()/try/except:TableMergeError/raise:TableMergeError {lead}
Beautify the error message when we are trying to merge columns with incompatible
types by including the name of the columns that originated the error.

## get_descrs#for:out_name, in_names in col_name_map.items()/assign:uniq_shapes {lead}
Make sure all input shapes are the same

## common_dtype {doc}

    Use numpy to find the common dtype for a list of columns.

    Only allow columns within the following fundamental numpy data types:
    np.bool_, np.object_, np.number, np.character, np.void
    

## _get_join_sort_idxs#param:keys {post}
Go through each of the key columns in order and make columns for
a new structured array that represents the lexical ordering of those
key columns. This structured array is then argsort'ed. The trick here
is that some columns (e.g. Time) may need to be expanded into multiple
columns for ordering here.

## _get_join_sort_idxs#assign:ii {trail}
Index for uniquely naming the sort columns

## _get_join_sort_idxs#assign:sort_keys_dtypes {trail}
sortable_table dtypes as list of (name, dtype_str, shape) tuples

## _get_join_sort_idxs#assign:sort_keys {trail}
sortable_table (structured ndarray) column names

## _get_join_sort_idxs#assign:sort_left {trail}
sortable ndarrays from left table

## _get_join_sort_idxs#assign:sort_right {trail}
sortable ndarray from right table

## _get_join_sort_idxs#for:key in keys/assign:left_sort_cols {lead}
get_sortable_arrays() returns a list of ndarrays that can be lexically
sorted to represent the order of the column. In most cases this is just
a single element of the column itself.

## _get_join_sort_idxs#for:key in keys/if:len(left_sort_cols) != len(right_sort_cols)/raise:RuntimeError {lead}
Should never happen because cols are screened beforehand for compatibility

## _get_join_sort_idxs#for:key in keys/for:left_sort_col, right_sort_col in zip(left_sort_cols, right_sort_cols)/assign:shape {lead}
Check for consistency of shapes. Mismatch should never happen.

## _get_join_sort_idxs#for:key in keys/for:left_sort_col, right_sort_col in zip(left_sort_cols, right_sort_cols)/assign:dtype_str {lead}
Build up dtypes for the structured array that gets sorted.

## _get_join_sort_idxs#assign:len_left {lead}
Make the empty sortable table and fill it

## _get_join_sort_idxs#assign:idx_sort {lead}
Finally do the (lexical) argsort and make a new sorted version

## _get_join_sort_idxs#assign:diffs {lead}
Get indexes of unique elements (i.e. the group boundaries)

## _apply_join_funcs {doc}
Apply join_funcs
    

## _apply_join_funcs#assign:left {lead}
Make light copies of left and right, then add new index columns.

## _apply_join_funcs#for:key, join_func in join_funcs.items()/assign:id_key {lead}
Define a unique id_key name, and keep adding underscores until we have
a name not yet present.

## _apply_join_funcs#for:key, join_func in join_funcs.items()/call:left.add_column/arg:ids1 {trail}
[id_key] = ids1

## _apply_join_funcs#for:key, join_func in join_funcs.items()/call:right.add_column/arg:ids2 {trail}
[id_key] = ids2

## _join {doc}

    Perform a join of the left and right Tables on specified keys.

    Parameters
    ----------
    left : Table
        Left side table in the join
    right : Table
        Right side table in the join
    keys : str or list of str
        Name(s) of column(s) used to match rows of left and right tables.
        Default is to use all columns which are common to both tables.
    join_type : str
        Join type ('inner' | 'outer' | 'left' | 'right' | 'cartesian'), default is 'inner'
    uniq_col_name : str or None
        String generate a unique output column name in case of a conflict.
        The default is '{col_name}_{table_name}'.
    table_names : list of str or None
        Two-element list of table names used when generating unique output
        column names.  The default is ['1', '2'].
    col_name_map : empty dict or None
        If passed as a dict then it will be updated in-place with the
        mapping of output to input column names.
    metadata_conflicts : str
        How to proceed with metadata conflicts. This should be one of:
            * ``'silent'``: silently pick the last conflicting meta-data value
            * ``'warn'``: pick the last conflicting meta-data value, but emit a warning (default)
            * ``'error'``: raise an exception.
    join_funcs : dict, None
        Dict of functions to use for matching the corresponding key column(s).
        See `~astropy.table.join_skycoord` for an example and details.

    Returns
    -------
    joined_table : `~astropy.table.Table` object
        New table containing the result of the join operation.
    

## _join#assign:_col_name_map {lead}
Store user-provided col_name_map until the end

## _join#assign:cartesian_index_name {lead}
Special column name for cartesian join, should never collide with real column

## _join#if:join_type == 'cartesian'/assign:left {lead}
Make light copies of left and right, then add temporary index columns
with all the same value so later an outer join turns into a cartesian join.

## _join#if:keys_left is not None or keys_right is not None~1 {lead}
Handle the case of join key columns that are different between left and
right via keys_left/keys_right args. This is done by saving the original
input tables and making new left and right tables that contain only the
key cols but with common column names ['0', '1', etc]. This sets `keys` to
those fake key names in the left and right tables

## _join#if:keys is None/elif:isinstance(keys, str)/assign:keys {lead}
If we have a single key, put it in a tuple

## _join#for:arr, arr_label in ((left, 'Left'), (right, 'Right')) {lead}
Check the key columns

## _join#if:keys_left is not None or keys_right is not None~2 {lead}
Now that we have idxs and idx_sort, revert to the original table args to
carry on with making the output joined table. `keys` is set to to an empty
list so that all original left and right columns are included in the
output table.

## _join#assign:col_name_map {lead}
Joined array dtype as a list of descr (name, type_str, shape) tuples

## _join#assign:int_join_type {lead}
Main inner loop in Cython to compute the cartesian product
indices for the given join type

## _join#for:out_name, dtype, shape in out_descrs/if:left_name and right_name {trail}
this is a key which comes from left and right

## _join#for:out_name, dtype, shape in out_descrs/if:left_name and right_name/elif:left_name {trail}
out_name came from the left table

## _join#for:out_name, dtype, shape in out_descrs/assign:col {lead}
Select the correct elements from the original table

## _join#for:out_name, dtype, shape in out_descrs/if:masked and np.any(array_mask) {lead}
If the output column is masked then set the output column masking
accordingly.  Check for columns that don't support a mask attribute.

## _join#for:out_name, dtype, shape in out_descrs/if:masked and np.any(array_mask)/if:isinstance(col, Column) and not isinstance(col, MaskedColumn) {lead}
If col is a Column but not MaskedColumn then upgrade at this point
because masking is required.

## _join#for:out_name, dtype, shape in out_descrs/if:masked and np.any(array_mask)/assign:array_mask.shape {lead}
array_mask is 1-d corresponding to length of output column.  We need
make it have the correct shape for broadcasting, i.e. (length, 1, 1, ..).
Mixin columns might not have ndim attribute so use len(col.shape).

## _join#for:out_name, dtype, shape in out_descrs/if:masked and np.any(array_mask)/assign:array_mask {lead}
Now broadcast to the correct final shape

## _join#for:out_name, dtype, shape in out_descrs/if:masked and np.any(array_mask)/try/except:Exception {trail}
Not clear how different classes will fail here

## _join#for:out_name, dtype, shape in out_descrs/assign:out[out_name] {lead}
Set the output table column to the new joined column

## _join#if:isinstance(_col_name_map, Mapping) {lead}
If col_name_map supplied as a dict input, then update.

## _join_keys_left_right {doc}
Do processing to handle keys_left / keys_right args for join.

    This takes the keys_left/right inputs and turns them into a list of left/right
    columns corresponding to those inputs (which can be column names or column
    data values). It also generates the list of fake key column names (strings
    of "1", "2", etc.) that correspond to the input keys.
    

## _join_keys_left_right._keys_to_cols#if:isinstance(keys, str) {lead}
Process input `keys`, which is a str or list of str column names in
`table` or a list of column-like objects. The `label` is just for
error reporting.

## _join_keys_left_right#assign:keys {lead}
Make two new temp tables for the join with only the join columns and
key columns in common.

## _check_join_type {doc}
Check join_type arg in hstack and vstack.

    This specifically checks for the common mistake of call vstack(t1, t2)
    instead of vstack([t1, t2]). The subsequent check of
    ``join_type in ('inner', ..)`` does not raise in this case.
    

## _vstack {doc}

    Stack Tables vertically (by rows)

    A ``join_type`` of 'exact' (default) means that the arrays must all
    have exactly the same column names (though the order can vary).  If
    ``join_type`` is 'inner' then the intersection of common columns will
    be the output.  A value of 'outer' means the output will have the union of
    all columns, with array values being masked where no common values are
    available.

    Parameters
    ----------
    arrays : list of Tables
        Tables to stack by rows (vertically)
    join_type : str
        Join type ('inner' | 'exact' | 'outer'), default is 'outer'
    col_name_map : empty dict or None
        If passed as a dict then it will be updated in-place with the
        mapping of output to input column names.

    Returns
    -------
    stacked_table : `~astropy.table.Table` object
        New table containing the stacked data from the input tables.
    

## _vstack#assign:_col_name_map {lead}
Store user-provided col_name_map until the end

## _vstack#if:len(arrays) == 1 {lead}
Trivial case of one input array

## _vstack#assign:names {lead}
Start by assuming an outer match where all names go to output

## _vstack#if:join_type == 'exact' {lead}
If require_match is True then the output must have exactly the same
number of columns as each input array

## _vstack#if:join_type == 'inner' {lead}
For an inner join, keep only columns where all input arrays have that column

## _vstack#for:out_name, in_names in col_name_map.items()/assign:cols {lead}
List of input arrays that contribute to this output column

## _vstack#for:out_name, in_names in col_name_map.items()/try/except:metadata.MergeConflictError/raise:TableMergeError {lead}
Beautify the error message when we are trying to merge columns with incompatible
types by including the name of the columns that originated the error.

## _vstack#for:out_name, in_names in col_name_map.items()/for:name, array in zip(in_names, arrays)/if:name in array.colnames/else/if:isinstance(col, Column) and not isinstance(col, MaskedColumn) {lead}
If col is a Column but not MaskedColumn then upgrade at this point
because masking is required.

## _vstack#if:isinstance(_col_name_map, Mapping) {lead}
If col_name_map supplied as a dict input, then update.

## _hstack {doc}

    Stack tables horizontally (by columns)

    A ``join_type`` of 'exact' (default) means that the arrays must all
    have exactly the same number of rows.  If ``join_type`` is 'inner' then
    the intersection of rows will be the output.  A value of 'outer' means
    the output will have the union of all rows, with array values being
    masked where no common values are available.

    Parameters
    ----------
    arrays : List of tables
        Tables to stack by columns (horizontally)
    join_type : str
        Join type ('inner' | 'exact' | 'outer'), default is 'outer'
    uniq_col_name : str or None
        String generate a unique output column name in case of a conflict.
        The default is '{col_name}_{table_name}'.
    table_names : list of str or None
        Two-element list of table names used when generating unique output
        column names.  The default is ['1', '2', ..].

    Returns
    -------
    stacked_table : `~astropy.table.Table` object
        New table containing the stacked data from the input tables.
    

## _hstack#assign:_col_name_map {lead}
Store user-provided col_name_map until the end

## _hstack#if:len(arrays) == 1 {lead}
Trivial case of one input arrays

## _hstack#assign:arr_lens {lead}
If require_match is True then all input arrays must have the same length

## _hstack#if:join_type == 'inner' {lead}
For an inner join, keep only the common rows

## _hstack#assign:n_rows {lead}
If there are any output rows where one or more input arrays are missing
then the output must be masked.  If any input arrays are masked then
output is masked.

## _hstack#for:out_name, in_names in col_name_map.items()/for:name, array, arr_len in zip(in_names, arrays, arr_lens)/if:n_rows > arr_len/if:isinstance(col, Column) and not isinstance(col, MaskedColumn) {lead}
If col is a Column but not MaskedColumn then upgrade at this point
because masking is required.

## _hstack#if:isinstance(_col_name_map, Mapping) {lead}
If col_name_map supplied as a dict input, then update.
