---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This package contains functions for reading and writing Parquet
tables that are not meant to be used directly, but instead are
available as readers/writers in `astropy.table`.  See
:ref:`astropy:table_io` for more details.


## <module>#import:astropy.utils.exceptions {lead}
NOTE: Do not import anything from astropy.table here.
https://github.com/astropy/astropy/issues/6604

## __all__ {trail}
nothing is publicly scoped

## parquet_identify {doc}
Checks if input is in the Parquet format.

    Parameters
    ----------
    origin : Any
    filepath : str or None
    fileobj : `~pyarrow.NativeFile` or None
    *args, **kwargs

    Returns
    -------
    is_parquet : bool
        True if 'fileobj' is not None and is a pyarrow file, or if
        'filepath' is a string ending with '.parquet' or '.parq'.
        False otherwise.
    

## parquet_identify#if:fileobj is not None/try {trail}
safely test if pyarrow file

## parquet_identify#if:fileobj is not None/try/assign:pos {trail}
store current stream position

## parquet_identify#if:fileobj is not None/assign:signature/arg:4 {trail}
read first 4 bytes

## parquet_identify#if:fileobj is not None/call:fileobj.seek/arg:pos {trail}
return to original location

## read_table_parquet {doc}

    Read a Table object from a Parquet file.

    This requires `pyarrow <https://arrow.apache.org/docs/python/>`_
    to be installed.

    The ``filters`` parameter consists of predicates that are expressed
    in disjunctive normal form (DNF), like ``[[('x', '=', 0), ...], ...]``.
    DNF allows arbitrary boolean logical combinations of single column
    predicates. The innermost tuples each describe a single column predicate.
    The list of inner predicates is interpreted as a conjunction (AND),
    forming a more selective and multiple column predicate. Finally, the most
    outer list combines these filters as a disjunction (OR).

    Predicates may also be passed as List[Tuple]. This form is interpreted
    as a single conjunction. To express OR in predicates, one must
    use the (preferred) List[List[Tuple]] notation.

    Each tuple has format: (``key``, ``op``, ``value``) and compares the
    ``key`` with the ``value``.
    The supported ``op`` are:  ``=`` or ``==``, ``!=``, ``<``, ``>``, ``<=``,
    ``>=``, ``in`` and ``not in``. If the ``op`` is ``in`` or ``not in``, the
    ``value`` must be a collection such as a ``list``, a ``set`` or a
    ``tuple``.

    For example:

    .. code-block:: python

        ('x', '=', 0)
        ('y', 'in', ['a', 'b', 'c'])
        ('z', 'not in', {'a','b'})

    Parameters
    ----------
    input : str or path-like or file-like object
        If a string or path-like object, the filename to read the table from.
        If a file-like object, the stream to read data.
    include_names : list [str], optional
        List of names to include in output. If not supplied, then
        include all columns.
    exclude_names : list [str], optional
        List of names to exclude from output (applied after ``include_names``).
        If not supplied then no columns are excluded.
    schema_only : bool, optional
        Only read the schema/metadata with table information.
    filters : list [tuple] or list [list [tuple] ] or None, optional
        Rows which do not match the filter predicate will be removed from
        scanned data.  See `pyarrow.parquet.read_table()` for details.

    Returns
    -------
    table : `~astropy.table.Table`
        Table will have zero rows and only metadata information
        if schema_only is True.
    

## read_table_parquet#if:not isinstance(input, (str, os.PathLike))/if:not hasattr(input, "read") {lead}
The 'read' attribute is the key component of a generic
file-like object.

## read_table_parquet#if:schema.metadata is not None {lead}
Pyarrow stores all metadata as byte-strings, so we convert
to UTF-8 strings here.

## read_table_parquet#assign:meta_dict {lead}
parse metadata from table yaml

## read_table_parquet#assign:full_table_columns {lead}
parse and set serialized columns

## read_table_parquet#if:include_names is not None {lead}
Apply include_names before exclude_names

## read_table_parquet#assign:use_names~2 {lead}
Preserve column ordering via list, and use this dict trick
to remove duplicates and preserve ordering (for mixin columns)

## read_table_parquet#assign:names_to_read {lead}
names_to_read is a list of actual serialized column names, where
e.g. the requested name 'time' becomes ['time.jd1', 'time.jd2']

## read_table_parquet#if:has_serialized_columns {lead}
We need to pop any unread serialized columns out of the meta_dict.

## read_table_parquet#if:not schema_only {lead}
whether to return the whole table or a formatted empty table.

## read_table_parquet#if:not schema_only/assign:pa_table {lead}
Read the pyarrow table, specifying columns and filters.

## read_table_parquet#assign:dtype {lead}
Determine numpy/astropy types of columns from the arrow table.

## read_table_parquet#for:name in names_to_read/if:isinstance(t, pa.FixedSizeListType)/assign:value_type {lead}
The FixedSizeListType has an arrow value_type and a size.

## read_table_parquet#for:name in names_to_read/if:isinstance(t, pa.FixedSizeListType)/elif:isinstance(t, pa.ListType)/assign:value_type {lead}
The ListType (variable length arrays) has a value type.

## read_table_parquet#for:name in names_to_read/if:isinstance(t, pa.FixedSizeListType)/else/assign:value_type {lead}
All other arrow column types are the value_type.

## read_table_parquet#for:name in names_to_read/if:value_type not in (pa.string(), pa.binary())/if:shape is None {lead}
Convert the pyarrow value type into a numpy dtype (which is returned
by the to_pandas_type() method).
If this is an array column, the numpy dtype needs the shape as well.

## read_table_parquet#for:name in names_to_read/assign:md_name {lead}
Special-case for string and binary columns

## read_table_parquet#for:name in names_to_read/if:md_name in md/assign:strlen {lead}
String/bytes length from header.

## read_table_parquet#for:name in names_to_read/if:md_name in md/elif:schema_only {trail}
Find the maximum string length.

## read_table_parquet#for:name in names_to_read/if:md_name in md/elif:schema_only/assign:strlen {lead}
Choose an arbitrary string length since
are not reading in the table.

## read_table_parquet#for:name in names_to_read/if:shape is None {lead}
If this is an array column, the numpy dtype needs the shape as well.

## read_table_parquet#if:schema_only/assign:data {lead}
If we only need the schema, create an empty table with the correct dtype.

## read_table_parquet#if:schema_only/assign:table/arg:data {post}
If we need the full table, create the table and add the columns
one at a time. This minimizes data copying.

## read_table_parquet#if:schema_only/else/for:name, dt in zip(names_to_read, dtype)/assign:col {lead}
First convert the arrow column to a numpy array.

## read_table_parquet#if:schema_only/else/for:name, dt in zip(names_to_read, dtype)/if:t in (pa.string(), pa.binary())/assign:col {lead}
If it is a string/binary type, coerce it to the correct type.

## read_table_parquet#if:schema_only/else/for:name, dt in zip(names_to_read, dtype)/if:t in (pa.string(), pa.binary())/elif:isinstance(t, pa.FixedSizeListType)/if:len(col) > 0 {lead}
If it is a FixedSizeListType (array column) then it needs to
be broken into a 2D array, but only if the table has a non-zero
length.

## read_table_parquet#if:schema_only/else/for:name, dt in zip(names_to_read, dtype)/if:t in (pa.string(), pa.binary())/elif:isinstance(t, pa.FixedSizeListType)/if:len(col) > 0/if:t.value_type in (pa.string(), pa.binary())/assign:col {lead}
If it is a string/binary type, coerce it to the
correct type.
The conversion dtype is only the first element
in the dtype tuple.

## read_table_parquet#if:schema_only/else/for:name, dt in zip(names_to_read, dtype)/if:t in (pa.string(), pa.binary())/elif:isinstance(t, pa.FixedSizeListType)/if:len(col) > 0/else/assign:col {lead}
This is an empty column, and needs to be created with the
correct type.

## read_table_parquet#if:schema_only/else/for:name, dt in zip(names_to_read, dtype)/if:t in (pa.string(), pa.binary())/elif:isinstance(t, pa.ListType)/if:t.value_type in (pa.string(), pa.binary()) {lead}
If we have a variable length string/binary column,
we need to convert each row to the proper type.

## read_table_parquet#if:meta_hdr is not None/assign:header_cols {lead}
Set description, format, unit, meta from the column
metadata that was serialized with the table.

## read_table_parquet#assign:table {lead}
Convert all compound columns to astropy objects
(e.g. time.jd1, time.jd2 into a single time column)

## write_table_parquet {doc}

    Write a Table object to a Parquet file.

    The parquet writer supports tables with regular columns, fixed-size array
    columns, and variable-length array columns (provided all arrays have the
    same type).

    This requires `pyarrow <https://arrow.apache.org/docs/python/>`_
    to be installed.

    Parameters
    ----------
    table : `~astropy.table.Table`
        Data table that is to be written to file.
    output : str or path-like
        The filename to write the table to.
    overwrite : bool, optional
        Whether to overwrite any existing file without warning. Default `False`.

    Notes
    -----
    Tables written with array columns (fixed-size or variable-length) cannot
    be read with pandas.

    Raises
    ------
    ValueError
        If one of the columns has a mixed-type variable-length array, or
        if it is a zero-length table and any of the columns are variable-length
        arrays.
    

## write_table_parquet#with:serialize_context_as("parquet") {lead}
Convert all compound columns into serialized column names, where
e.g. 'time' becomes ['time.jd1', 'time.jd2'].

## write_table_parquet#assign:meta_yaml {lead}
We store the encoded serialization metadata as a yaml string.

## write_table_parquet#assign:type_list {lead}
Build the pyarrow schema by converting from the numpy dtype of each
column to an equivalent pyarrow type with from_numpy_dtype()

## write_table_parquet#for:name in encode_table.dtype.names/if:dt.type == np.object_/if:len(encode_table) > 0 {lead}
If the column type is np.object_, then it should be a column
of variable-length arrays. This can be serialized with parquet
provided all of the elements have the same data-type.
Additionally, if the table has no elements, we cannot deduce
the datatype, and hence cannot serialize the table.

## write_table_parquet#for:name in encode_table.dtype.names/if:dt.type == np.object_/if:len(encode_table) > 0/for:row in encode_table[name] {lead}
Check that the variable-length array all has the same type.

## write_table_parquet#for:name in encode_table.dtype.names/if:dt.type == np.object_/if:len(encode_table) > 0/assign:arrow_type {lead}
Calling pa.list_() creates a ListType which is an array of variable-
length elements.

## write_table_parquet#for:name in encode_table.dtype.names/if:dt.type == np.object_/elif:len(dt.shape) > 0/assign:arrow_type {lead}
This column has a shape, and is an array type column.  Calling
pa.list_() with a list_size creates a FixedSizeListType, which
is an array of fixed-length elements.

## write_table_parquet#for:name in encode_table.dtype.names/if:dt.type == np.object_/else/assign:arrow_type {lead}
This is a standard column.

## write_table_parquet#assign:metadata {post}
Parquet will retain the datatypes of columns, but string and
byte column length is lost.  Therefore, we special-case these
types to record the length for precise round-tripping.

## write_table_parquet#for:name, col in encode_table.columns.items()/if:t is np.object_/if:t == np.str_ or t == np.bytes_/assign:itemsize {lead}
We need to scan through all of them.

## write_table_parquet#assign:metadata_encode {lead}
Pyarrow stores all metadata as byte strings, so we explicitly encode
our unicode strings in metadata as UTF-8 byte strings here.

## write_table_parquet#if:os.path.exists(output)/if:overwrite/call:os.remove {lead}
We must remove the file prior to writing below.

## write_table_parquet#with:parquet.ParquetWriter(output, schema, version=writer_version) {lead}
We use version='2.0' for full support of datatypes including uint32.

## write_table_parquet#with:parquet.ParquetWriter(output, schema, version=writer_version)/assign:arrays {lead}
Convert each Table column to a pyarrow array

## write_table_parquet#with:parquet.ParquetWriter(output, schema, version=writer_version)/for:name in encode_table.dtype.names/assign:dt_new {lead}
Parquet must be stored little-endian.  When we use astype(..., copy=False)
we get a very fast conversion when the dtype is unchanged, and only
incur a cost when we need to do a byte-swap operation.

## write_table_parquet#with:parquet.ParquetWriter(output, schema, version=writer_version)/for:name in encode_table.dtype.names/if:dt.type == np.object_/assign:val {lead}
Turn the column into a list of numpy arrays.

## write_table_parquet#with:parquet.ParquetWriter(output, schema, version=writer_version)/assign:pa_table {lead}
Create a pyarrow table from the list of arrays and the schema

## write_table_parquet#with:parquet.ParquetWriter(output, schema, version=writer_version)/call:writer.write_table {lead}
Write the pyarrow table to a file

## _get_names {doc}
Recursively find the names in a serialized column dictionary.

    Parameters
    ----------
    _dict : `dict`
        Dictionary from astropy __serialized_columns__

    Returns
    -------
    all_names : `list` [`str`]
        All the column names mentioned in _dict and sub-dicts.
    

## register_parquet {doc}

    Register Parquet with Unified I/O.
    
