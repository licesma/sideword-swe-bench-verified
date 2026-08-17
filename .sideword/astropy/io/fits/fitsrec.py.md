---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see PYFITS.rst

## FITS_record {doc}

    FITS record class.

    `FITS_record` is used to access records of the `FITS_rec` object.
    This will allow us to deal with scaled columns.  It also handles
    conversion/scaling of columns in ASCII tables.  The `FITS_record`
    class expects a `FITS_rec` object as input.
    

## FITS_record.__init__ {doc}

        Parameters
        ----------
        input : array
            The array to wrap.
        row : int, optional
            The starting logical row of the array.
        start : int, optional
            The starting column in the row associated with this object.
            Used for subsetting the columns of the `FITS_rec` object.
        end : int, optional
            The ending column in the row associated with this object.
            Used for subsetting the columns of the `FITS_rec` object.
        

## FITS_record.__repr__ {doc}

        Display a single row.
        

## FITS_record.field {doc}

        Get the field data of the record.
        

## FITS_record.setfield {doc}

        Set the field data of the record.
        

## FITS_rec {doc}

    FITS record array class.

    `FITS_rec` is the data part of a table HDU's data part.  This is a layer
    over the `~numpy.recarray`, so we can deal with scaled columns.

    It inherits all of the standard methods from `numpy.ndarray`.
    

## FITS_rec.__new__ {doc}

        Construct a FITS record array from a recarray.
        

## FITS_rec.__new__#if:input.dtype.subdtype is None {lead}
input should be a record array

## FITS_rec.__reduce__ {doc}

        Return a 3-tuple for pickling a FITS_rec. Use the super-class
        functionality but then add in a tuple of FITS_rec-specific
        values that get used in __setstate__.
        

## FITS_rec.__reduce__#assign:column_state {lead}
Define FITS_rec-specific attrs that get added to state

## FITS_rec.__reduce__#for:attrs in [ "_converted", "_heapoffset", "_heapsize", "_nfields", "_gap", "_uint", "parnames", "_coldefs", ]/with:suppress(AttributeError)/if:attrs == "_coldefs" {lead}
_coldefs can be Delayed, and file objects cannot be
picked, it needs to be deepcopied first

## FITS_rec.__array_finalize__#if:isinstance(obj, FITS_rec) and obj.dtype == self.dtype/elif:self.dtype.fields is not None/assign:self._nfields {lead}
This will allow regular ndarrays with fields, rather than
just other FITS_rec objects

## FITS_rec.__array_finalize__#if:isinstance(obj, FITS_rec) and obj.dtype == self.dtype/elif:self.dtype.fields is not None/for:col in self._coldefs {lead}
Work around chicken-egg problem.  Column.array relies on the
_coldefs attribute to set up ref back to parent FITS_rec; however
in the above line the self._coldefs has not been assigned yet so
this fails.  This patches that up...

## FITS_rec._init {doc}
Initializes internal attributes specific to FITS-isms.

## FITS_rec.from_columns {doc}

        Given a `ColDefs` object of unknown origin, initialize a new `FITS_rec`
        object.

        .. note::

            This was originally part of the ``new_table`` function in the table
            module but was moved into a class method since most of its
            functionality always had more to do with initializing a `FITS_rec`
            object than anything else, and much of it also overlapped with
            ``FITS_rec._scale_back``.

        Parameters
        ----------
        columns : sequence of `Column` or a `ColDefs`
            The columns from which to create the table data.  If these
            columns have data arrays attached that data may be used in
            initializing the new table.  Otherwise the input columns
            will be used as a template for a new table with the requested
            number of rows.

        nrows : int
            Number of rows in the new table.  If the input columns have data
            associated with them, the size of the largest input column is used.
            Otherwise the default is 0.

        fill : bool
            If `True`, will fill all cells with zeros or blanks.  If
            `False`, copy the data from input, undefined cells will still
            be filled with zeros/blanks.
        

## FITS_rec.from_columns#for:column in columns {lead}
read the delayed data

## FITS_rec.from_columns#del:columns._arrays {lead}
Reset columns._arrays (which we may want to just do away with
altogether

## FITS_rec.from_columns#if:nrows == 0 {lead}
use the largest column shape as the shape of the record

## FITS_rec.from_columns#assign:data._coldefs {lead}
Previously this assignment was made from hdu.columns, but that's a
bug since if a _TableBaseHDU has a FITS_rec in its .data attribute
the _TableBaseHDU.columns property is actually returned from
.data._coldefs, so this assignment was circular!  Don't make that
mistake again.
All of this is an artifact of the fragility of the FITS_rec class,
and that it can't just be initialized by columns...

## FITS_rec.from_columns#if:fill {lead}
If fill is True we don't copy anything from the column arrays.  We're
just using them as a template, and returning a table filled with
zeros/blanks

## FITS_rec.from_columns#for:idx, column in enumerate(columns) {lead}
Otherwise we have to fill the recarray with data from the input
columns

## FITS_rec.from_columns#for:idx, column in enumerate(columns)/assign:arr {lead}
For each column in the ColDef object, determine the number of
rows in that column.  This will be either the number of rows in
the ndarray associated with the column, or the number of rows
given in the call to this function, which ever is smaller.  If
the input FILL argument is true, the number of rows is set to
zero so that no data is copied from the original input data.

## FITS_rec.from_columns#for:idx, column in enumerate(columns)/if:not n {lead}
TODO: At least *some* of this logic is mostly redundant with the
_convert_foo methods in this class; see if we can eliminate some
of that duplication.

## FITS_rec.from_columns#for:idx, column in enumerate(columns)/if:not n/continue {lead}
The input column had an empty array, so just use the fill
value

## FITS_rec.from_columns#for:idx, column in enumerate(columns)/if:isinstance(recformat, _FormatX)/if:inarr.shape[-1] == recformat.repeat {lead}
Data is a bit array

## FITS_rec.from_columns#for:idx, column in enumerate(columns)/if:isinstance(recformat, _FormatX)/elif:recformat[-2:] == FITS2NUMPY["L"] and inarr.dtype == bool {lead}
TODO: Find a better way of determining that the column is meant
to be FITS L formatted

## FITS_rec.from_columns#for:idx, column in enumerate(columns)/if:isinstance(recformat, _FormatX)/elif:recformat[-2:] == FITS2NUMPY["L"] and inarr.dtype == bool/assign:field[:] {lead}
column is boolean
The raw data field should be filled with either 'T' or 'F'
(not 0).  Use 'F' as a default

## FITS_rec.from_columns#for:idx, column in enumerate(columns)/if:isinstance(recformat, _FormatX)/elif:recformat[-2:] == FITS2NUMPY["L"] and inarr.dtype == bool/assign:converted {lead}
Also save the original boolean array in data._converted so
that it doesn't have to be re-converted

## FITS_rec.from_columns#for:idx, column in enumerate(columns)/if:isinstance(recformat, _FormatX)/elif:recformat[-2:] == FITS2NUMPY["L"] and inarr.dtype == bool/assign:inarr {lead}
TODO: Maybe this step isn't necessary at all if _scale_back
will handle it?

## FITS_rec.from_columns#for:idx, column in enumerate(columns)/if:isinstance(recformat, _FormatX)/elif:columns[idx]._physical_values and columns[idx]._pseudo_unsigned_ints/assign:bzero {lead}
Temporary hack...

## FITS_rec.from_columns#for:idx, column in enumerate(columns)/if:isinstance(recformat, _FormatX)/elif:columns[idx]._physical_values and columns[idx]._pseudo_unsigned_ints/if:n < nrows/assign:field[n:] {lead}
Pre-scale rows below the input data

## FITS_rec.from_columns#for:idx, column in enumerate(columns)/if:isinstance(recformat, _FormatX)/elif:isinstance(columns, _AsciiColDefs)/if:fitsformat._pseudo_logical {lead}
Regardless whether the format is character or numeric, if the
input array contains characters then it's already in the raw
format for ASCII tables

## FITS_rec.from_columns#for:idx, column in enumerate(columns)/if:isinstance(recformat, _FormatX)/elif:isinstance(columns, _AsciiColDefs)/if:fitsformat._pseudo_logical/assign:outarr {lead}
Hack to support converting from 8-bit T/F characters
Normally the column array is a chararray of 1 character
strings, but we need to view it as a normal ndarray of
8-bit ints to fill it with ASCII codes for 'T' and 'F'

## FITS_rec.from_columns#for:idx, column in enumerate(columns)/if:isinstance(recformat, _FormatX)/elif:isinstance(columns, _AsciiColDefs)/if:fitsformat._pseudo_logical/elif:arr.dtype.kind not in ("S", "U")/call:data._cache_field {lead}
Set up views of numeric columns with the appropriate
numeric dtype
Fill with the appropriate blanks for the column format

## FITS_rec.from_columns#for:idx, column in enumerate(columns)/if:inarr.shape != outarr.shape/if:outarr.ndim > 1 {lead}
This is a special case to handle input arrays with
non-trivial TDIMn.
By design each row of the outarray is 1-D, while each row of
the input array may be n-D

## FITS_rec.from_columns#for:idx, column in enumerate(columns)/if:inarr.shape != outarr.shape/if:outarr.ndim > 1/assign:inarr_rowsize {lead}
The normal case where the first dimension is the rows

## FITS_rec.from_columns#for:idx, column in enumerate(columns)/if:inarr.shape != outarr.shape/if:outarr.ndim > 1/else/assign:outarr[:n] {lead}
Special case for strings where the out array only has one
dimension (the second dimension is rolled up into the
strings

## FITS_rec.from_columns#for:idx in range(len(columns)) {lead}
Now replace the original column array references with the new
fields
This is required to prevent the issue reported in
https://github.com/spacetelescope/PyFITS/issues/99

## FITS_rec.__repr__#return {lead}
Force use of the normal ndarray repr (rather than the new
one added for recarray in Numpy 1.10) for backwards compat

## FITS_rec.__getattribute__#try {lead}
First, see if ndarray has this attr, and return it if so. Note that
this means a field with the same name as an ndarray attr cannot be
accessed by attribute, this is Numpy's default behavior.
We avoid using np.recarray.__getattribute__ here because after doing
this check it would access the columns without doing the conversions
that we need (with .field, see below).

## FITS_rec.__getattribute__#if:self._coldefs is not None and attr in self.columns.names {lead}
attr might still be a fieldname.  If we have column definitions,
we should access this via .field, as the data may have to be scaled.

## FITS_rec.__getattribute__#return {lead}
If not, just let the usual np.recarray override deal with it.

## FITS_rec.__getitem__#assign:out~1 {lead}
Have to view as a recarray then back as a FITS_rec, otherwise the
circular reference fix/hack in FITS_rec.field() won't preserve
the slice.

## FITS_rec.__getitem__#if:type(out) is not np.recarray/return {lead}
Oops, we got a single element rather than a view. In that case,
return a Record, which has no __getstate__ and is more efficient.

## FITS_rec.__getitem__#assign:out~2 {lead}
We got a view; change it back to our class, and add stuff

## FITS_rec.__getitem__#for:idx, name in enumerate(self._coldefs.names)/call:arrays.append {lead}

Store the new arrays for the _coldefs object


## FITS_rec.__getitem__#for:idx, name in enumerate(self._coldefs.names)/if:name in self._converted {lead}
Ensure that the sliced FITS_rec will view the same scaled
columns as the original; this is one of the few cases where
it is not necessary to use _cache_field()

## FITS_rec.copy {doc}

        The Numpy documentation lies; `numpy.ndarray.copy` is not equivalent to
        `numpy.copy`.  Differences include that it re-views the copied array as
        self's ndarray subclass, as though it were taking a slice; this means
        ``__array_finalize__`` is called and the copy shares all the array
        attributes (including ``._converted``!).  So we need to make a deep
        copy of all those attributes so that the two arrays truly do not share
        any data.
        

## FITS_rec.columns {doc}
A user-visible accessor for the coldefs.

## FITS_rec._coldefs~1#return {lead}
This used to be a normal internal attribute, but it was changed to a
property as a quick and transparent way to work around the reference
leak bug fixed in https://github.com/astropy/astropy/pull/4539

See the long comment in the Column.array property for more details
on this.  But in short, FITS_rec now has a ._col_weakrefs attribute
which is a WeakSet of weakrefs to each Column in _coldefs.

So whenever ._coldefs is set we also add each Column in the ColDefs
to the weakrefs set.  This is an easy way to find out if a Column has
any references to it external to the FITS_rec (i.e. a user assigned a
column to a variable).  If the column is still in _col_weakrefs then
there are other references to it external to this FITS_rec.  We use
that information in __del__ to save off copies of the array data
for those columns to their Column.array property before our memory
is freed.

## FITS_rec.__del__#try/except:(AttributeError, TypeError) {lead}
See issues #4690 and #4912

## FITS_rec.names {doc}
List of column names.

## FITS_rec.formats {doc}
List of column FITS formats.

## FITS_rec._raw_itemsize {doc}

        Returns the size of row items that would be written to the raw FITS
        file, taking into account the possibility of unicode columns being
        compactified.

        Currently for internal use only.
        

## FITS_rec._raw_itemsize#if:_has_unicode_fields(self)/else/return {lead}
Just return the normal itemsize

## FITS_rec.field {doc}

        A view of a `Column`'s data as an array.
        

## FITS_rec.field#assign:column {lead}
NOTE: The *column* index may not be the same as the field index in
the recarray, if the column is a phantom column

## FITS_rec.field#assign:base {lead}
If field's base is a FITS_rec, we can run into trouble because it
contains a reference to the ._coldefs object of the original data;
this can lead to a circular reference; see ticket #49

## FITS_rec.field#assign:field {lead}
base could still be a FITS_rec in some cases, so take care to
use rec.recarray.field to avoid a potential infinite
recursion

## FITS_rec.field#if:name not in self._converted/if:isinstance(recformat, _FormatP) and self._load_variable_length_data {lead}
TODO: If we're now passing the column to these subroutines, do we
really need to pass them the recformat?

## FITS_rec.field#if:name not in self._converted/if:isinstance(recformat, _FormatP) and self._load_variable_length_data/assign:converted {lead}
for P format

## FITS_rec.field#if:name not in self._converted/if:isinstance(recformat, _FormatP) and self._load_variable_length_data/else/assign:converted {lead}
Handle all other column data types which are fixed-width
fields

## FITS_rec.field#if:name not in self._converted/call:self._cache_field {lead}
Note: Never assign values directly into the self._converted dict;
always go through self._cache_field; this way self._converted is
only used to store arrays that are not already direct views of
our own data.

## FITS_rec._cache_field {doc}

        Do not store fields in _converted if one of its bases is self,
        or if it has a common base with self.

        This results in a reference cycle that cannot be broken since
        ndarrays do not participate in cyclic garbage collection.
        

## FITS_rec._update_column_attribute_changed {doc}

        Update how the data is formatted depending on changes to column
        attributes initiated by the user through the `Column` interface.

        Dispatches column attribute change notifications to individual methods
        for each attribute ``_update_column_<attr>``
        

## FITS_rec._update_column_attribute_changed#if:hasattr(self, method_name)/call:getattr(self, method_name) {lead}
Right now this is so we can be lazy and not implement updaters
for every attribute yet--some we may not need at all, TBD

## FITS_rec._update_column_name {doc}
Update the dtype field names when a column name is changed.

## FITS_rec._update_column_name#assign:dtype.names {lead}
Updating the names on the dtype should suffice

## FITS_rec._convert_x {doc}
Convert a raw table column to a bit array as specified by the
        FITS X format.
        

## FITS_rec._convert_p {doc}
Convert a raw table column of FITS P or Q format descriptors
        to a VLA column with the array data returned from the heap.
        

## FITS_rec._convert_p#for:idx in range(len(self))/if:recformat.dtype == "a"/else/if:column.dim and len(vla_shape) > 1/if:vla_shape[0] == 1 {lead}
The VLA is reshaped consistently with TDIM instructions

## FITS_rec._convert_p#for:idx in range(len(self))/if:recformat.dtype == "a"/else/assign:dummy[idx]~2 {lead}
Each array in the field may now require additional
scaling depending on the other scaling parameters
TODO: The same scaling parameters apply to every
array in the column so this is currently very slow; we
really only need to check once whether any scaling will
be necessary and skip this step if not
TODO: Test that this works for X format; I don't think
that it does--the recformat variable only applies to the P
format not the X format

## FITS_rec._convert_ascii {doc}

        Special handling for ASCII table columns to convert columns containing
        numeric types to actual numeric arrays from the string representation.
        

## FITS_rec._convert_ascii#assign:nullval {lead}
if the string = TNULL, return ASCIITNULL

## FITS_rec._convert_ascii#assign:dummy~1 {lead}
Before using .replace make sure that any trailing bytes in each
column are filled with spaces, and *not*, say, nulls; this causes
functions like replace to potentially leave gibberish bytes in the
array buffer.

## FITS_rec._convert_ascii#assign:dummy~3 {lead}
Convert all fields equal to the TNULL value (nullval) to empty fields.
TODO: These fields really should be converted to NaN or something else undefined.
Currently they are converted to empty fields, which are then set to zero.

## FITS_rec._convert_ascii#if:nullval != b"" {lead}
always replace empty fields, see https://github.com/astropy/astropy/pull/5394

## FITS_rec._convert_other {doc}
Perform conversions on any other fixed-width column data types.

        This may not perform any conversion at all if it's not necessary, in
        which case the original column array is returned.
        

## FITS_rec._convert_other#if:isinstance(recformat, _FormatX)/return {lead}
special handling for the X format

## FITS_rec._convert_other#if:not _str and isinstance(self._coldefs, _AsciiColDefs) {lead}
ASCII table, convert strings to numbers
TODO:
For now, check that these are ASCII columns by checking the coldefs
type; in the future all columns (for binary tables, ASCII tables, or
otherwise) should "know" what type they are already and how to handle
converting their data from FITS format to native format and vice
versa...

## FITS_rec._convert_other#if:dim {lead}
Test that the dimensions given in dim are sensible; otherwise
display a warning and ignore them

## FITS_rec._convert_other#if:dim/if:field.ndim > 1 {lead}
See if the dimensions already match, if not, make sure the
number items will fit in the specified dimensions

## FITS_rec._convert_other#if:dim/if:dim == actual_shape/assign:dim {lead}
The array already has the correct dimensions, so we
ignore dim and don't convert

## FITS_rec._convert_other#if:dim/if:dim == actual_shape/else/if:_str/elif:len(field.shape) == 1/assign:actual_nitems {lead}
No repeat count in TFORMn, equivalent to 1

## FITS_rec._convert_other#if:not column.ascii and column.format.p_format {lead}
further conversion for both ASCII and binary tables
For now we've made columns responsible for *knowing* whether their
data has been scaled, but we make the FITS_rec class responsible for
actually doing the scaling
TODO: This also needs to be fixed in the effort to make Columns
responsible for scaling their arrays to/from FITS native values

## FITS_rec._convert_other#if:not column.ascii and column.format.p_format/else/assign:format_code {lead}
TODO: Rather than having this if/else it might be nice if the
ColumnFormat class had an attribute guaranteed to give the format
of actual values in a column regardless of whether the true
format is something like P or Q

## FITS_rec._convert_other#if:_number and (_scale or _zero) and not column._physical_values/if:self._uint {lead}
This is to handle pseudo unsigned ints in table columns
TODO: For now this only really works correctly for binary tables
Should it work for ASCII tables as well?

## FITS_rec._convert_other#if:_number and (_scale or _zero) and not column._physical_values/if:_zero/if:self._uint and format_code == "K"/assign:test_overflow {lead}
There is a chance of overflow, so be careful

## FITS_rec._convert_other#if:_number and (_scale or _zero) and not column._physical_values/assign:column._physical_values {lead}
mark the column as scaled

## FITS_rec._convert_other#if:dim and not isinstance(recformat, _FormatP)/assign:nitems {lead}
Apply the new field item dimensions

## FITS_rec._get_heap_data {doc}

        Returns a pointer into the table's raw data to its heap (if present).

        This is returned as a numpy byte array.
        

## FITS_rec._get_raw_data {doc}

        Returns the base array of self that "raw data array" that is the
        array in the format that it was first read from a file before it was
        sliced or viewed as a different type in any way.

        This is determined by walking through the bases until finding one that
        has at least the same number of bytes as self, plus the heapsize.  This
        may be the immediate .base but is not always.  This is used primarily
        for variable-length array support which needs to be able to find the
        heap (the raw data *may* be larger than nbytes + heapsize if it
        contains a gap or padding).

        May return ``None`` if no array resembling the "raw data" according to
        the stated criteria can be found.
        

## FITS_rec._get_raw_data#while:hasattr(base, "base") and base.base is not None/if:hasattr(base, "_heapoffset") {lead}
Variable-length-arrays: should take into account the case of
empty arrays

## FITS_rec._get_raw_data#while:hasattr(base, "base") and base.base is not None/if:hasattr(base, "_heapoffset")/else {lead}
non variable-length-arrays

## FITS_rec._get_scale_factors {doc}
Get all the scaling flags and factors for one column.

## FITS_rec._get_scale_factors#assign:_str {lead}
TODO: Maybe this should be a method/property on Column?  Or maybe
it's not really needed at all...

## FITS_rec._get_scale_factors#if:not _scale {lead}
ensure bscale/bzero are numbers

## FITS_rec._get_scale_factors#assign:dim {lead}
column._dims gives a tuple, rather than column.dim which returns the
original string format code from the FITS header...

## FITS_rec._scale_back {doc}

        Update the parent array, using the (latest) scaled array.

        If ``update_heap_pointers`` is `False`, this will leave all the heap
        pointers in P/Q columns as they are verbatim--it only makes sense to do
        this if there is already data on the heap and it can be guaranteed that
        that data has not been modified, and there is not new data to add to
        the heap.  Currently this is only used as an optimization for
        CompImageHDU that does its own handling of the heap.
        

## FITS_rec._scale_back#assign:heapsize {lead}
Running total for the new heap size

## FITS_rec._scale_back#for:indx, name in enumerate(self.dtype.names)/if:isinstance(recformat, _FormatP) {lead}
add the location offset of the heap area for each
variable length column

## FITS_rec._scale_back#for:indx, name in enumerate(self.dtype.names)/if:isinstance(recformat, _FormatP)/assign:dtype {lead}
Irritatingly, this can return a different dtype than just
doing np.dtype(recformat.dtype); but this returns the results
that we want.  For example if recformat.dtype is 'a' we want
an array of characters.

## FITS_rec._scale_back#for:indx, name in enumerate(self.dtype.names)/if:isinstance(recformat, _FormatP)/if:update_heap_pointers and name in self._converted/assign:raw_field[:] {lead}
The VLA has potentially been updated, so we need to
update the array descriptors

## FITS_rec._scale_back#for:indx, name in enumerate(self.dtype.names)/if:isinstance(recformat, _FormatP)/if:update_heap_pointers and name in self._converted/assign:raw_field[:] {trail}
reset

## FITS_rec._scale_back#for:indx, name in enumerate(self.dtype.names)/if:isinstance(recformat, _FormatP)/if:heapsize >= 2**31 {lead}
Even if this VLA has not been read or updated, we need to
include the size of its constituent arrays in the heap size
total

## FITS_rec._scale_back#for:indx, name in enumerate(self.dtype.names)/if:_number or _str {lead}
conversion for both ASCII and binary tables

## FITS_rec._scale_back#for:indx, name in enumerate(self.dtype.names)/if:_number or _str/if:_number and (_scale or _zero) and column._physical_values/assign:column._physical_values {lead}
This will set the raw values in the recarray back to
their non-physical storage values, so the column should
be mark is not scaled

## FITS_rec._scale_back#for:indx, name in enumerate(self.dtype.names)/if:_number or _str/if:isinstance(self._coldefs, _AsciiColDefs) {lead}
ASCII table, convert numbers to strings

## FITS_rec._scale_back#for:indx, name in enumerate(self.dtype.names)/if:_number or _str/if:isinstance(self._coldefs, _AsciiColDefs)/elif:isinstance(raw_field, chararray.chararray) {lead}
binary table string column

## FITS_rec._scale_back#for:indx, name in enumerate(self.dtype.names)/if:_number or _str/if:isinstance(self._coldefs, _AsciiColDefs)/else {lead}
all other binary table columns

## FITS_rec._scale_back#for:indx, name in enumerate(self.dtype.names)/if:_number or _str/if:isinstance(self._coldefs, _AsciiColDefs)/else/if:raw_field.shape == dummy.shape/else/assign:raw_field[:] {lead}
Reshaping the data is necessary in cases where the
TDIMn keyword was used to shape a column's entries
into arrays

## FITS_rec._scale_back#for:indx, name in enumerate(self.dtype.names)/if:_number or _str/elif:_bool and name in self._converted {lead}
ASCII table does not have Boolean type

## FITS_rec._scale_back#assign:self._heapsize {lead}
Store the updated heapsize

## FITS_rec._scale_back_strings#param:self {post}
There are a few possibilities this has to be able to handle properly
The input_field, which comes from the _converted column is of dtype
'Un' so that elements read out of the array are normal str
objects (i.e. unicode strings)

At the other end the *output_field* may also be of type 'S' or of
type 'U'.  It will *usually* be of type 'S' because when reading
an existing FITS table the raw data is just ASCII strings, and
represented in Numpy as an S array.  However, when a user creates
a new table from scratch, they *might* pass in a column containing
unicode strings (dtype 'U').  Therefore the output_field of the
raw array is actually a unicode array.  But we still want to make
sure the data is encodable as ASCII.  Later when we write out the
array we use, in the dtype 'U' case, a different write routine
that writes row by row and encodes any 'U' columns to ASCII.

## FITS_rec._scale_back_strings#if:input_field.dtype.kind == "U" and output_field.dtype.kind == "S" {lead}
If the output_field is non-ASCII we will worry about ASCII encoding
later when writing; otherwise we can do it right here

## FITS_rec._scale_back_strings#if:input_field.dtype.kind == "U" and output_field.dtype.kind == "S"/else/assign:input_field {lead}
Otherwise go ahead and do a direct copy into--if both are type
'U' we'll handle encoding later

## FITS_rec._scale_back_strings#call:_rstrip_inplace {lead}
Ensure that blanks at the end of each string are
converted to nulls instead of spaces, see Trac #15
and #111

## FITS_rec._scale_back_ascii {doc}

        Convert internal array values back to ASCII table representation.

        The ``input_field`` is the internal representation of the values, and
        the ``output_field`` is the character array representing the ASCII
        output that will be written.
        

## FITS_rec._scale_back_ascii#assign:end {lead}
The the index of the "end" column of the record, beyond
which we can't write

## FITS_rec._scale_back_ascii#if:"A" in format {lead}
TODO: It would be nice if these string column formatting
details were left to a specialized class, as is the case
with FormatX and FormatP

## FITS_rec._scale_back_ascii#assign:trailing_decimal {lead}
Even if the format precision is 0, we should output a decimal point
as long as there is space to do so--not including a decimal point in
a float value is discouraged by the FITS Standard

## FITS_rec._scale_back_ascii#for:jdx, value in enumerate(input_field) {lead}
not using numarray.strings's num2char because the
result is not allowed to expand (as C/Python does).

## FITS_rec._scale_back_ascii#for:jdx, value in enumerate(input_field)/if:trailing_decimal and value[0] == " "/assign:value {lead}
We have some extra space in the field for the trailing
decimal point

## FITS_rec._scale_back_ascii#if:"D" in format {lead}
Replace exponent separator in floating point numbers

## FITS_rec.tolist#param:self {post}
Override .tolist to take care of special case of VLF

## _get_recarray_field {doc}

    Compatibility function for using the recarray base class's field method.
    This incorporates the legacy functionality of returning string arrays as
    Numeric-style chararray objects.
    

## _get_recarray_field#assign:field {lead}
Numpy >= 1.10.dev recarray no longer returns chararrays for strings
This is currently needed for backwards-compatibility and for
automatic truncation of trailing whitespace

## _ascii_encode {doc}

    Takes a unicode array and fills the output string array with the ASCII
    encodings (if possible) of the elements of the input array.  The two arrays
    must be the same size (though not necessarily the same shape).

    This is like an inplace version of `np.char.encode` though simpler since
    it's only limited to ASCII, and hence the size of each character is
    guaranteed to be 1 byte.

    If any strings are non-ASCII an UnicodeArrayEncodeError is raised--this is
    just a `UnicodeEncodeError` with an additional attribute for the index of
    the item that couldn't be encoded.
    

## _has_unicode_fields {doc}

    Returns True if any fields in a structured array have Unicode dtype.
    
