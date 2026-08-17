---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see PYFITS.rst

## <module>#import:astropy.io.fits.column {lead}
This module may have many dependencies on astropy.io.fits.column, but
astropy.io.fits.column has fewer dependencies overall, so it's easier to
keep table/column-related utilities in astropy.io.fits.column

## FITSTableDumpDialect {doc}

    A CSV dialect for the Astropy format of ASCII dumps of FITS tables.
    

## _TableLikeHDU {doc}

    A class for HDUs that have table-like data.  This is used for both
    Binary/ASCII tables as well as Random Access Group HDUs (which are
    otherwise too dissimilar for tables to use _TableBaseHDU directly).
    

## _TableLikeHDU._uint {lead}
TODO: Temporary flag representing whether uints are enabled; remove this
after restructuring to support uints by default on a per-column basis

## _TableLikeHDU._load_variable_length_data {lead}
The following flag can be used by subclasses to determine whether to load
variable length data from the heap automatically or whether the columns
should contain the size and offset in the heap and let the subclass
decide when to load the data from the heap. This can be used for example
in CompImageHDU to only load data tiles that are needed.

## _TableLikeHDU.match_header {doc}

        This is an abstract HDU type for HDUs that contain table-like data.
        This is even more abstract than _TableBaseHDU which is specifically for
        the standard ASCII and Binary Table types.
        

## _TableLikeHDU.from_columns {doc}

        Given either a `ColDefs` object, a sequence of `Column` objects,
        or another table HDU or table data (a `FITS_rec` or multi-field
        `numpy.ndarray` or `numpy.recarray` object, return a new table HDU of
        the class this method was called on using the column definition from
        the input.

        See also `FITS_rec.from_columns`.

        Parameters
        ----------
        columns : sequence of `Column`, `ColDefs` -like
            The columns from which to create the table data, or an object with
            a column-like structure from which a `ColDefs` can be instantiated.
            This includes an existing `BinTableHDU` or `TableHDU`, or a
            `numpy.recarray` to give some examples.

            If these columns have data arrays attached that data may be used in
            initializing the new table.  Otherwise the input columns will be
            used as a template for a new table with the requested number of
            rows.

        header : `Header`
            An optional `Header` object to instantiate the new HDU yet.  Header
            keywords specifically related to defining the table structure (such
            as the "TXXXn" keywords like TTYPEn) will be overridden by the
            supplied column definitions, but all other informational and data
            model-specific keywords are kept.

        nrows : int
            Number of rows in the new table.  If the input columns have data
            associated with them, the size of the largest input column is used.
            Otherwise the default is 0.

        fill : bool
            If `True`, will fill all cells with zeros or blanks.  If `False`,
            copy the data from input, undefined cells will still be filled with
            zeros/blanks.

        character_as_bytes : bool
            Whether to return bytes for string columns when accessed from the
            HDU. By default this is `False` and (unicode) strings are returned,
            but for large tables this may use up a lot of memory.

        Notes
        -----
        Any additional keyword arguments accepted by the HDU class's
        ``__init__`` may also be passed in as keyword arguments.
        

## _TableLikeHDU.columns {doc}

        The :class:`ColDefs` objects describing the columns in this table.
        

## _TableLikeHDU.columns#return {lead}
The base class doesn't make any assumptions about where the column
definitions come from, so just return an empty ColDefs

## _TableLikeHDU._nrows {doc}

        table-like HDUs must provide an attribute that specifies the number of
        rows in the HDU's table.

        For now this is an internal-only attribute.
        

## _TableLikeHDU._get_tbdata {doc}
Get the table data from an input HDU object.

## _TableLikeHDU._get_tbdata#if:self._load_variable_length_data and any(type(r) in (_FormatP, _FormatQ) for r in columns._recformats) and self._data_size is not None and self._data_size > self._theap {lead}
TODO: Details related to variable length arrays need to be dealt with
specifically in the BinTableHDU class, since they're a detail
specific to FITS binary tables

## _TableLikeHDU._get_tbdata#if:self._load_variable_length_data and any(type(r) in (_FormatP, _FormatQ) for r in columns._recformats) and self._data_size is not None and self._data_size > self._theap/assign:raw_data {lead}
We have a heap; include it in the raw_data

## _TableLikeHDU._get_tbdata#if:self._load_variable_length_data and any(type(r) in (_FormatP, _FormatQ) for r in columns._recformats) and self._data_size is not None and self._data_size > self._theap/else/if:raw_data is None/assign:raw_data {lead}
This can happen when a brand new table HDU is being created
and no data has been assigned to the columns, which case just
return an empty array

## _TableLikeHDU._init_tbdata#assign:data._uint {lead}
hack to enable pseudo-uint support

## _TableLikeHDU._init_tbdata#assign:data._heapoffset {lead}
pass datLoc, for P format

## _TableLikeHDU._init_tbdata#for:idx, col in enumerate(columns) {lead}
pass the attributes

## _TableLikeHDU._init_tbdata#for:idx, col in enumerate(columns)/assign:col.array {lead}
get the data for each column object from the rec.recarray

## _TableLikeHDU._init_tbdata#del:columns._arrays {lead}
delete the _arrays attribute so that it is recreated to point to the
new data placed in the column object above

## _TableLikeHDU._update_load_data {doc}
Load the data if asked to.

## _TableLikeHDU._update_column_added {doc}

        Update the data upon addition of a new column through the `ColDefs`
        interface.
        

## _TableLikeHDU.data {lead}
recreate data from the columns

## _TableLikeHDU._update_column_removed {doc}

        Update the data upon removal of a column through the `ColDefs`
        interface.
        

## _TableLikeHDU._update_column_removed#assign:self.data {lead}
recreate data from the columns

## _TableBaseHDU {doc}

    FITS table extension base HDU class.

    Parameters
    ----------
    data : array
        Data to be used.
    header : `Header` instance
        Header to be used. If the ``data`` is also specified, header keywords
        specifically related to defining the table structure (such as the
        "TXXXn" keywords like TTYPEn) will be overridden by the supplied column
        definitions, but all other informational and data model-specific
        keywords are kept.
    name : str
        Name to be populated in ``EXTNAME`` keyword.
    uint : bool, optional
        Set to `True` if the table contains unsigned integer columns.
    ver : int > 0 or None, optional
        The ver of the HDU, will be the value of the keyword ``EXTVER``.
        If not given or None, it defaults to the value of the ``EXTVER``
        card of the ``header`` or 1.
        (default: None)
    character_as_bytes : bool
        Whether to return bytes for string columns. By default this is `False`
        and (unicode) strings are returned, but this does not respect memory
        mapping and loads the whole column in memory when accessed.
    

## _TableBaseHDU.__init__#if:data is DELAYED/if:header is None {lead}
this should never happen

## _TableBaseHDU.__init__#if:data is DELAYED/if:header is None/else {lead}
if the file is read the first time, no need to copy, and keep it
unchanged

## _TableBaseHDU.__init__#if:data is DELAYED/else/assign:cards {lead}
construct a list of cards of minimal header

## _TableBaseHDU.__init__#if:data is DELAYED/else/if:header is not None/assign:hcopy {lead}
Make a "copy" (not just a view) of the input header, since it
may get modified.  the data is still a "view" (for now)

## _TableBaseHDU.__init__#if:data is DELAYED/else/if:isinstance(data, np.ndarray) and data.dtype.fields is not None/if:isinstance(data, self._data_type) {lead}
self._data_type is FITS_rec.

## _TableBaseHDU.__init__#if:data is DELAYED/else/if:isinstance(data, np.ndarray) and data.dtype.fields is not None/if:header is not None {lead}
TEMP: Special column keywords are normally overwritten by attributes
from Column objects. In Astropy 3.0, several new keywords are now
recognized as being special column keywords, but we don't
automatically clear them yet, as we need to raise a deprecation
warning for at least one major version.

## _TableBaseHDU.__init__#if:data is DELAYED/else/if:isinstance(data, np.ndarray) and data.dtype.fields is not None/if:header is not None/for:keyword in header.keys()/try/except:Exception/continue {trail}
skip if there is no match

## _TableBaseHDU.__init__#if:data is DELAYED/else/if:isinstance(data, np.ndarray) and data.dtype.fields is not None/assign:self._header["NAXIS1"] {lead}
TODO: Too much of the code in this class uses header keywords
in making calculations related to the data size.  This is
unreliable, however, in cases when users mess with the header
unintentionally--code that does this should be cleaned up.

## _TableBaseHDU.__init__#if:data is DELAYED/else/if:isinstance(data, np.ndarray) and data.dtype.fields is not None/with:suppress(TypeError, AttributeError)/for:idx, col in enumerate(self.columns) {lead}
Make the ndarrays in the Column objects of the ColDefs
object of the HDU reference the same ndarray as the HDU's
FITS_rec object.

## _TableBaseHDU.__init__#if:data is DELAYED/else/if:isinstance(data, np.ndarray) and data.dtype.fields is not None/with:suppress(TypeError, AttributeError)/del:self.columns._arrays {lead}
Delete the _arrays attribute so that it is recreated to
point to the new data placed in the column objects above

## _TableBaseHDU.__init__#if:name {lead}
Ensure that the correct EXTNAME is set on the new header if one was
created, or that it overrides the existing EXTNAME if different

## _TableBaseHDU.match_header {doc}

        This is an abstract type that implements the shared functionality of
        the ASCII and Binary Table HDU types, which should be used instead of
        this.
        

## _TableBaseHDU.columns {doc}

        The :class:`ColDefs` objects describing the columns in this table.
        

## _TableBaseHDU.data~1#del:self.columns {lead}
Columns should now just return a reference to the data._coldefs

## _TableBaseHDU.data~2#if:data is None and self.columns/assign:formats {lead}
Create a new table with the same columns, but empty rows

## _TableBaseHDU.data~2#if:isinstance(data, np.ndarray) and data.dtype.fields is not None/assign:data {lead}
Go ahead and always make a view, even if the data is already the
correct class (self._data_type) so we can update things like the
column defs, if necessary

## _TableBaseHDU.data~2#if:isinstance(data, np.ndarray) and data.dtype.fields is not None/if:not isinstance(data.columns, self._columns_type)/assign:new_columns {lead}
This would be the place, if the input data was for an ASCII
table and this is binary table, or vice versa, to convert the
data to the appropriate format for the table type

## _TableBaseHDU.data~2#if:isinstance(data, np.ndarray) and data.dtype.fields is not None/with:suppress(TypeError, AttributeError)/for:idx, col in enumerate(self.columns) {lead}
Make the ndarrays in the Column objects of the ColDefs
object of the HDU reference the same ndarray as the HDU's
FITS_rec object.

## _TableBaseHDU.data~2#if:isinstance(data, np.ndarray) and data.dtype.fields is not None/with:suppress(TypeError, AttributeError)/del:self.columns._arrays {lead}
Delete the _arrays attribute so that it is recreated to
point to the new data placed in the column objects above

## _TableBaseHDU.data~2#return {lead}
returning the data signals to lazyproperty that we've already handled
setting self.__dict__['data']

## _TableBaseHDU.update {lead}
TODO: Need to either rename this to update_header, for symmetry with the
Image HDUs, or just at some point deprecate it and remove it altogether,
since header updates should occur automatically when necessary...

## _TableBaseHDU.update {doc}

        Update header keywords to reflect recent changes of columns.
        

## _TableBaseHDU.copy {doc}

        Make a copy of the table HDU, both header and data are copied.
        

## _TableBaseHDU.copy#return {lead}
touch the data, so it's defined (in the case of reading from a
FITS file)

## _TableBaseHDU._prewriteto#if:self._has_data/assign:self._header["TFIELDS"] {lead}
check TFIELDS and NAXIS2

## _TableBaseHDU._prewriteto#if:self._has_data/assign:tbsize {lead}
calculate PCOUNT, for variable length tables

## _TableBaseHDU._prewriteto#if:self._has_data/call:self._populate_table_keywords {lead}
update the other T****n keywords

## _TableBaseHDU._prewriteto#if:self._has_data/for:idx in range(self.data._nfields) {lead}
update TFORM for variable length columns

## _TableBaseHDU._prewriteto#if:self._has_data/for:idx in range(self.data._nfields)/if:isinstance(format, _FormatP)/assign:format_cls {lead}
May be either _FormatP or _FormatQ

## _TableBaseHDU._verify {doc}

        _TableBaseHDU verify method.
        

## _TableBaseHDU._summary {doc}

        Summarize the HDU: name, dimensions, and formats.
        

## _TableBaseHDU._summary#if:self._data_loaded {lead}
if data is touched, use data info.

## _TableBaseHDU._summary#if:self._data_loaded/else {lead}
if data is not touched yet, use header info.

## _TableBaseHDU._update_column_removed#call:self._clear_table_keywords {lead}
Fix the header to reflect the column removal

## _TableBaseHDU._update_column_attribute_changed {doc}

        Update the header when one of the column objects is updated.
        

## _TableBaseHDU._update_column_attribute_changed#assign:base_keyword {lead}
base_keyword is the keyword without the index such as TDIM
while keyword is like TDIM1

## _TableBaseHDU._update_column_attribute_changed#if:keyword in self._header/if:new_value is None/del:self._header[keyword] {lead}
If the new value is None, i.e. None was assigned to the
column attribute, then treat this as equivalent to deleting
that attribute

## _TableBaseHDU._update_column_attribute_changed#if:keyword in self._header/else/for:before_keyword in reversed(KEYWORD_NAMES[:keyword_idx]) {lead}
Determine the appropriate keyword to insert this one before/after
if it did not already exist in the header

## _TableBaseHDU._update_column_attribute_changed#if:keyword in self._header/else/for:before_keyword in reversed(KEYWORD_NAMES[:keyword_idx])/else/for:after_keyword in KEYWORD_NAMES[keyword_idx + 1 :]/else/assign:self._header[keyword] {lead}
Just append

## _TableBaseHDU._clear_table_keywords {doc}

        Wipe out any existing table definition keywords from the header.

        If specified, only clear keywords for the given table index (shifting
        up keywords for any other columns).  The index is zero-based.
        Otherwise keywords for all columns.
        

## _TableBaseHDU._clear_table_keywords#assign:table_keywords {lead}
First collect all the table structure related keyword in the header
into a single list so we can then sort them by index, which will be
useful later for updating the header in a sensible order (since the
header *might* not already be written in a reasonable order)

## _TableBaseHDU._clear_table_keywords#for:idx, keyword in enumerate(self._header.keys())/try/except:Exception/continue {trail}
skip if there is no match

## _TableBaseHDU._clear_table_keywords#for:idx, keyword in enumerate(self._header.keys())/if:base_keyword in KEYWORD_TO_ATTRIBUTE/if:base_keyword in { "TCTYP", "TCUNI", "TCRPX", "TCRVL", "TCDLT", "TRPOS", } {lead}
TEMP: For Astropy 3.0 we don't clear away the following keywords
as we are first raising a deprecation warning that these will be
dropped automatically if they were specified in the header. We
can remove this once we are happy to break backward-compatibility

## _TableBaseHDU._clear_table_keywords#for:idx, keyword in enumerate(self._header.keys())/if:base_keyword in KEYWORD_TO_ATTRIBUTE/assign:num {trail}
convert to zero-base

## _TableBaseHDU._clear_table_keywords#assign:rev_sorted_idx_0 {lead}
First delete

## _TableBaseHDU._clear_table_keywords#if:index is not None {lead}
Now shift up remaining column keywords if only one column was cleared

## _TableBaseHDU._clear_table_keywords#if:index is not None/if:"TFIELDS" in self._header {lead}
Also decrement TFIELDS

## _TableBaseHDU._populate_table_keywords {doc}
Populate the new table definition keywords from the header.

## TableHDU {doc}

    FITS ASCII table extension HDU class.

    Parameters
    ----------
    data : array or `FITS_rec`
        Data to be used.
    header : `Header`
        Header to be used.
    name : str
        Name to be populated in ``EXTNAME`` keyword.
    ver : int > 0 or None, optional
        The ver of the HDU, will be the value of the keyword ``EXTVER``.
        If not given or None, it defaults to the value of the ``EXTVER``
        card of the ``header`` or 1.
        (default: None)
    character_as_bytes : bool
        Whether to return bytes for string columns. By default this is `False`
        and (unicode) strings are returned, but this does not respect memory
        mapping and loads the whole column in memory when accessed.

    

## TableHDU._get_tbdata#assign:dup {lead}
determine if there are duplicate field names and if there
are throw an exception

## TableHDU._get_tbdata#assign:itemsize {lead}
TODO: Determine if this extra logic is necessary--I feel like the
_AsciiColDefs class should be responsible for telling the table what
its dtype should be...

## TableHDU._get_tbdata#for:idx in range(len(columns))/if:idx == len(columns) - 1/if:self._header["NAXIS1"] > itemsize {lead}
The last column is padded out to the value of NAXIS1

## TableHDU._calculate_datasum {doc}

        Calculate the value for the ``DATASUM`` card in the HDU.
        

## TableHDU._calculate_datasum#if:self._has_data/assign:bytes_array {lead}
We have the data to be used.
We need to pad the data to a block length before calculating
the datasum.

## TableHDU._calculate_datasum#if:self._has_data/else/return {lead}
This is the case where the data has not been read from the file
yet.  We can handle that in a generic manner so we do it in the
base class.  The other possibility is that there is no data at
all.  This can also be handled in a generic manner.

## TableHDU._verify {doc}

        `TableHDU` verify method.
        

## BinTableHDU {doc}

    Binary table HDU class.

    Parameters
    ----------
    data : array, `FITS_rec`, or `~astropy.table.Table`
        Data to be used.
    header : `Header`
        Header to be used.
    name : str
        Name to be populated in ``EXTNAME`` keyword.
    uint : bool, optional
        Set to `True` if the table contains unsigned integer columns.
    ver : int > 0 or None, optional
        The ver of the HDU, will be the value of the keyword ``EXTVER``.
        If not given or None, it defaults to the value of the ``EXTVER``
        card of the ``header`` or 1.
        (default: None)
    character_as_bytes : bool
        Whether to return bytes for string columns. By default this is `False`
        and (unicode) strings are returned, but this does not respect memory
        mapping and loads the whole column in memory when accessed.

    

## BinTableHDU._calculate_datasum_with_heap {doc}

        Calculate the value for the ``DATASUM`` card given the input data.
        

## BinTableHDU._calculate_datasum_with_heap#with:_binary_table_byte_swap(self.data)/if:data._get_raw_data() is None {lead}
Now add in the heap data to the checksum (we can skip any gap
between the table and the heap since it's all zeros and doesn't
contribute to the checksum

## BinTableHDU._calculate_datasum_with_heap#with:_binary_table_byte_swap(self.data)/if:data._get_raw_data() is None/for:idx in range(data._nfields) {lead}
This block is still needed because
test_variable_length_table_data leads to ._get_raw_data
returning None which means _get_heap_data doesn't work.
Which happens when the data is loaded in memory rather than
being unloaded on disk

## BinTableHDU._calculate_datasum_with_heap#with:_binary_table_byte_swap(self.data)/if:data._get_raw_data() is None/for:idx in range(data._nfields)/if:isinstance(data.columns._recformats[idx], _FormatP)/for:coldata in data.field(idx)/if:not len(coldata) {lead}
coldata should already be byteswapped from the call
to _binary_table_byte_swap

## BinTableHDU._calculate_datasum {doc}

        Calculate the value for the ``DATASUM`` card in the HDU.
        

## BinTableHDU._calculate_datasum#if:self._has_data/return {lead}
This method calculates the datasum while incorporating any
heap data, which is obviously not handled from the base
_calculate_datasum

## BinTableHDU._calculate_datasum#if:self._has_data/else/return {lead}
This is the case where the data has not been read from the file
yet.  We can handle that in a generic manner so we do it in the
base class.  The other possibility is that there is no data at
all.  This can also be handled in a generic manner.

## BinTableHDU._writedata_internal#with:_binary_table_byte_swap(self.data)/if:_has_unicode_fields(data)/call:self._writedata_by_row {lead}
If the raw data was a user-supplied recarray, we can't write
unicode columns directly to the file, so we have to switch
to a slower row-by-row write

## BinTableHDU._writedata_internal#with:_binary_table_byte_swap(self.data)/if:_has_unicode_fields(data)/else/if:data._gap > 0 {lead}
write out the heap of variable length array columns this has
to be done after the "regular" data is written (above)
to avoid a bug in the lustre filesystem client, don't
write 0-byte objects

## BinTableHDU._writedata_internal#with:_binary_table_byte_swap(self.data)/if:not self._manages_own_heap/for:idx in range(data._nfields) {lead}
Write the heap data one column at a time, in the order
that the data pointers appear in the column (regardless
if that data pointer has a different, previous heap
offset listed)

## BinTableHDU._writedata_by_row#for:idx in range(len(self.data)) {lead}
Creating Record objects is expensive (as in
`for row in self.data:` so instead we just iterate over the row
indices and get one field at a time:

## BinTableHDU._writedata_by_row#for:idx in range(len(self.data))/for:field in fields/if:field.dtype.kind == "U"/assign:i {lead}
Read the field *width* by reading past the field kind.

## BinTableHDU._writedata_by_row#for:idx in range(len(self.data))/for:field in fields/if:field_width is not None/assign:padding {lead}
Fix padding problem (see #5296).

## BinTableHDU.dump {doc}

        Dump the table HDU to a file in ASCII format.  The table may be dumped
        in three separate files, one containing column definitions, one
        containing header parameters, and one for table data.

        Parameters
        ----------
        datafile : path-like or file-like, optional
            Output data file.  The default is the root name of the
            fits file associated with this HDU appended with the
            extension ``.txt``.

        cdfile : path-like or file-like, optional
            Output column definitions file.  The default is `None`, no
            column definitions output is produced.

        hfile : path-like or file-like, optional
            Output header parameters file.  The default is `None`,
            no header parameters output is produced.

        overwrite : bool, optional
            If ``True``, overwrite the output file if it exists. Raises an
            ``OSError`` if ``False`` and the output file exists. Default is
            ``False``.

        Notes
        -----
        The primary use for the `dump` method is to allow viewing and editing
        the table data and parameters in a standard text editor.
        The `load` method can be used to create a new table from the three
        plain text (ASCII) files.
        

## BinTableHDU.dump#assign:exist {lead}
check if the output files already exist

## BinTableHDU.dump#call:self._dump_data {lead}
Process the data

## BinTableHDU.dump#if:cdfile {lead}
Process the column definitions

## BinTableHDU.dump#if:hfile {lead}
Process the header parameters

## BinTableHDU.load {doc}

        Create a table from the input ASCII files.  The input is from up to
        three separate files, one containing column definitions, one containing
        header parameters, and one containing column data.

        The column definition and header parameters files are not required.
        When absent the column definitions and/or header parameters are taken
        from the header object given in the header argument; otherwise sensible
        defaults are inferred (though this mode is not recommended).

        Parameters
        ----------
        datafile : path-like or file-like
            Input data file containing the table data in ASCII format.

        cdfile : path-like or file-like, optional
            Input column definition file containing the names,
            formats, display formats, physical units, multidimensional
            array dimensions, undefined values, scale factors, and
            offsets associated with the columns in the table.  If
            `None`, the column definitions are taken from the current
            values in this object.

        hfile : path-like or file-like, optional
            Input parameter definition file containing the header
            parameter definitions to be associated with the table.  If
            `None`, the header parameter definitions are taken from
            the current values in this objects header.

        replace : bool, optional
            When `True`, indicates that the entire header should be
            replaced with the contents of the ASCII file instead of
            just updating the current header.

        header : `~astropy.io.fits.Header`, optional
            When the cdfile and hfile are missing, use this Header object in
            the creation of the new table and HDU.  Otherwise this Header
            supersedes the keywords from hfile, which is only used to update
            values not present in this Header, unless ``replace=True`` in which
            this Header's values are completely replaced with the values from
            hfile.

        Notes
        -----
        The primary use for the `load` method is to allow the input of ASCII
        data that was edited in a standard text editor of the table data and
        parameters.  The `dump` method can be used to create the initial ASCII
        files.
        

## BinTableHDU.load#if:header is None {lead}
Process the parameter file

## BinTableHDU.load#if:cdfile {lead}
Process the column definitions file

## BinTableHDU.load#assign:data {lead}
Process the data file

## BinTableHDU.load#assign:hdu {lead}
Create a new HDU using the supplied header and data

## BinTableHDU#assign:load/arg:load {post}
Have to create a classmethod from this here instead of as a decorator;
otherwise we can't update __doc__

## BinTableHDU._dump_data {doc}

        Write the table data in the ASCII format read by BinTableHDU.load()
        to fileobj.
        

## BinTableHDU._dump_data.format_value {lead}
Process each row of the table and output one row at a time

## BinTableHDU._dump_data.format_value#if:format[0] == "S"/elif:format in np.typecodes["AllInteger"]/return {lead}
output integer

## BinTableHDU._dump_data.format_value#if:format[0] == "S"/elif:format in np.typecodes["Float"]/return {lead}
output floating point

## BinTableHDU._dump_data#for:row in self.data/assign:line {trail}
the line for this row of the table

## BinTableHDU._dump_data#for:row in self.data/for:column in self.columns {lead}
Process each column of the row.

## BinTableHDU._dump_data#for:row in self.data/for:column in self.columns/assign:vla_format {lead}
format of data in a variable length array
where None means it is not a VLA:

## BinTableHDU._dump_data#for:row in self.data/for:column in self.columns/if:isinstance(format, _FormatP)/call:line.append~1 {lead}
P format means this is a variable length array so output
the length of the array for this row and set the format
for the VLA data

## BinTableHDU._dump_data#for:row in self.data/for:column in self.columns/if:vla_format/for:val in row[column.name].flat {lead}
Output the data for each element in the array

## BinTableHDU._dump_data#for:row in self.data/for:column in self.columns/if:vla_format/else/assign:dtype {lead}
The column data is a single element

## BinTableHDU._dump_coldefs {doc}

        Write the column definition parameters in the ASCII format read by
        BinTableHDU.load() to fileobj.
        

## BinTableHDU._dump_coldefs#for:column in self.columns {lead}
Process each column of the table and output the result to the
file one at a time

## BinTableHDU._load_data {doc}

        Read the table data from the ASCII file output by BinTableHDU.dump().
        

## BinTableHDU._load_data#assign:initialpos {trail}
We'll be returning here later

## BinTableHDU._load_data#assign:vla_lengths {lead}
First we need to do some preprocessing on the file to find out how
much memory we'll need to reserve for the table.  This is necessary
even if we already have the coldefs in order to determine how many
rows to reserve memory for

## BinTableHDU._load_data#for:row in linereader {lead}
TODO: The handling of VLAs could probably be simplified a bit

## BinTableHDU._load_data#for:idx, length in enumerate(vla_lengths)~1 {lead}
Update the recformats for any VLAs

## BinTableHDU._load_data#assign:hdu {lead}
TODO: In the future maybe enable loading a bit at a time so that we
can convert from this format to an actual FITS file on disk without
needing enough physical memory to hold the entire thing at once

## BinTableHDU._load_data#assign:data {lead}
TODO: It seems to me a lot of this could/should be handled from
within the FITS_rec class rather than here.

## BinTableHDU._load_data#for:idx, length in enumerate(vla_lengths)~2/if:length is not None/assign:recformats[idx] {lead}
NOTE: FormatQ not supported here; it's hard to determine
whether or not it will be necessary to use a wider descriptor
type. The function documentation will have to serve as a
warning that this is not supported.

## BinTableHDU._load_data.format_value#if:recformats[col] == FITS2NUMPY["L"] {lead}
Special formatting for a couple particular data types

## BinTableHDU._load_data.format_value#if:recformats[col] == FITS2NUMPY["L"]/elif:recformats[col] == FITS2NUMPY["M"]/return {lead}
For some reason, in arrays/fields where numpy expects a
complex it's not happy to take a string representation
(though it's happy to do that in other contexts), so we have
to convert the string representation for it:

## BinTableHDU._load_data#call:fileobj.seek {lead}
Jump back to the start of the data and create a new line reader

## BinTableHDU._load_data#for:row, line in enumerate(linereader)/while:idx < len(line)/if:line[idx] == "VLA_Length="/elif:dtype[col].shape/assign:array_size {lead}
This is an array column

## BinTableHDU._load_data#for:row, line in enumerate(linereader)/while:idx < len(line)/if:slice_ is None/assign:data[row][col] {lead}
This is a scalar row element

## BinTableHDU._load_coldefs {doc}

        Read the table column definitions from the ASCII file output by
        BinTableHDU.dump().
        

## _binary_table_byte_swap {doc}

    Ensures that all the data of a binary FITS table (represented as a FITS_rec
    object) is in a big-endian byte order.  Columns are swapped in-place one
    at a time, and then returned to their previous byte order when this context
    manager exits.

    Because a new dtype is needed to represent the byte-swapped columns, the
    new dtype is temporarily applied as well.
    

## _binary_table_byte_swap#for:idx, name in enumerate(orig_dtype.names)/if:field.itemsize > 1 and field_dtype.base.str[0] in swap_types {lead}
only swap unswapped
must use field_dtype.base here since for multi-element dtypes,
the .str with be '|V<N>' where <N> is the total bytes per element

## _binary_table_byte_swap#for:idx, name in enumerate(orig_dtype.names)/if:field.itemsize > 1 and field_dtype.base.str[0] in swap_types/assign:formats[-1] {lead}
Override the dtype for this field in the new record dtype with
the byteswapped version

## _binary_table_byte_swap#for:idx, name in enumerate(orig_dtype.names)/assign:recformat {lead}
deal with var length table
