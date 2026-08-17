---
style: plain
---

## <module> {doc}

High-level operations for numpy structured arrays.

Some code and inspiration taken from numpy.lib.recfunctions.join_by().
Redistribution license restrictions apply.


## get_col_name_map {doc}

    Find the column names mapping when merging the list of structured ndarrays
    ``arrays``.  It is assumed that col names in ``common_names`` are to be
    merged into a single column while the rest will be uniquely represented
    in the output.  The args ``uniq_col_name`` and ``table_names`` specify
    how to rename columns in case of conflicts.

    Returns a dict mapping each output column name to the input(s).  This takes the form
    {outname : (col_name_0, col_name_1, ...), ... }.  For key columns all of input names
    will be present, while for the other non-key columns the value will be (col_name_0,
    None, ..) or (None, col_name_1, ..) etc.
    

## get_col_name_map#for:idx, array in enumerate(arrays)/for:name in array.dtype.names/if:name in common_names/if:name not in col_name_list {lead}
If name is in the list of common_names then insert into
the column name list, but just once.

## get_col_name_map#for:idx, array in enumerate(arrays)/for:name in array.dtype.names/if:name in common_names/else/assign:others {lead}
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

    Use numpy to find the common dtype for a list of structured ndarray columns.

    Only allow columns within the following fundamental numpy data types:
    np.bool_, np.object_, np.number, np.character, np.void
    

## common_dtype#if:len(uniq_types) > 1/assign:incompat_types {lead}
Embed into the exception the actual list of incompatible types.

## common_dtype#for:arr in arrs {lead}
For string-type arrays need to explicitly fill in non-zero
values or the final arr_common = .. step is unpredictable.

## _check_for_sequence_of_structured_arrays#for:array in arrays/if:not isinstance(array, np.ndarray) or array.dtype.names is None {lead}
Must be structured array

## fix_column_name {doc}

    Fixes column names so that they are compatible with Numpy on
    Python 2.  Raises a ValueError exception if the column name
    contains Unicode characters, which can not reasonably be used as a
    column name.
    

## recarray_fromrecords {doc}

    Partial replacement for `~numpy.core.records.fromrecords` which includes
    a workaround for the bug with unicode arrays described at:
    https://github.com/astropy/astropy/issues/3052

    This should not serve as a full replacement for the original function;
    this only does enough to fulfill the needs of the table module.
    

## recarray_fromrecords#assign:nfields {lead}
Note: This is just copying what Numpy does for converting arbitrary rows
to column arrays in the recarray module; it could be there is a better
way
