---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see PYFITS.rst

## FITS2NUMPY {lead}
mapping from TFORM data type to numpy data type (code)
L: Logical (Boolean)
B: Unsigned Byte
I: 16-bit Integer
J: 32-bit Integer
K: 64-bit Integer
E: Single-precision Floating Point
D: Double-precision Floating Point
C: Single-precision Complex
M: Double-precision Complex
A: Character

## NUMPY2FITS {lead}
the inverse dictionary of the above

## <module>#assign:NUMPY2FITS["b1"] {lead}
Normally booleans are represented as ints in Astropy, but if passed in a numpy
boolean array, that should be supported

## <module>#assign:NUMPY2FITS["u2"] {lead}
Add unsigned types, which will be stored as signed ints with a TZERO card.

## <module>#assign:NUMPY2FITS["f2"] {lead}
Add half precision floating point numbers which will be up-converted to
single precision.

## FORMATORDER {lead}
This is the order in which values are converted to FITS types
Note that only double precision floating point/complex are supported

## FITSUPCONVERTERS {lead}
Convert single precision floating point/complex to double precision.

## ASCII2NUMPY {lead}
mapping from ASCII table TFORM data type to numpy data type
A: Character
I: Integer (32-bit)
J: Integer (64-bit; non-standard)
F: Float (64-bit; fixed decimal notation)
E: Float (64-bit; exponential notation)
D: Float (64-bit; exponential notation, always 64-bit by convention)

## ASCII2STR {lead}
Maps FITS ASCII column format codes to the appropriate Python string
formatting codes for that type.

## ASCII_DEFAULT_WIDTHS {lead}
For each ASCII table format code, provides a default width (and decimal
precision) for when one isn't given explicitly in the column format

## TDISP_RE_DICT {lead}
TDISPn for both ASCII and Binary tables

## TDISP_FMT_DICT {lead}
mapping from TDISP format to python format
A: Character
L: Logical (Boolean)
I: 16-bit Integer
   Can't predefine zero padding and space padding before hand without
   knowing the value being formatted, so grabbing precision and using that
   to zero pad, ignoring width. Same with B, O, and Z
B: Binary Integer
O: Octal Integer
Z: Hexadecimal Integer
F: Float (64-bit; fixed decimal notation)
EN: Float (engineering fortran format, exponential multiple of thee
ES: Float (scientific, same as EN but non-zero leading digit
E: Float, exponential notation
   Can't get exponential restriction to work without knowing value
   before hand, so just using width and precision, same with D, G, EN, and
   ES formats
D: Double-precision Floating Point with exponential
   (E but for double precision)
G: Double-precision Floating Point, may or may not show exponent

## KEYWORD_NAMES {lead}
tuple of column/field definition common names and keyword names, make
sure to preserve the one-to-one correspondence when updating the list(s).
Use lists, instead of dictionaries so the names can be displayed in a
preferred order.

## TFORMAT_RE {lead~1}
TODO: Define a list of default comments to associate with each table keyword

## TFORMAT_RE {lead~2}
TFORMn regular expression

## TFORMAT_ASCII_RE {lead}
TFORMn for ASCII tables; two different versions depending on whether
the format is floating-point or not; allows empty values for width
in which case defaults are used

## TDEF_RE {lead}
table definition keyword regular expression

## TDIM_RE {lead}
table dimension keyword regular expression (fairly flexible with whitespace)

## ASCIITNULL {lead}
value for ASCII table cell with value = TNULL
this can be reset by user.

## DEFAULT_ASCII_TNULL {lead}
The default placeholder to use for NULL values in ASCII tables when
converting from binary to ASCII tables

## Delayed {doc}
Delayed file-reading data.

## Delayed.__getitem__#return {lead}
This forces the data for the HDU to be read, which will replace
the corresponding Delayed objects in the Tables Columns to be
transformed into ndarrays.  It will also return the value of the
requested data element.

## _BaseColumnFormat {doc}

    Base class for binary table column formats (just called _ColumnFormat)
    and ASCII table column formats (_AsciiColumnFormat).
    

## _BaseColumnFormat.dtype {doc}

        The Numpy dtype object created from the format's associated recformat.
        

## _BaseColumnFormat.from_column_format {doc}
Creates a column format object from another column format object
        regardless of their type.

        That is, this can convert a _ColumnFormat to an _AsciiColumnFormat
        or vice versa at least in cases where a direct translation is possible.
        

## _ColumnFormat {doc}

    Represents a FITS binary table column format.

    This is an enhancement over using a normal string for the format, since the
    repeat count, format code, and option are available as separate attributes,
    and smart comparison is used.  For example 1J == J.
    

## _ColumnFormat.__new__#if:self.format in ("P", "Q")/if:self.format == "P" {lead}
TODO: There should be a generic factory that returns either
_FormatP or _FormatQ as appropriate for a given TFORMn

## _ColumnFormat.p_format {lead}
Format of variable length arrays

## _ColumnFormat.from_recformat {doc}
Creates a column format from a Numpy record dtype format.

## _ColumnFormat.recformat {doc}
Returns the equivalent Numpy record format string.

## _ColumnFormat.canonical {doc}

        Returns a 'canonical' string representation of this format.

        This is in the proper form of rTa where T is the single character data
        type code, a is the optional part, and r is the repeat.  If repeat == 1
        (the default) it is left out of this representation.
        

## _AsciiColumnFormat {doc}
Similar to _ColumnFormat but specifically for columns in ASCII tables.

    The formats of ASCII table columns and binary table columns are inherently
    incompatible in FITS.  They don't support the same ranges and types of
    values, and even reuse format codes in subtly different ways.  For example
    the format code 'Iw' in ASCII columns refers to any integer whose string
    representation is at most w characters wide, so 'I' can represent
    effectively any integer that will fit in a FITS columns.  Whereas for
    binary tables 'I' very explicitly refers to a 16-bit signed integer.

    Conversions between the two column formats can be performed using the
    ``to/from_binary`` methods on this class, or the ``to/from_ascii``
    methods on the `_ColumnFormat` class.  But again, not all conversions are
    possible and may result in a `ValueError`.
    

## _AsciiColumnFormat.__new__#if:format == self.format {lead}
If no width has been specified, set the dtype here to default as well

## _AsciiColumnFormat._pseudo_logical {lead}
This is to support handling logical (boolean) data from binary tables
in an ASCII table

## _AsciiColumnFormat.from_column_format#if:format.format == "L" {lead}
Hack

## _AsciiColumnFormat.from_recformat {doc}
Creates a column format from a Numpy record dtype format.

## _AsciiColumnFormat.recformat {doc}
Returns the equivalent Numpy record format string.

## _AsciiColumnFormat.canonical {doc}

        Returns a 'canonical' string representation of this format.

        This is in the proper form of Tw.d where T is the single character data
        type code, w is the width in characters for this field, and d is the
        number of digits after the decimal place (for format codes 'E', 'F',
        and 'D' only).
        

## _FormatX {doc}
For X format in binary tables.

## _FormatX.__new__#assign:obj {lead}
use an array, even if it is only ONE u1 (i.e. use tuple always)

## _FormatP {lead}
TODO: Table column formats need to be verified upon first reading the file;
as it is, an invalid P format will raise a VerifyError from some deep,
unexpected place

## _FormatP {doc}
For P format in variable length table.

## _FormatP._format_re_template {lead}
As far as I can tell from my reading of the FITS standard, a type code is
*required* for P and Q formats; there is no default

## _FormatQ {doc}
Carries type description of the Q format for variable length arrays.

    The Q format is like the P format but uses 64-bit integers in the array
    descriptors, allowing for heaps stored beyond 2GB into a file.
    

## ColumnAttribute {doc}

    Descriptor for attributes of `Column` that are associated with keywords
    in the FITS header and describe properties of the column as specified in
    the FITS standard.

    Each `ColumnAttribute` may have a ``validator`` method defined on it.
    This validates values set on this attribute to ensure that they meet the
    FITS standard.  Invalid values will raise a warning and will not be used in
    formatting the column.  The validator should take two arguments--the
    `Column` it is being assigned to, and the new value for the attribute, and
    it must raise an `AssertionError` if the value is invalid.

    The `ColumnAttribute` itself is a decorator that can be used to define the
    ``validator`` for each column attribute.  For example::

        @ColumnAttribute('TTYPE')
        def name(col, name):
            if not isinstance(name, str):
                raise AssertionError

    The actual object returned by this decorator is the `ColumnAttribute`
    instance though, not the ``name`` function.  As such ``name`` is not a
    method of the class it is defined in.

    The setter for `ColumnAttribute` also updates the header of any table
    HDU this column is attached to in order to reflect the change.  The
    ``validator`` should ensure that the value is valid for inclusion in a FITS
    header.
    

## ColumnAttribute._attr {lead}
The name of the attribute associated with this keyword is currently
determined from the KEYWORD_NAMES/ATTRIBUTES lists.  This could be
make more flexible in the future, for example, to support custom
column attributes.

## ColumnAttribute.__call__ {doc}

        Set the validator for this column attribute.

        Returns ``self`` so that this can be used as a decorator, as described
        in the docs for this class.
        

## Column {doc}

    Class which contains the definition of one column, e.g.  ``ttype``,
    ``tform``, etc. and the array containing values for the column.
    

## Column.__init__ {doc}

        Construct a `Column` by specifying attributes.  All attributes
        except ``format`` can be optional; see :ref:`astropy:column_creation`
        and :ref:`astropy:creating_ascii_table` for more information regarding
        ``TFORM`` keyword.

        Parameters
        ----------
        name : str, optional
            column name, corresponding to ``TTYPE`` keyword

        format : str
            column format, corresponding to ``TFORM`` keyword

        unit : str, optional
            column unit, corresponding to ``TUNIT`` keyword

        null : str, optional
            null value, corresponding to ``TNULL`` keyword

        bscale : int-like, optional
            bscale value, corresponding to ``TSCAL`` keyword

        bzero : int-like, optional
            bzero value, corresponding to ``TZERO`` keyword

        disp : str, optional
            display format, corresponding to ``TDISP`` keyword

        start : int, optional
            column starting position (ASCII table only), corresponding
            to ``TBCOL`` keyword

        dim : str, optional
            column dimension corresponding to ``TDIM`` keyword

        array : iterable, optional
            a `list`, `numpy.ndarray` (or other iterable that can be used to
            initialize an ndarray) providing initial data for this column.
            The array will be automatically converted, if possible, to the data
            format of the column.  In the case were non-trivial ``bscale``
            and/or ``bzero`` arguments are given, the values in the array must
            be the *physical* values--that is, the values of column as if the
            scaling has already been applied (the array stored on the column
            object will then be converted back to its storage values).

        ascii : bool, optional
            set `True` if this describes a column for an ASCII table; this
            may be required to disambiguate the column format

        coord_type : str, optional
            coordinate/axis type corresponding to ``TCTYP`` keyword

        coord_unit : str, optional
            coordinate/axis unit corresponding to ``TCUNI`` keyword

        coord_ref_point : int-like, optional
            pixel coordinate of the reference point corresponding to ``TCRPX``
            keyword

        coord_ref_value : int-like, optional
            coordinate value at reference point corresponding to ``TCRVL``
            keyword

        coord_inc : int-like, optional
            coordinate increment at reference point corresponding to ``TCDLT``
            keyword

        time_ref_pos : str, optional
            reference position for a time coordinate column corresponding to
            ``TRPOS`` keyword
        

## Column.__init__#assign:kwargs {lead}
any of the input argument (except array) can be a Card or just
a number/string

## Column.__init__#for:attr in KEYWORD_ATTRIBUTES~1/assign:value {trail}
get the argument's value

## Column.__init__#assign:recformat {lead}
TODO: Try to eliminate the following two special cases
for recformat and dim:
This is not actually stored as an attribute on columns for some
reason

## Column._dims {lead}
The 'dim' keyword's original value is stored in self.dim, while
*only* the tuple form is stored in self._dims.

## Column._pseudo_unsigned_ints {lead}
Awful hack to use for now to keep track of whether the column holds
pseudo-unsigned int data

## Column.__init__#if:not isinstance(array, (np.ndarray, chararray.chararray, Delayed)) {lead}
if the column data is not ndarray, make it to be one, i.e.
input arrays can be just list or tuple, not required to be ndarray
does not include Object array because there is no guarantee
the elements in the object array are consistent.

## Column.__init__#if:not isinstance(array, (np.ndarray, chararray.chararray, Delayed))/try {trail}
try to convert to a ndarray first

## Column.__init__#if:not isinstance(array, (np.ndarray, chararray.chararray, Delayed))/try/except:Exception/try {trail}
then try to convert it to a strings array

## Column.__init__#if:not isinstance(array, (np.ndarray, chararray.chararray, Delayed))/try/except:Exception/try/except:ValueError/if:isinstance(recformat, _FormatP) {lead}
then try variable length array
Note: This includes _FormatQ by inheritance

## Column.__init__#if:isinstance(array, np.ndarray) {lead}
We have required (through documentation) that arrays passed in to
this constructor are already in their physical values, so we make
note of that here

## Column.__eq__ {doc}

        Two columns are equal if their name and format are the same.  Other
        attributes aren't taken into account at this time.
        

## Column.__eq__#assign:a {lead}
According to the FITS standard column names must be case-insensitive

## Column.__hash__ {doc}

        Like __eq__, the hash of a column should be based on the unique column
        name and format, and be case-insensitive with respect to the column
        name.
        

## Column.array~1 {doc}

        The Numpy `~numpy.ndarray` associated with this `Column`.

        If the column was instantiated with an array passed to the ``array``
        argument, this will return that array.  However, if the column is
        later added to a table, such as via `BinTableHDU.from_columns` as
        is typically the case, this attribute will be updated to reference
        the associated field in the table, which may no longer be the same
        array.
        

## Column.array~1#param:self {post}
Ideally the .array attribute never would have existed in the first
place, or would have been internal-only.  This is a legacy of the
older design from Astropy that needs to have continued support, for
now.

## Column.array~1#if:"array" in self.__dict__ {lead~1}
One of the main problems with this design was that it created a
reference cycle.  When the .array attribute was updated after
creating a FITS_rec from the column (as explained in the docstring) a
reference cycle was created.  This is because the code in BinTableHDU
(and a few other places) does essentially the following:

data._coldefs = columns  # The ColDefs object holding this Column
for col in columns:
    col.array = data.field(col.name)

This way each columns .array attribute now points to the field in the
table data.  It's actually a pretty confusing interface (since it
replaces the array originally pointed to by .array), but it's the way
things have been for a long, long time.

However, this results, in *many* cases, in a reference cycle.
Because the array returned by data.field(col.name), while sometimes
an array that owns its own data, is usually like a slice of the
original data.  It has the original FITS_rec as the array .base.
This results in the following reference cycle (for the n-th column):

   data -> data._coldefs -> data._coldefs[n] ->
    data._coldefs[n].array -> data._coldefs[n].array.base -> data

Because ndarray objects do not handled by Python's garbage collector
the reference cycle cannot be broken.  Therefore the FITS_rec's
refcount never goes to zero, its __del__ is never called, and its
memory is never freed.  This didn't occur in *all* cases, but it did
occur in many cases.

To get around this, Column.array is no longer a simple attribute
like it was previously.  Now each Column has a ._parent_fits_rec
attribute which is a weakref to a FITS_rec object.  Code that
previously assigned each col.array to field in a FITS_rec (as in
the example a few paragraphs above) is still used, however now
array.setter checks if a reference cycle will be created.  And if
so, instead of saving directly to the Column's __dict__, it creates
the ._prent_fits_rec weakref, and all lookups of the column's .array
go through that instead.

This alone does not fully solve the problem.  Because
_parent_fits_rec is a weakref, if the user ever holds a reference to
the Column, but deletes all references to the underlying FITS_rec,
the .array attribute would suddenly start returning None instead of
the array data.  This problem is resolved on FITS_rec's end.  See the
note in the FITS_rec._coldefs property for the rest of the story.

## Column.array~1#if:"array" in self.__dict__ {lead~2}
If the Columns's array is not a reference to an existing FITS_rec,
then it is just stored in self.__dict__; otherwise check the
_parent_fits_rec reference if it 's still available.

## Column.array~2#assign:base {lead}
The following looks over the bases of the given array to check if it
has a ._coldefs attribute (i.e. is a FITS_rec) and that that _coldefs
contains this Column itself, and would create a reference cycle if we
stored the array directly in self.__dict__.
In this case it instead sets up the _parent_fits_rec weakref to the
underlying FITS_rec, so that array.getter can return arrays through
self._parent_fits_rec().field(self.name), rather than storing a
hard reference to the field like it used to.

## Column.array~2#while:True/if:hasattr(base, "_coldefs") and isinstance(base._coldefs, ColDefs)/for:col in base._coldefs/if:col is self and self._parent_fits_rec is None/if:"array" in self.__dict__ {lead}
Just in case the user already set .array to their own
array.

## Column.name#if:name is None/return {lead}
Allow None to indicate deleting the name, or to just indicate an
unspecified name (when creating a new Column).

## Column.name#if:isinstance(name, str) and not TTYPE_RE.match(name) {lead}
Check that the name meets the recommended standard--other column
names are *allowed*, but will be discouraged

## Column.name#if:not isinstance(name, str) or len(str(Card("TTYPE", name))) != CARD_LENGTH {lead}
This ensures that the new name can fit into a single FITS card
without any special extension like CONTINUE cards or the like.

## Column.ascii {doc}
Whether this `Column` represents a column in an ASCII table.

## Column.copy {doc}

        Return a copy of this `Column`.
        

## Column.copy#assign:tmp/arg:format {trail}
just use a throw-away format

## Column._convert_format {doc}
The format argument to this class's initializer may come in many
        forms.  This uses the given column format class ``cls`` to convert
        to a format of that type.

        TODO: There should be an abc base class for column format classes
        

## Column._convert_format#if:isinstance(format, _BaseColumnFormat) {lead}
Short circuit in case we're already a _BaseColumnFormat--there is at
least one case in which this can happen

## Column._convert_format#if:format in NUMPY2FITS/with:suppress(VerifyError)/assign:recformat {lead}
legit recarray format?

## Column._convert_format#try/assign:format {lead}
legit FITS format?

## Column._verify_keywords {doc}

        Given the keyword arguments used to initialize a Column, specifically
        those that typically read from a FITS header (so excluding array),
        verify that each keyword has a valid value.

        Returns a 2-tuple of dicts.  The first maps valid keywords to their
        values.  The second maps invalid keywords to a 2-tuple of their value,
        and a message explaining why they were found invalid.
        

## Column._verify_keywords#for:k, v in [ ("name", name), ("unit", unit), ("bscale", bscale), ("bzero", bzero), ] {lead}
Currently we don't have any validation for name, unit, bscale, or
bzero so include those by default
TODO: Add validation for these keywords, obviously

## Column._verify_keywords#if:null is not None and null != "" {lead}
Validate null option
Note: Enough code exists that thinks empty strings are sensible
inputs for these options that we need to treat '' as None

## Column._verify_keywords#if:null is not None and null != ""/if:isinstance(format, _AsciiColumnFormat)/else/if:not _is_int(null)/assign:msg {lead}
Make this an exception instead of a warning, since any
non-int value is meaningless

## Column._verify_keywords#if:null is not None and null != ""/if:isinstance(format, _AsciiColumnFormat)/else/if:not _is_int(null)/elif:not ( format.format in tnull_formats or ( format.format in ("P", "Q") and format.p_format in tnull_formats ) )/assign:msg {lead}
TODO: We should also check that TNULLn's integer value
is in the range allowed by the column's format

## Column._verify_keywords#if:disp is not None and disp != "" {lead}
Validate the disp option
TODO: Add full parsing and validation of TDISPn keywords

## Column._verify_keywords#if:disp is not None and disp != ""/if:not isinstance(disp, str)/elif:isinstance(format, _AsciiColumnFormat) and disp[0].upper() == "L"/assign:msg {lead}
disp is at least one character long and has the 'L' format
which is not recognized for ASCII tables

## Column._verify_keywords#if:start is not None and start != "" {lead}
Validate the start option

## Column._verify_keywords#if:start is not None and start != ""/if:not isinstance(format, _AsciiColumnFormat)/assign:msg {lead}
The 'start' option only applies to ASCII columns

## Column._verify_keywords#if:dim is not None and dim != "" {lead}
Process TDIMn options
ASCII table columns can't have a TDIMn keyword associated with it;
for now we just issue a warning and ignore it.
TODO: This should be checked by the FITS verification code

## Column._verify_keywords#if:dim is not None and dim != ""/if:isinstance(format, _AsciiColumnFormat) {lead}
NOTE: If valid, the dim keyword's value in the the valid dict is
a tuple, not the original string; if invalid just the original
string is returned

## Column._verify_keywords#if:dim is not None and dim != ""/if:dims_tuple/if:isinstance(recformat, _FormatP)/assign:msg {lead}
TDIMs have different meaning for VLA format,
no warning should be thrown

## Column._determine_formats {doc}

        Given a format string and whether or not the Column is for an
        ASCII table (ascii=None means unspecified, but lean toward binary table
        where ambiguous) create an appropriate _BaseColumnFormat instance for
        the column's format, and determine the appropriate recarray format.

        The values of the start and dim keyword arguments are also useful, as
        the former is only valid for ASCII tables and the latter only for
        BINARY tables.
        

## Column._determine_formats#if:isinstance(format, np.dtype) {lead}
If the given format string is unambiguously a Numpy dtype or one of
the Numpy record format type specifiers supported by Astropy then that
should take priority--otherwise assume it is a FITS format

## Column._determine_formats#if:ascii is None and not isinstance(format, _BaseColumnFormat) {lead}
check format

## Column._determine_formats#if:ascii is None and not isinstance(format, _BaseColumnFormat)/assign:format, recformat {lead}
We're just give a string which could be either a Numpy format
code, or a format for a binary column array *or* a format for an
ASCII column array--there may be many ambiguities here.  Try our
best to guess what the user intended.

## Column._determine_formats#if:ascii is None and not isinstance(format, _BaseColumnFormat)/else/assign:recformat {lead}
The format is already acceptable and unambiguous

## Column._guess_format#if:start and dim/raise:ValueError {lead}
This is impossible; this can't be a valid FITS column

## Column._guess_format#if:start and dim/elif:start/assign:guess_format {lead}
Only ASCII table columns can have a 'start' option

## Column._guess_format#if:start and dim/elif:dim/assign:guess_format {lead}
Only binary tables can have a dim option

## Column._guess_format#if:start and dim/else/with:suppress(VerifyError) {lead}
If the format is *technically* a valid binary column format
(i.e. it has a valid format code followed by arbitrary
"optional" codes), but it is also strictly a valid ASCII
table format, then assume an ASCII table column was being
requested (the more likely case, after all).

## Column._guess_format#if:start and dim/else/assign:guess_format {lead}
A safe guess which reflects the existing behavior of previous
Astropy versions

## Column._guess_format#try/except:VerifyError/assign:guess_format {lead}
For whatever reason our guess was wrong (for example if we got
just 'F' that's not a valid binary format, but it an ASCII format
code albeit with the width/precision omitted

## Column._guess_format#try/except:VerifyError/assign:format, recformat {lead}
If this fails too we're out of options--it is truly an invalid
format, or at least not supported

## Column._convert_to_valid_data_type#if:isinstance(array, Delayed) {lead}
Convert the format to a type we understand

## Column._convert_to_valid_data_type#if:isinstance(array, Delayed)/else/if:"P" in format or "Q" in format/elif:"A" in format/if:array.dtype.char in "SU"/if:dims/assign:fsize {lead}
The 'last' dimension (first in the order given
in the TDIMn keyword itself) is the number of
characters in each string

## Column._convert_to_valid_data_type#if:isinstance(array, Delayed)/else/if:"P" in format or "Q" in format/elif:"L" in format/if:array.dtype == np.dtype("bool") {lead}
boolean needs to be scaled back to storage values ('T', 'F')

## Column._convert_to_valid_data_type#if:isinstance(array, Delayed)/else/if:"P" in format or "Q" in format/else/assign:numpy_format {lead}
Preserve byte order of the original array for now; see #77

## Column._convert_to_valid_data_type#if:isinstance(array, Delayed)/else/if:"P" in format or "Q" in format/else/assign:bzeros {lead}
Handle arrays passed in as unsigned ints as pseudo-unsigned
int arrays; blatantly tacked in here for now--we need columns
to have explicit knowledge of whether they treated as
pseudo-unsigned

## Column._convert_to_valid_data_type#if:isinstance(array, Delayed)/else/if:"P" in format or "Q" in format/else/if:array.dtype.kind == "u" and array.dtype.itemsize in bzeros and self.bscale in (1, None, "") and self.bzero == bzeros[array.dtype.itemsize]/assign:numpy_format {lead}
Basically the array is uint, has scale == 1.0, and the
bzero is the appropriate value for a pseudo-unsigned
integer of the input dtype, then go ahead and assume that
uint is assumed

## Column._convert_to_valid_data_type#if:isinstance(array, Delayed)/else/if:"P" in format or "Q" in format/else/assign:dtype {lead}
The .base here means we're dropping the shape information,
which is only used to format recarray fields, and is not
useful for converting input arrays to the correct data type

## ColDefs {doc}

    Column definitions class.

    It has attributes corresponding to the `Column` attributes
    (e.g. `ColDefs` has the attribute ``names`` while `Column`
    has ``name``). Each attribute in `ColDefs` is a list of
    corresponding attribute values from all `Column` objects.
    

## ColDefs.__new__#if:ascii {trail}
force ASCII if this has been explicitly requested

## ColDefs.__init__ {doc}

        Parameters
        ----------
        input : sequence of `Column` or `ColDefs` or ndarray or `~numpy.recarray`
            An existing table HDU, an existing `ColDefs`, or any multi-field
            Numpy array or `numpy.recarray`.

        ascii : bool
            Use True to ensure that ASCII table columns are used.

        

## ColDefs.__init__#if:isinstance(input, ColDefs)/elif:isinstance(input, FITS_rec) and hasattr(input, "_coldefs") and input._coldefs/call:self._init_from_coldefs {lead}
If given a FITS_rec object we can directly copy its columns, but
only if its columns have already been defined, otherwise this
will loop back in on itself and blow up

## ColDefs.__init__#if:isinstance(input, ColDefs)/elif:isinstance(input, np.ndarray) and input.dtype.fields is not None/call:self._init_from_array {lead}
Construct columns from the fields of a record array

## ColDefs.__init__#if:isinstance(input, ColDefs)/elif:isiterable(input)/call:self._init_from_sequence {lead}
if the input is a list of Columns

## ColDefs.__init__#if:isinstance(input, ColDefs)/elif:isinstance(input, _TableBaseHDU)/call:self._init_from_table {lead}
Construct columns from fields in an HDU header

## ColDefs.__init__#for:col in self.columns {lead}
Listen for changes on all columns

## ColDefs._init_from_coldefs {doc}
Initialize from an existing ColDefs object (just copy the
        columns and convert their formats if necessary).
        

## ColDefs._init_from_array#for:idx in range(len(array.dtype))/assign:dim {lead}
Determine the appropriate dimensions for items in the column

## ColDefs._init_from_array#for:idx in range(len(array.dtype))/if:dim and (len(dim) > 0 or "A" in format)/if:"A" in format/assign:dimel {lead}
should take into account multidimensional items in the column

## ColDefs._init_from_array#for:idx in range(len(array.dtype))/if:dim and (len(dim) > 0 or "A" in format)/if:"A" in format/assign:dim {lead}
n x m string arrays must include the max string
length in their dimensions (e.g. l x n x m)

## ColDefs._init_from_array#for:idx in range(len(array.dtype))/assign:bzero {lead}
Check for unsigned ints.

## ColDefs._init_from_table#assign:col_keywords {lead}
go through header keywords to pick out column definition keywords
definition dictionaries for each field

## ColDefs._init_from_table#for:keyword in hdr/try/except:Exception/continue {trail}
skip if there is no match

## ColDefs._init_from_table#for:keyword in hdr/if:label in KEYWORD_NAMES/if:0 < col <= nfields/if:attr == "format"/assign:value {lead}
Go ahead and convert the format value to the
appropriate ColumnFormat container now

## ColDefs._init_from_table#for:idx, kwargs in enumerate(col_keywords) {lead}
Verify the column keywords and display any warnings if necessary;
we only want to pass on the valid keywords

## ColDefs._init_from_table#for:idx, kwargs in enumerate(col_keywords)/del:valid_kwargs["recformat"] {lead}
Special cases for recformat and dim
TODO: Try to eliminate the need for these special cases

## ColDefs._init_from_table#for:col in range(nfields) {lead}
data reading will be delayed

## ColDefs._init_from_table#assign:self.columns {lead}
now build the columns

## ColDefs._init_from_table#call:self._add_listener {lead}
Add the table HDU is a listener to changes to the columns
(either changes to individual columns, or changes to the set of
columns (add/remove/etc.))

## ColDefs._copy_column {doc}
Utility function used currently only by _init_from_coldefs
        to help convert columns from binary format to ASCII format or vice
        versa if necessary (otherwise performs a straight copy).
        

## ColDefs._copy_column#if:isinstance(column.format, self._col_format_cls)/return {lead}
This column has a FITS format compatible with this column
definitions class (that is ascii or binary)

## ColDefs._copy_column#assign:new_column.format {lead}
Try to use the Numpy recformat as the equivalency between the
two formats; if that conversion can't be made then these
columns can't be transferred
TODO: Catch exceptions here and raise an explicit error about
column format conversion

## ColDefs._copy_column#if:not isinstance(new_column.format, _AsciiColumnFormat) {lead}
Handle a few special cases of column format options that are not
compatible between ASCII an binary tables
TODO: This is sort of hacked in right now; we really need
separate classes for ASCII and Binary table Columns, and they
should handle formatting issues like these

## ColDefs._copy_column#if:not isinstance(new_column.format, _AsciiColumnFormat)/assign:new_column.start {lead}
the column is a binary table column...

## ColDefs._copy_column#if:not isinstance(new_column.format, _AsciiColumnFormat)/if:new_column.null is not None/assign:new_column.null {lead}
We can't just "guess" a value to represent null
values in the new column, so just disable this for
now; users may modify it later

## ColDefs._copy_column#if:not isinstance(new_column.format, _AsciiColumnFormat)/else/if:new_column.null is not None {lead}
the column is an ASCII table column...

## ColDefs._copy_column#if:not isinstance(new_column.format, _AsciiColumnFormat)/else/if:new_column.disp is not None and new_column.disp.upper().startswith("L")/assign:new_column.disp {lead}
ASCII columns may not use the logical data display format;
for now just drop the TDISPn option for this column as we
don't have a systematic conversion of boolean data to ASCII
tables yet

## ColDefs.__getattr__ {doc}

        Automatically returns the values for the given keyword attribute for
        all `Column`s in this list.

        Implements for example self.units, self.formats, etc.
        

## ColDefs.dtype#assign:formats {lead}
Note: This previously returned a dtype that just used the raw field
widths based on the format's repeat count, and did not incorporate
field *shapes* as provided by TDIMn keywords.
Now this incorporates TDIMn from the start, which makes *this* method
a little more complicated, but simplifies code elsewhere (for example
fields will have the correct shapes even in the raw recarray).

## ColDefs.dtype#for:format_, dim in zip(self.formats, self._dims)/if:len(offsets) < len(self.formats)/call:offsets.append {lead}
Note: the size of the *original* format_ may be greater than
one would expect from the number of elements determined by
dim.  The FITS format allows this--the rest of the field is
filled with undefined values.

## ColDefs.dtype#for:format_, dim in zip(self.formats, self._dims)/if:dim and format_.format not in "PQ"/if:format_.format == "A" {lead}
Note: VLA array descriptors should not be reshaped
as they are always of shape (2,)

## ColDefs._dims {doc}
Returns the values of the TDIMn keywords parsed into tuples.

## ColDefs.__repr__#if:hasattr(self, "columns") and self.columns/assign:rep~1 {lead}
The hasattr check is mostly just useful in debugging sessions
where self.columns may not be defined yet

## ColDefs._update_column_attribute_changed {doc}

        Handle column attribute changed notifications from columns that are
        members of this `ColDefs`.

        `ColDefs` itself does not currently do anything with this, and just
        bubbles the notification up to any listening table HDUs that may need
        to update their headers, etc.  However, this also informs the table of
        the numerical index of the column that changed.
        

## ColDefs.add_col {doc}

        Append one `Column` to the column definition.
        

## ColDefs.add_col#call:self._notify~1 {lead}
Ask the HDU object to load the data before we modify our columns

## ColDefs.add_col#del:self.dtype {lead}
Obliterate caches of certain things

## ColDefs.add_col#call:column._add_listener {lead}
Listen for changes on the new column

## ColDefs.add_col#call:self._notify~2 {lead}
If this ColDefs is being tracked by a Table, inform the
table that its data is now invalid.

## ColDefs.del_col {doc}

        Delete (the definition of) one `Column`.

        col_name : str or int
            The column's name or index
        

## ColDefs.del_col#call:self._notify~1 {lead}
Ask the HDU object to load the data before we modify our columns

## ColDefs.del_col#del:self.dtype {lead}
Obliterate caches of certain things

## ColDefs.del_col#call:self._notify~2 {lead}
If this ColDefs is being tracked by a table HDU, inform the HDU (or
any other listeners) that the column has been removed
Just send a reference to self, and the index of the column that was
removed

## ColDefs.change_attrib {doc}

        Change an attribute (in the ``KEYWORD_ATTRIBUTES`` list) of a `Column`.

        Parameters
        ----------
        col_name : str or int
            The column name or index to change

        attrib : str
            The attribute name

        new_value : object
            The new value for the attribute
        

## ColDefs.change_name {doc}

        Change a `Column`'s name.

        Parameters
        ----------
        col_name : str
            The current name of the column

        new_name : str
            The new name of the column
        

## ColDefs.change_unit {doc}

        Change a `Column`'s unit.

        Parameters
        ----------
        col_name : str or int
            The column name or index

        new_unit : str
            The new unit for the column
        

## ColDefs.info {doc}

        Get attribute(s) information of the column definition.

        Parameters
        ----------
        attrib : str
            Can be one or more of the attributes listed in
            ``astropy.io.fits.column.KEYWORD_ATTRIBUTES``.  The default is
            ``"all"`` which will print out all attributes.  It forgives plurals
            and blanks.  If there are two or more attribute names, they must be
            separated by comma(s).

        output : file-like, optional
            File-like object to output to.  Outputs to stdout by default.
            If `False`, returns the attributes as a `dict` instead.

        Notes
        -----
        This function doesn't return anything by default; it just prints to
        stdout.
        

## _AsciiColDefs {doc}
ColDefs implementation for ASCII tables.

## _AsciiColDefs.__init__#if:not isinstance(input, _AsciiColDefs) {lead}
if the format of an ASCII column has no width, add one

## _AsciiColDefs.spans {doc}
A list of the widths of each field in the table.

## _AsciiColDefs._recformats#call:widths.append {lead}
Widths is the width of each field *including* any space between
fields; this is so that we can map the fields to string records in a
Numpy recarray

## _AsciiColDefs._update_field_metrics {doc}

        Updates the list of the start columns, the list of the widths of each
        field, and the total width of each record in the table.
        

## _AsciiColDefs._update_field_metrics#assign:end_col {trail}
Refers to the ASCII text column, not the table col

## _AsciiColDefs._update_field_metrics#for:idx, col in enumerate(self.columns)/if:not col.start {lead}
Update the start columns and column span widths taking into
account the case that the starting column of a field may not
be the column immediately after the previous field

## _VLF {lead}
Utilities

## _VLF {doc}
Variable length field object.

## _VLF.__new__ {doc}

        Parameters
        ----------
        input
            a sequence of variable-sized elements.
        

## _VLF.__new__#if:dtype == "a"/try/assign:input {lead}
this handles ['abc'] and [['a','b','c']]
equally, beautiful!

## _VLF.__setitem__ {doc}

        To make sure the new item has consistent data type to avoid
        misalignment.
        

## _get_index {doc}

    Get the index of the ``key`` in the ``names`` list.

    The ``key`` can be an integer or string.  If integer, it is the index
    in the list.  If string,

        a. Field (column) names are case sensitive: you can have two
           different columns called 'abc' and 'ABC' respectively.

        b. When you *refer* to a field (presumably with the field
           method), it will try to match the exact name first, so in
           the example in (a), field('abc') will get the first field,
           and field('ABC') will get the second field.

        If there is no exact name matched, it will try to match the
        name with case insensitivity.  So, in the last example,
        field('Abc') will cause an exception since there is no unique
        mapping.  If there is a field named "XYZ" and no other field
        name is a case variant of "XYZ", then field('xyz'),
        field('Xyz'), etc. will get this field.
    

## _get_index#if:_is_int(key)/elif:isinstance(key, str)/try {lead}
try to find exact match first

## _get_index#if:_is_int(key)/elif:isinstance(key, str)/try/except:ValueError/assign:_key {lead}
try to match case-insentively,

## _get_index#if:_is_int(key)/elif:isinstance(key, str)/try/except:ValueError/assign:count/arg:_key {trail}
occurrence of _key in names

## _get_index#if:_is_int(key)/elif:isinstance(key, str)/try/except:ValueError/if:count == 1/else {trail}
multiple match

## _unwrapx {doc}

    Unwrap the X format column into a Boolean array.

    Parameters
    ----------
    input
        input ``Uint8`` array of shape (`s`, `nbytes`)

    output
        output Boolean array of shape (`s`, `repeat`)

    repeat
        number of bits
    

## _wrapx {doc}

    Wrap the X format column Boolean array into an ``UInt8`` array.

    Parameters
    ----------
    input
        input Boolean array of shape (`s`, `repeat`)

    output
        output ``Uint8`` array of shape (`s`, `nbytes`)

    repeat
        number of bits
    

## _wrapx#assign:output[...] {trail}
reset the output

## _wrapx#call:np.left_shift {lead}
shift the unused bits

## _makep {doc}

    Construct the P (or Q) format column array, both the data descriptors and
    the data.  It returns the output "data" array of data type `dtype`.

    The descriptor location will have a zero offset for all columns
    after this call.  The final offset will be calculated when the file
    is written.

    Parameters
    ----------
    array
        input object array

    descr_output
        output "descriptor" array of data type int32 (for P format arrays) or
        int64 (for Q format arrays)--must be nrows long in its first dimension

    format
        the _FormatP object representing the format of the variable array

    nrows : int, optional
        number of rows to create in the column; defaults to the number of rows
        in the input array
    

## _makep#param:array {post}
TODO: A great deal of this is redundant with FITS_rec._convert_p; see if
we can merge the two somehow.

## _parse_tformat {doc}
Parse ``TFORMn`` keyword for a binary table into a
    ``(repeat, format, option)`` tuple.
    

## _parse_tformat#try/except:Exception/raise:VerifyError {lead}
TODO: Maybe catch this error use a default type (bytes, maybe?) for
unrecognized column types.  As long as we can determine the correct
byte width somehow..

## _parse_ascii_tformat {doc}

    Parse the ``TFORMn`` keywords for ASCII tables into a ``(format, width,
    precision)`` tuple (the latter is always zero unless format is one of 'E',
    'F', or 'D').
    

## _parse_ascii_tformat#assign:format {lead}
Be flexible on case

## _parse_ascii_tformat#if:format is None/assign:format {lead}
Floating point format

## _parse_ascii_tformat#if:format is None/else/if:width is None/if:strict/else/assign:width {lead}
Just use a default width of 0 if unspecified

## _parse_ascii_tformat#if:width and precision/assign:width, precision {lead}
This should only be the case for floating-point formats

## _parse_ascii_tformat#if:width and precision/elif:width/assign:width {lead}
Just for integer/string formats; ignore precision

## _parse_ascii_tformat#if:width and precision/else/assign:width, precision {lead}
For any format, if width was unspecified use the set defaults

## _parse_tdim {doc}
Parse the ``TDIM`` value into a tuple (may return an empty tuple if
    the value ``TDIM`` value is empty or invalid).
    

## _parse_tdim#return {lead}
Ignore any dim values that don't specify a multidimensional column

## _scalar_to_format {doc}

    Given a scalar value or string, returns the minimum FITS column format
    that can represent that value.  'minimum' is defined by the order given in
    FORMATORDER.
    

## _scalar_to_format#for:type_ in (int, float, complex) {lead}
First, if value is a string, try to convert to the appropriate scalar
value

## _scalar_to_format#assign:numpy_dtype_str~2 {trail}
Strip endianness

## _cmp_recformats {doc}

    Compares two numpy recformats using the ordering given by FORMATORDER.
    

## _convert_fits2record {doc}

    Convert FITS format spec to record format spec.
    

## _convert_fits2record#if:dtype in FITS2NUMPY/if:dtype == "A"/if:format.lstrip()[0] == "A" and option != "" {lead}
to accommodate both the ASCII table and binary table column
format spec, i.e. A7 in ASCII table is the same as 7A in
binary table, so both will produce 'a7'.
Technically the FITS standard does not allow this but it's a very
common mistake

## _convert_fits2record#if:dtype in FITS2NUMPY/if:dtype == "A"/if:format.lstrip()[0] == "A" and option != ""/assign:output_format {lead}
make sure option is integer

## _convert_record2fits {doc}

    Convert record format spec to FITS format spec.
    

## _convert_record2fits#if:dtype.char == "U" or ( dtype.subdtype is not None and dtype.subdtype[0].char == "U" )/assign:itemsize {lead}
Unicode dtype--itemsize is 4 times actual ASCII character length,
which what matters for FITS column formats
Use dtype.base and dtype.subdtype --dtype for multi-dimensional items

## _convert_record2fits#if:kind == "a"/assign:ntot {lead}
This is a kludge that will place string arrays into a
single field, so at least we won't lose data.  Need to
use a TDIM keyword to fix this, declaring as (slength,
dim1, dim2, ...)  as mwrfits does

## _convert_record2fits#if:kind == "a"/elif:recformat in NUMPY2FITS {trail}
record format

## _dtype_to_recformat {doc}

    Utility function for converting a dtype object or string that instantiates
    a dtype (e.g. 'float32') into one of the two character Numpy format codes
    that have been traditionally used by Astropy.

    In particular, use of 'a' to refer to character data is long since
    deprecated in Numpy, but Astropy remains heavily invested in its use
    (something to try to get away from sooner rather than later).
    

## _convert_format {doc}

    Convert FITS format spec to record format spec.  Do the opposite if
    reverse=True.
    

## _convert_ascii_format {doc}
Convert ASCII table format spec to record format spec.

## _convert_ascii_format#if:reverse/if:kind == "a"/elif:NUMPY2FITS.get(recformat) == "L"/return {lead}
Special case for logical/boolean types--for ASCII tables we
represent these as single character columns containing 'T' or 'F'
(a la the storage format for Logical columns in binary tables)

## _convert_ascii_format#if:reverse/if:kind == "a"/elif:kind == "i"/assign:width~1 {lead}
Use for the width the maximum required to represent integers
of that byte size plus 1 for signs, but use a minimum of the
default width (to keep with existing behavior)

## _convert_ascii_format#if:reverse/if:kind == "a"/elif:kind == "f"/if:itemsize >= 8 {lead}
This is tricky, but go ahead and use D if float-64, and E
if float-32 with their default widths

## _convert_ascii_format#if:reverse/if:kind == "a"/elif:kind == "f" {post}
TODO: There may be reasonable ways to represent other Numpy types so
let's see what other possibilities there are besides just 'a', 'i',
and 'f'.  If it doesn't have a reasonable ASCII representation then
raise an exception

## _convert_ascii_format#if:reverse/else/assign:recformat {lead}
This gives a sensible "default" dtype for a given ASCII
format code

## _convert_ascii_format#if:reverse/else/if:format == "I" {lead}
The following logic is taken from CFITSIO:
For integers, if the width <= 4 we can safely use 16-bit ints for all
values, if width >= 10 we may need to accommodate 64-bit ints.
values [for the non-standard J format code just always force 64-bit]

## _parse_tdisp_format {doc}

    Parse the ``TDISPn`` keywords for ASCII and binary tables into a
    ``(format, width, precision, exponential)`` tuple (the TDISP values
    for ASCII and binary are identical except for 'Lw',
    which is only present in BINTABLE extensions.

    Parameters
    ----------
    tdisp : str
        TDISPn FITS Header keyword.  Used to specify display formatting.

    Returns
    -------
    formatc: str
        The format characters from TDISPn
    width: str
        The width int value from TDISPn
    precision: str
        The precision int value from TDISPn
    exponential: str
        The exponential int value from TDISPn

    

## _parse_tdisp_format#assign:tdisp {lead}
Use appropriate regex for format type

## _parse_tdisp_format#if:tdisp[0] in ("I", "B", "O", "Z", "F", "E", "G", "D") {lead}
Some formats have precision and exponential

## _parse_tdisp_format#return {lead}
Once parsed, check format dict to do conversion to a formatting string

## _fortran_to_python_format {doc}

    Turn the TDISPn fortran format pieces into a final Python format string.
    See the format_type definitions above the TDISP_FMT_DICT. If codes is
    changed to take advantage of the exponential specification, will need to
    add it as another input parameter.

    Parameters
    ----------
    tdisp : str
        TDISPn FITS Header keyword.  Used to specify display formatting.

    Returns
    -------
    format_string: str
        The TDISPn keyword string translated into a Python format string.
    

## python_to_tdisp {doc}

    Turn the Python format string to a TDISP FITS compliant format string. Not
    all formats convert. these will cause a Warning and return None.

    Parameters
    ----------
    format_string : str
        TDISPn FITS Header keyword.  Used to specify display formatting.
    logical_dtype : bool
        True is this format type should be a logical type, 'L'. Needs special
        handling.

    Returns
    -------
    tdsip_string: str
        The TDISPn keyword string translated into a Python format string.
    

## python_to_tdisp#if:format_string[0] == "{" and format_string != "{}" {lead}
Strip out extra format characters that aren't a type or a width/precision

## python_to_tdisp#if:fmt_str[-1].isdigit() and fmt_str[0] == ">" and fmt_str[1] != "0" {lead}
Character format, only translate right aligned, and don't take zero fills

## python_to_tdisp#if:fmt_str[-1].isdigit() and fmt_str[0] == ">" and fmt_str[1] != "0"/elif:fmt_str[-1].isalpha() and len(fmt_str) > 1 and fmt_str[0] != "0" {lead}
Number formats, don't take zero fills

## python_to_tdisp#if:fmt_str[-1].isdigit() and fmt_str[0] == ">" and fmt_str[1] != "0"/elif:fmt_str[-1].isalpha() and len(fmt_str) > 1 and fmt_str[0] != "0"/if:"." in fmt_str {lead}
If format has a "." split out the width and precision

## python_to_tdisp#if:fmt_str[-1].isdigit() and fmt_str[0] == ">" and fmt_str[1] != "0"/elif:fmt_str[-1].isalpha() and len(fmt_str) > 1 and fmt_str[0] != "0"/if:"." in fmt_str/else {lead}
Otherwise we just have a width

## python_to_tdisp#if:logical_dtype {lead}
Catch logical data type, set the format type back to L in this case
