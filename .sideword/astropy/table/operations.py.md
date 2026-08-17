---
style: numpy
---

## <module> {doc}

High-level table operations:

- join()
- setdiff()
- hstack()
- vstack()


## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## _get_list_of_tables {doc}

    Check that tables is a Table or sequence of Tables.  Returns the
    corresponding list of Tables.
    

## _get_list_of_tables#if:not isinstance(tables, collections.Sequence) {lead}
Make sure we have a list of things

## _get_list_of_tables#if:any(not isinstance(x, (Table, Row)) for x in tables) or len(tables) == 0 {lead}
Make sure each thing is a Table or Row

## _get_list_of_tables#assign:tables {lead}
Convert any Rows to Tables

## _get_out_class {doc}

    From a list of input objects ``objs`` get merged output object class.

    This is just taken as the deepest subclass. This doesn't handle complicated
    inheritance schemes.
    

## join {doc}

    Perform a join of the left table with the right table on specified keys.

    Parameters
    ----------
    left : Table object or a value that will initialize a Table object
        Left side table in the join
    right : Table object or a value that will initialize a Table object
        Right side table in the join
    keys : str or list of str
        Name(s) of column(s) used to match rows of left and right tables.
        Default is to use all columns which are common to both tables.
    join_type : str
        Join type ('inner' | 'outer' | 'left' | 'right'), default is 'inner'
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

    Returns
    -------
    joined_table : `~astropy.table.Table` object
        New table containing the result of the join operation.
    

## join#if:not isinstance(left, Table) {lead}
Try converting inputs to Table as needed

## join#call:_merge_table_meta {lead}
Merge the column and table meta data. Table subclasses might override
these methods for custom merge behavior.

## setdiff#for:tbl, tbl_str in ((table1,'table1'), (table2,'table2')) {lead}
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

## setdiff#if:t12.masked {lead}
If t12 is masked then that means some rows were in table1 but not table2.

## setdiff#if:t12.masked/assign:diff {lead}
Define bool mask of table1 rows not in table2

## setdiff#if:t12.masked/assign:idx {lead}
Get the row indices of table1 for those rows

## setdiff#if:t12.masked/assign:t12_diff {lead}
Select corresponding table1 rows straight from table1 to ensure
correct table and column types.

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
        Join type ('inner' | 'outer' | 'left' | 'right'), default is 'inner'
    uniq_col_name : str or None
        String generate a unique output column name in case of a conflict.
        The default is '{col_name}_{table_name}'.
    table_names : list of str or None
        Two-element list of table names used when generating unique output
        column names.  The default is ['1', '2'].
    col_name_map : empty dict or None
        If passed as a dict then it will be updated in-place with the
        mapping of output to input column names.

    Returns
    -------
    joined_table : `~astropy.table.Table` object
        New table containing the result of the join operation.
    

## _join#assign:_col_name_map {lead}
Store user-provided col_name_map until the end

## _join#if:keys is None {lead}
If we have a single key, put it in a tuple

## _join#for:arr, arr_label in ((left, 'Left'), (right, 'Right')) {lead}
Check the key columns

## _join#assign:col_name_map {lead}
Joined array dtype as a list of descr (name, type_str, shape) tuples

## _join#assign:out_keys_dtype {lead}
Make an array with just the key columns.  This uses a temporary
structured array for efficiency.

## _join#assign:diffs {lead}
Get all keys

## _join#assign:int_join_type {lead}
Main inner loop in Cython to compute the cartesion product
indices for the given join type

## _join#if:left.masked or right.masked {lead}
If either of the inputs are masked then the output is masked

## _join#for:out_name, dtype, shape in out_descrs/if:left_name and right_name {trail}
this is a key which comes from left and right

## _join#for:out_name, dtype, shape in out_descrs/if:left_name and right_name/if:issubclass(col_cls, Column)/else/assign:left_mask {lead}
np.where does not work for mixin columns (e.g. Quantity) so
use a slower workaround.

## _join#for:out_name, dtype, shape in out_descrs/if:left_name and right_name/elif:left_name {trail}
out_name came from the left table

## _join#for:out_name, dtype, shape in out_descrs/assign:out[out_name] {lead}
Finally add the joined column to the output table.

## _join#for:out_name, dtype, shape in out_descrs/if:masked and np.any(array_mask) {lead}
If the output table is masked then set the output column masking
accordingly.  Check for columns that don't support a mask attribute.

## _join#for:out_name, dtype, shape in out_descrs/if:masked and np.any(array_mask)/assign:array_mask.shape {lead}
array_mask is 1-d corresponding to length of output column.  We need
make it have the correct shape for broadcasting, i.e. (length, 1, 1, ..).
Mixin columns might not have ndim attribute so use len(col.shape).

## _join#for:out_name, dtype, shape in out_descrs/if:masked and np.any(array_mask)/assign:array_mask {lead}
Now broadcast to the correct final shape

## _join#for:out_name, dtype, shape in out_descrs/if:masked and np.any(array_mask)/try/except:Exception {trail}
Not clear how different classes will fail here

## _join#if:isinstance(_col_name_map, collections.Mapping) {lead}
If col_name_map supplied as a dict input, then update.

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

## _vstack#if:join_type not in ('inner', 'exact', 'outer') {lead}
Input validation

## _vstack#if:len(arrays) == 1 {lead}
Trivial case of one input array

## _vstack#assign:names {lead}
Start by assuming an outer match where all names go to output

## _vstack#if:join_type == 'exact' {lead}
If require_match is True then the output must have exactly the same
number of columns as each input array

## _vstack#if:join_type == 'inner' {lead}
For an inner join, keep only columns where all input arrays have that column

## _vstack#assign:masked {lead}
If there are any output columns where one or more input arrays are missing
then the output must be masked.  If any input arrays are masked then
output is masked.

## _vstack#for:out_name, in_names in col_name_map.items()/assign:cols {lead}
List of input arrays that contribute to this output column

## _vstack#for:out_name, in_names in col_name_map.items()/try/except:metadata.MergeConflictError/raise:TableMergeError {lead}
Beautify the error message when we are trying to merge columns with incompatible
types by including the name of the columns that originated the error.

## _vstack#if:isinstance(_col_name_map, collections.Mapping) {lead}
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

## _hstack#if:join_type not in ('inner', 'exact', 'outer') {lead}
Input validation

## _hstack#if:len(arrays) == 1 {lead}
Trivial case of one input arrays

## _hstack#assign:arr_lens {lead}
If require_match is True then all input arrays must have the same length

## _hstack#if:join_type == 'inner' {lead}
For an inner join, keep only the common rows

## _hstack#assign:masked {lead}
If there are any output rows where one or more input arrays are missing
then the output must be masked.  If any input arrays are masked then
output is masked.

## _hstack#if:isinstance(_col_name_map, collections.Mapping) {lead}
If col_name_map supplied as a dict input, then update.
