---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This package contains functions for reading and writing HDF5 tables that are
not meant to be used directly, but instead are available as readers/writers in
`astropy.table`. See :ref:`astropy:table_io` for more details.


## <module>#import:astropy.utils.exceptions {lead}
NOTE: Do not import anything from astropy.table here.
https://github.com/astropy/astropy/issues/6604

## _find_all_structured_arrays {doc}

    Find all structured arrays in an HDF5 file
    

## read_table_hdf5 {doc}

    Read a Table object from an HDF5 file

    This requires `h5py <http://www.h5py.org/>`_ to be installed. If more than one
    table is present in the HDF5 file or group, the first table is read in and
    a warning is displayed.

    Parameters
    ----------
    input : str or :class:`h5py.File` or :class:`h5py.Group` or
        :class:`h5py.Dataset` If a string, the filename to read the table from.
        If an h5py object, either the file or the group object to read the
        table from.
    path : str
        The path from which to read the table inside the HDF5 file.
        This should be relative to the input file or group.
    character_as_bytes : bool
        If `True` then Table columns are left as bytes.
        If `False` then Table columns are converted to unicode.
    

## read_table_hdf5#assign:input_save {lead}
This function is iterative, and only gets to writing the file when
the input is an hdf5 Group. Moreover, the input variable is changed in
place.
Here, we save its value to be used at the end when the conditions are
right.

## read_table_hdf5#if:isinstance(input, (h5py.File, h5py.Group))/if:path is not None {lead}
If a path was specified, follow the path

## read_table_hdf5#if:isinstance(input, (h5py.File, h5py.Group))/if:isinstance(input, h5py.Group) {lead}
`input` is now either a group or a dataset. If it is a group, we
will search for all structured arrays inside the group, and if there
is one we can proceed otherwise an error is raised. If it is a
dataset, we just proceed with the reading.

## read_table_hdf5#if:isinstance(input, (h5py.File, h5py.Group))/if:isinstance(input, h5py.Group)/assign:arrays {lead}
Find all structured arrays in group

## read_table_hdf5#if:isinstance(input, (h5py.File, h5py.Group))/elif:not isinstance(input, h5py.Dataset)/if:hasattr(input, 'read') {lead}
If a file object was passed, then we need to extract the filename
because h5py cannot properly read in file objects.

## read_table_hdf5#if:isinstance(input, (h5py.File, h5py.Group))/elif:not isinstance(input, h5py.Dataset)/assign:f {lead}
Open the file for reading, and recursively call read_table_hdf5 with
the file object and the path.

## read_table_hdf5#import:astropy.table {lead~1}
If we are here, `input` should be a Dataset object, which we can now
convert to a Table.

## read_table_hdf5#import:astropy.table {lead~2}
Create a Table object

## read_table_hdf5#assign:old_version_meta {lead}
Read the meta-data from the file. For back-compatibility, we can read
the old file format where the serialized metadata were saved in the
attributes of the HDF5 dataset.
In the new format, instead, metadata are stored in a new dataset in the
same file. This is introduced in Astropy 3.0

## read_table_hdf5#if:old_version_meta or new_version_meta/if:new_version_meta/else/assign:header {lead}
Must be old_version_meta is True. if (A or B) and not A then B is True

## read_table_hdf5#if:old_version_meta or new_version_meta/assign:table {lead}
Construct new table with mixins, using tbl.meta['__serialized_columns__']
as guidance.

## read_table_hdf5#if:old_version_meta or new_version_meta/else/call:table.meta.update {lead}
Read the meta-data from the file

## _encode_mixins {doc}
Encode a Table ``tbl`` that may have mixin columns to a Table with only
    astropy Columns + appropriate meta-data to allow subsequent decoding.
    

## _encode_mixins#with:serialize_context_as('hdf5') {lead}
Convert the table to one with no mixins, only Column objects.  This adds
meta data which is extracted with meta.get_yaml_from_table.

## write_table_hdf5 {doc}

    Write a Table object to an HDF5 file

    This requires `h5py <http://www.h5py.org/>`_ to be installed.

    Parameters
    ----------
    table : `~astropy.table.Table`
        Data table that is to be written to file.
    output : str or :class:`h5py.File` or :class:`h5py.Group`
        If a string, the filename to write the table to. If an h5py object,
        either the file or the group object to write the table to.
    path : str
        The path to which to write the table inside the HDF5 file.
        This should be relative to the input file or group.
        If not specified, defaults to ``__astropy_table__``.
    compression : bool or str or int
        Whether to compress the table inside the HDF5 file. If set to `True`,
        ``'gzip'`` compression is used. If a string is specified, it should be
        one of ``'gzip'``, ``'szip'``, or ``'lzf'``. If an integer is
        specified (in the range 0-9), ``'gzip'`` compression is used, and the
        integer denotes the compression level.
    append : bool
        Whether to append the table to an existing HDF5 file.
    overwrite : bool
        Whether to overwrite any existing file without warning.
        If ``append=True`` and ``overwrite=True`` then only the dataset will be
        replaced; the file/group will not be overwritten.
    serialize_meta : bool
        Whether to serialize rich table meta-data when writing the HDF5 file, in
        particular such data required to write and read back mixin columns like
        ``Time``, ``SkyCoord``, or ``Quantity`` to the file.
    **create_dataset_kwargs
        Additional keyword arguments are passed to
        ``h5py.File.create_dataset()`` or ``h5py.Group.create_dataset()``.
    

## write_table_hdf5#if:path is None/assign:path {lead}
table is just an arbitrary, hardcoded string here.

## write_table_hdf5#if:isinstance(output, (h5py.File, h5py.Group))/elif:isinstance(output, str)/assign:f {lead}
Open the file for appending or writing

## write_table_hdf5#if:isinstance(output, (h5py.File, h5py.Group))/elif:isinstance(output, str)/try {lead}
Recursively call the write function

## write_table_hdf5#if:name in output_group {lead}
Check whether table already exists

## write_table_hdf5#if:name in output_group/if:append and overwrite/del:output_group[name] {lead}
Delete only the dataset itself

## write_table_hdf5#assign:table {lead}
Encode any mixin columns as plain columns + appropriate metadata

## write_table_hdf5#if:any(col.info.dtype.kind == 'U' for col in table.itercols()) {lead}
Table with numpy unicode strings can't be written in HDF5 so
to write such a table a copy of table is made containing columns as
bytestrings.  Now this copy of the table can be written in HDF5.

## write_table_hdf5#if:serialize_meta is False {lead}
Warn if information will be lost when serialize_meta=False.  This is
hardcoded to the set difference between column info attributes and what
HDF5 can store natively (name, dtype) with no meta.

## write_table_hdf5#if:compression {lead}
Write the table to the file

## write_table_hdf5#if:serialize_meta/else/for:key in table.meta {lead}
Write the Table meta dict key:value pairs to the file as HDF5
attributes.  This works only for a limited set of scalar data types
like numbers, strings, etc., but not any complex types.  This path
also ignores column meta like unit or format.

## register_hdf5 {doc}

    Register HDF5 with Unified I/O.
    
