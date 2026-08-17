---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## REMOVE_KEYWORDS {lead}
Keywords to remove for all tables that are read in

## COLUMN_KEYWORD_REGEXP {lead}
Column-specific keywords regex

## is_fits {doc}

    Determine whether `origin` is a FITS file.

    Parameters
    ----------
    origin : str or readable file-like
        Path or file object containing a potential FITS file.

    Returns
    -------
    is_fits : bool
        Returns `True` if the given file is a FITS file.
    

## _decode_mixins {doc}
Decode a Table ``tbl`` that has astropy Columns + appropriate meta-data into
    the corresponding table with mixin columns (as appropriate).
    

## _decode_mixins#try {lead}
If available read in __serialized_columns__ meta info which is stored
in FITS COMMENTS between two sentinels.

## _decode_mixins#assign:continuation_line {lead}
The YAML data are split into COMMENT cards, with lines longer than 70
characters being split with a continuation character \ (backslash).
Strip the backslashes and join together.

## _decode_mixins#assign:tbl.meta["__serialized_columns__"] {lead}
Add serialized column information to table meta for use in constructing mixins

## _decode_mixins#for:col in info["datatype"] {lead}
Use the `datatype` attribute info to update column attributes that are
NOT already handled via standard FITS column keys (name, dtype, unit).

## _decode_mixins#assign:tbl {lead}
Construct new table with mixins, using tbl.meta['__serialized_columns__']
as guidance.

## read_table_fits {doc}

    Read a Table object from an FITS file.

    If the ``astropy_native`` argument is ``True``, then input FITS columns
    which are representations of an astropy core object will be converted to
    that class and stored in the ``Table`` as "mixin columns".  Currently this
    is limited to FITS columns which adhere to the FITS Time standard, in which
    case they will be converted to a `~astropy.time.Time` column in the output
    table.

    Parameters
    ----------
    input : str or file-like or compatible `astropy.io.fits` HDU object
        If a string, the filename to read the table from. If a file object, or
        a compatible HDU object, the object to extract the table from. The
        following `astropy.io.fits` HDU objects can be used as input:
        - :class:`~astropy.io.fits.hdu.table.TableHDU`
        - :class:`~astropy.io.fits.hdu.table.BinTableHDU`
        - :class:`~astropy.io.fits.hdu.table.GroupsHDU`
        - :class:`~astropy.io.fits.hdu.hdulist.HDUList`
    hdu : int or str, optional
        The HDU to read the table from.
    astropy_native : bool, optional
        Read in FITS columns as native astropy objects where possible instead
        of standard Table Column objects. Default is False.
    memmap : bool, optional
        Whether to use memory mapping, which accesses data on disk as needed. If
        you are only accessing part of the data, this is often more efficient.
        If you want to access all the values in the table, and you are able to
        fit the table in memory, you may be better off leaving memory mapping
        off. However, if your table would not fit in memory, you should set this
        to `True`.
        When set to `True` then ``mask_invalid`` is set to `False` since the
        masking would cause loading the full data array.
    character_as_bytes : bool, optional
        If `True`, string columns are stored as Numpy byte arrays (dtype ``S``)
        and are converted on-the-fly to unicode strings when accessing
        individual elements. If you need to use Numpy unicode arrays (dtype
        ``U``) internally, you should set this to `False`, but note that this
        will use more memory. If set to `False`, string columns will not be
        memory-mapped even if ``memmap`` is `True`.
    unit_parse_strict : str, optional
        Behaviour when encountering invalid column units in the FITS header.
        Default is "warn", which will emit a ``UnitsWarning`` and create a
        :class:`~astropy.units.core.UnrecognizedUnit`.
        Values are the ones allowed by the ``parse_strict`` argument of
        :class:`~astropy.units.core.Unit`: ``raise``, ``warn`` and ``silent``.
    mask_invalid : bool, optional
        By default the code masks NaNs in float columns and empty strings in
        string columns. Set this parameter to `False` to avoid the performance
        penalty of doing this masking step. The masking is always deactivated
        when using ``memmap=True`` (see above).

    

## read_table_fits#if:isinstance(input, HDUList)/assign:tables {lead}
Parse all table objects

## read_table_fits#if:isinstance(input, HDUList)/if:len(tables) > 1/assign:hdu {lead}
hdu might not be an integer, so we first need to convert it
to the correct HDU index

## read_table_fits#if:isinstance(input, HDUList)/else/if:memmap/assign:mask_invalid {lead}
using memmap is not compatible with masking invalid value by
default so we deactivate the masking

## read_table_fits#assign:data {lead}
In the loop below we access the data using data[col.name] rather than
col.array to make sure that the data is scaled correctly if needed.

## read_table_fits#for:col in data.columns/assign:masked {lead}
Check if column is masked. Here, we make a guess based on the
presence of FITS mask values. For integer columns, this is simply
the null header, for float and complex, the presence of NaN, and for
string, empty strings.
Since Multi-element columns with dtypes such as '2f8' have a subdtype,
we should look up the type of column on that.

## read_table_fits#for:col in data.columns/if:col.null is not None/assign:masked {lead}
Return a MaskedColumn even if no elements are masked so
we roundtrip better.

## read_table_fits#for:col in data.columns/if:col.unit is not None {lead}
Copy over units

## read_table_fits#for:col in data.columns/if:col.disp is not None {lead}
Copy over display format

## read_table_fits#assign:t~1 {lead}
Create Table object

## read_table_fits#assign:hdr {lead}
TODO: deal properly with unsigned integers

## read_table_fits#if:astropy_native/import:.fitstime {lead}
Avoid circular imports, and also only import if necessary.

## read_table_fits#for:key, value, comment in hdr.cards/if:key in ["COMMENT", "HISTORY"]/if:key == "COMMENT" {lead}
Convert to io.ascii format

## read_table_fits#for:key, value, comment in hdr.cards/if:key in ["COMMENT", "HISTORY"]/elif:key in t.meta {trail}
key is duplicate

## read_table_fits#assign:t~2 {lead~1}
TODO: implement masking

## read_table_fits#assign:t~2 {lead~2}
Decode any mixin columns that have been stored as standard Columns.

## _encode_mixins {doc}
Encode a Table ``tbl`` that may have mixin columns to a Table with only
    astropy Columns + appropriate meta-data to allow subsequent decoding.
    

## _encode_mixins#assign:info_lost {lead}
Determine if information will be lost without serializing meta.  This is hardcoded
to the set difference between column info attributes and what FITS can store
natively (name, dtype, unit).  See _get_col_attributes() in table/meta.py for where
this comes from.

## _encode_mixins#with:serialize_context_as("fits") {lead}
Convert the table to one with no mixins, only Column objects.  This adds
meta data which is extracted with meta.get_yaml_from_table.  This ignores
Time-subclass columns and leave them in the table so that the downstream
FITS Time handling does the right thing.

## _encode_mixins#if:encode_tbl is tbl and not info_lost {lead}
If the encoded table is unchanged then there were no mixins.  But if there
is column metadata (format, description, meta) that would be lost, then
still go through the serialized columns machinery.

## _encode_mixins#if:encode_tbl is tbl {lead}
Copy the meta dict if it was not copied by represent_mixins_as_columns.
We will modify .meta['comments'] below and we do not want to see these
comments in the input table.

## _encode_mixins#assign:ser_col {lead}
Get the YAML serialization of information describing the table columns.
This is re-using ECSV code that combined existing table.meta with with
the extra __serialized_columns__ key.  For FITS the table.meta is handled
by the native FITS connect code, so don't include that in the YAML
output.

## _encode_mixins#call:encode_tbl.meta.setdefault {lead}
encode_tbl might not have a __serialized_columns__ key if there were no mixins,
but machinery below expects it to be available, so just make an empty dict.

## _encode_mixins#for:line in meta_yaml_lines/if:len(line) == 0/else/assign:idxs {lead}
Split line into 70 character chunks for COMMENT cards

## write_table_fits {doc}

    Write a Table object to a FITS file.

    Parameters
    ----------
    input : Table
        The table to write out.
    output : str
        The filename to write the table to.
    overwrite : bool
        Whether to overwrite any existing file without warning.
    append : bool
        Whether to append the table to an existing file
    

## write_table_fits#assign:input {lead}
Encode any mixin columns into standard Columns.

## write_table_fits#if:isinstance(output, str) and os.path.exists(output) {lead}
Check if output file already exists

## write_table_fits#if:append/call:fits_append {lead}
verify=False stops it reading and checking the existing file.
