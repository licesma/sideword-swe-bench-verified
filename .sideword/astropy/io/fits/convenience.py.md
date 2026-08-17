---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see PYFITS.rst

## <module> {doc}

Convenience functions
=====================

The functions in this module provide shortcuts for some of the most basic
operations on FITS files, such as reading and updating the header.  They are
included directly in the 'astropy.io.fits' namespace so that they can be used
like::

    astropy.io.fits.getheader(...)

These functions are primarily for convenience when working with FITS files in
the command-line interpreter.  If performing several operations on the same
file, such as in a script, it is better to *not* use these functions, as each
one must open and re-parse the file.  In such cases it is better to use
:func:`astropy.io.fits.open` and work directly with the
:class:`astropy.io.fits.HDUList` object and underlying HDU objects.

Several of the convenience functions, such as `getheader` and `getdata` support
special arguments for selecting which extension HDU to use when working with a
multi-extension FITS file.  There are a few supported argument formats for
selecting the extension.  See the documentation for `getdata` for an
explanation of all the different formats.

.. warning::
    All arguments to convenience functions other than the filename that are
    *not* for selecting the extension HDU should be passed in as keyword
    arguments.  This is to avoid ambiguity and conflicts with the
    extension arguments.  For example, to set NAXIS=1 on the Primary HDU:

    Wrong::

        astropy.io.fits.setval('myimage.fits', 'NAXIS', 1)

    The above example will try to set the NAXIS value on the first extension
    HDU to blank.  That is, the argument '1' is assumed to specify an extension
    HDU.

    Right::

        astropy.io.fits.setval('myimage.fits', 'NAXIS', value=1)

    This will set the NAXIS keyword to 1 on the primary HDU (the default).  To
    specify the first extension HDU use::

        astropy.io.fits.setval('myimage.fits', 'NAXIS', value=1, ext=1)

    This complexity arises out of the attempt to simultaneously support
    multiple argument formats that were used in past versions of PyFITS.
    Unfortunately, it is not possible to support all formats without
    introducing some ambiguity.  A future Astropy release may standardize
    around a single format and officially deprecate the other formats.


## getheader {doc}

    Get the header from an extension of a FITS file.

    Parameters
    ----------
    filename : file path, file object, or file like object
        File to get header from.  If an opened file object, its mode
        must be one of the following rb, rb+, or ab+).

    ext, extname, extver
        The rest of the arguments are for extension specification.  See the
        `getdata` documentation for explanations/examples.

    kwargs
        Any additional keyword arguments to be passed to
        `astropy.io.fits.open`.

    Returns
    -------
    header : `Header` object
    

## getdata {doc}

    Get the data from an extension of a FITS file (and optionally the
    header).

    Parameters
    ----------
    filename : file path, file object, or file like object
        File to get data from.  If opened, mode must be one of the
        following rb, rb+, or ab+.

    ext
        The rest of the arguments are for extension specification.
        They are flexible and are best illustrated by examples.

        No extra arguments implies the primary header::

            getdata('in.fits')

        By extension number::

            getdata('in.fits', 0)      # the primary header
            getdata('in.fits', 2)      # the second extension
            getdata('in.fits', ext=2)  # the second extension

        By name, i.e., ``EXTNAME`` value (if unique)::

            getdata('in.fits', 'sci')
            getdata('in.fits', extname='sci')  # equivalent

        Note ``EXTNAME`` values are not case sensitive

        By combination of ``EXTNAME`` and EXTVER`` as separate
        arguments or as a tuple::

            getdata('in.fits', 'sci', 2)  # EXTNAME='SCI' & EXTVER=2
            getdata('in.fits', extname='sci', extver=2)  # equivalent
            getdata('in.fits', ('sci', 2))  # equivalent

        Ambiguous or conflicting specifications will raise an exception::

            getdata('in.fits', ext=('sci',1), extname='err', extver=2)

    header : bool, optional
        If `True`, return the data and the header of the specified HDU as a
        tuple.

    lower, upper : bool, optional
        If ``lower`` or ``upper`` are `True`, the field names in the
        returned data object will be converted to lower or upper case,
        respectively.

    view : ndarray, optional
        When given, the data will be returned wrapped in the given ndarray
        subclass by calling::

           data.view(view)

    kwargs
        Any additional keyword arguments to be passed to
        `astropy.io.fits.open`.

    Returns
    -------
    array : array, record array or groups data object
        Type depends on the type of the extension being referenced.

        If the optional keyword ``header`` is set to `True`, this
        function will return a (``data``, ``header``) tuple.
    

## getdata#assign:trans {lead}
Change case of names if requested

## getdata#if:trans/if:data.dtype.names is None/return {lead}
this data does not have fields

## getdata#if:trans/if:data.dtype.descr[0][0] == ''/return {lead}
this data does not have fields

## getdata#if:isinstance(view, type) and issubclass(view, np.ndarray) {lead}
allow different views into the underlying ndarray.  Keep the original
view just in case there is a problem

## getval {doc}

    Get a keyword's value from a header in a FITS file.

    Parameters
    ----------
    filename : file path, file object, or file like object
        Name of the FITS file, or file object (if opened, mode must be
        one of the following rb, rb+, or ab+).

    keyword : str
        Keyword name

    ext, extname, extver
        The rest of the arguments are for extension specification.
        See `getdata` for explanations/examples.

    kwargs
        Any additional keyword arguments to be passed to
        `astropy.io.fits.open`.
        *Note:* This function automatically specifies ``do_not_scale_image_data
        = True`` when opening the file so that values can be retrieved from the
        unmodified header.

    Returns
    -------
    keyword value : str, int, or float
    

## setval {doc}

    Set a keyword's value from a header in a FITS file.

    If the keyword already exists, it's value/comment will be updated.
    If it does not exist, a new card will be created and it will be
    placed before or after the specified location.  If no ``before`` or
    ``after`` is specified, it will be appended at the end.

    When updating more than one keyword in a file, this convenience
    function is a much less efficient approach compared with opening
    the file for update, modifying the header, and closing the file.

    Parameters
    ----------
    filename : file path, file object, or file like object
        Name of the FITS file, or file object If opened, mode must be update
        (rb+).  An opened file object or `~gzip.GzipFile` object will be closed
        upon return.

    keyword : str
        Keyword name

    value : str, int, float, optional
        Keyword value (default: `None`, meaning don't modify)

    comment : str, optional
        Keyword comment, (default: `None`, meaning don't modify)

    before : str, int, optional
        Name of the keyword, or index of the card before which the new card
        will be placed.  The argument ``before`` takes precedence over
        ``after`` if both are specified (default: `None`).

    after : str, int, optional
        Name of the keyword, or index of the card after which the new card will
        be placed. (default: `None`).

    savecomment : bool, optional
        When `True`, preserve the current comment for an existing keyword.  The
        argument ``savecomment`` takes precedence over ``comment`` if both
        specified.  If ``comment`` is not specified then the current comment
        will automatically be preserved  (default: `False`).

    ext, extname, extver
        The rest of the arguments are for extension specification.
        See `getdata` for explanations/examples.

    kwargs
        Any additional keyword arguments to be passed to
        `astropy.io.fits.open`.
        *Note:* This function automatically specifies ``do_not_scale_image_data
        = True`` when opening the file so that values can be retrieved from the
        unmodified header.
    

## delval {doc}

    Delete all instances of keyword from a header in a FITS file.

    Parameters
    ----------

    filename : file path, file object, or file like object
        Name of the FITS file, or file object If opened, mode must be update
        (rb+).  An opened file object or `~gzip.GzipFile` object will be closed
        upon return.

    keyword : str, int
        Keyword name or index

    ext, extname, extver
        The rest of the arguments are for extension specification.
        See `getdata` for explanations/examples.

    kwargs
        Any additional keyword arguments to be passed to
        `astropy.io.fits.open`.
        *Note:* This function automatically specifies ``do_not_scale_image_data
        = True`` when opening the file so that values can be retrieved from the
        unmodified header.
    

## writeto {doc}

    Create a new FITS file using the supplied data/header.

    Parameters
    ----------
    filename : file path, file object, or file like object
        File to write to.  If opened, must be opened in a writeable binary
        mode such as 'wb' or 'ab+'.

    data : array, record array, or groups data object
        data to write to the new file

    header : `Header` object, optional
        the header associated with ``data``. If `None`, a header
        of the appropriate type is created for the supplied data. This
        argument is optional.

    output_verify : str
        Output verification option.  Must be one of ``"fix"``, ``"silentfix"``,
        ``"ignore"``, ``"warn"``, or ``"exception"``.  May also be any
        combination of ``"fix"`` or ``"silentfix"`` with ``"+ignore"``,
        ``+warn``, or ``+exception" (e.g. ``"fix+warn"``).  See :ref:`verify`
        for more info.

    overwrite : bool, optional
        If ``True``, overwrite the output file if it exists. Raises an
        ``OSError`` if ``False`` and the output file exists. Default is
        ``False``.

        .. versionchanged:: 1.3
           ``overwrite`` replaces the deprecated ``clobber`` argument.

    checksum : bool, optional
        If `True`, adds both ``DATASUM`` and ``CHECKSUM`` cards to the
        headers of all HDU's written to the file.
    

## table_to_hdu {doc}

    Convert an `~astropy.table.Table` object to a FITS
    `~astropy.io.fits.BinTableHDU`.

    Parameters
    ----------
    table : astropy.table.Table
        The table to convert.
    character_as_bytes : bool
        Whether to return bytes for string columns when accessed from the HDU.
        By default this is `False` and (unicode) strings are returned, but for
        large tables this may use up a lot of memory.

    Returns
    -------
    table_hdu : `~astropy.io.fits.BinTableHDU`
        The FITS binary table HDU.
    

## table_to_hdu#import:.connect {lead}
Avoid circular imports

## table_to_hdu#assign:hdr {lead}
Header to store Time related metadata

## table_to_hdu#if:table.has_mixin_columns {lead}
Not all tables with mixin columns are supported

## table_to_hdu#if:table.has_mixin_columns/import:...table.column {lead}
Import is done here, in order to avoid it at build time as erfa is not
yet available then.

## table_to_hdu#if:table.has_mixin_columns/assign:unsupported_cols {lead}
Only those columns which are instances of BaseColumn, Quantity or Time can
be written

## table_to_hdu#if:table.masked {lead}
Create a new HDU object

## table_to_hdu#if:table.masked/for:column in table.columns.values() {lead}
float column's default mask value needs to be Nan

## table_to_hdu#if:table.masked/assign:table_hdu {lead}
TODO: it might be better to construct the FITS table directly from
the Table columns, rather than go via a structured array.

## table_to_hdu#if:table.masked/for:col in table_hdu.columns/assign:int_formats {lead}
Binary FITS tables support TNULL *only* for integer data columns
TODO: Determine a schema for handling non-integer masked columns
in FITS (if at all possible)

## table_to_hdu#if:table.masked/for:col in table_hdu.columns/assign:fill_value {lead}
The astype is necessary because if the string column is less
than one character, the fill value will be N/A by default which
is too long, and so no values will get masked.

## table_to_hdu#for:col in table_hdu.columns {lead}
Set units for output HDU

## table_to_hdu#for:col in table_hdu.columns/if:unit is not None/call:Unit {lead}
Try creating a Unit to issue a warning if the unit is not FITS compliant

## table_to_hdu#assign:coord_meta {lead}
Column-specific override keywords for coordinate columns

## table_to_hdu#for:col_name, col_info in coord_meta.items()/for:attr in 'coord_type', 'coord_unit', 'time_ref_pos' {lead}
Set the column coordinate attributes from data saved earlier.
Note: have to set all three, even if we have no data.

## table_to_hdu#for:key, value in table.meta.items()/if:key == 'comments' {lead}
Convert to FITS format

## append {doc}

    Append the header/data to FITS file if filename exists, create if not.

    If only ``data`` is supplied, a minimal header is created.

    Parameters
    ----------
    filename : file path, file object, or file like object
        File to write to.  If opened, must be opened for update (rb+) unless it
        is a new file, then it must be opened for append (ab+).  A file or
        `~gzip.GzipFile` object opened for update will be closed after return.

    data : array, table, or group data object
        the new data used for appending

    header : `Header` object, optional
        The header associated with ``data``.  If `None`, an appropriate header
        will be created for the data object supplied.

    checksum : bool, optional
        When `True` adds both ``DATASUM`` and ``CHECKSUM`` cards to the header
        of the HDU when written to the file.

    verify : bool, optional
        When `True`, the existing FITS file will be read in to verify it for
        correctness before appending.  When `False`, content is simply appended
        to the end of the file.  Setting ``verify`` to `False` can be much
        faster.

    kwargs
        Any additional keyword arguments to be passed to
        `astropy.io.fits.open`.
    

## append#if:noexist_or_empty/call:writeto {lead}

The input file or file like object either doesn't exits or is
empty.  Use the writeto convenience function to write the
output to the empty object.


## append#if:noexist_or_empty/else/if:verify or not closed/try/assign:hdu._output_checksum {lead}
Set a flag in the HDU so that only this HDU gets a checksum
when writing the file.

## update {doc}

    Update the specified extension with the input data/header.

    Parameters
    ----------
    filename : file path, file object, or file like object
        File to update.  If opened, mode must be update (rb+).  An opened file
        object or `~gzip.GzipFile` object will be closed upon return.

    data : array, table, or group data object
        the new data used for updating

    header : `Header` object, optional
        The header associated with ``data``.  If `None`, an appropriate header
        will be created for the data object supplied.

    ext, extname, extver
        The rest of the arguments are flexible: the 3rd argument can be the
        header associated with the data.  If the 3rd argument is not a
        `Header`, it (and other positional arguments) are assumed to be the
        extension specification(s).  Header and extension specs can also be
        keyword arguments.  For example::

            update(file, dat, hdr, 'sci')  # update the 'sci' extension
            update(file, dat, 3)  # update the 3rd extension
            update(file, dat, hdr, 3)  # update the 3rd extension
            update(file, dat, 'sci', 2)  # update the 2nd SCI extension
            update(file, dat, 3, header=hdr)  # update the 3rd extension
            update(file, dat, header=hdr, ext=5)  # update the 5th extension

    kwargs
        Any additional keyword arguments to be passed to
        `astropy.io.fits.open`.
    

## update#if:args and isinstance(args[0], Header) {lead}
The arguments to this function are a bit trickier to deal with than others
in this module, since the documentation has promised that the header
argument can be an optional positional argument.

## update#assign:header {lead}
The header can also be a keyword argument--if both are provided the
keyword takes precedence

## info {doc}

    Print the summary information on a FITS file.

    This includes the name, type, length of header, data shape and type
    for each extension.

    Parameters
    ----------
    filename : file path, file object, or file like object
        FITS file to obtain info from.  If opened, mode must be one of
        the following: rb, rb+, or ab+ (i.e. the file must be readable).

    output : file, bool, optional
        A file-like object to write the output to.  If ``False``, does not
        output to a file and instead returns a list of tuples representing the
        HDU info.  Writes to ``sys.stdout`` by default.

    kwargs
        Any additional keyword arguments to be passed to
        `astropy.io.fits.open`.
        *Note:* This function sets ``ignore_missing_end=True`` by default.
    

## info#if:'ignore_missing_end' not in kwargs {lead}
Set the default value for the ignore_missing_end parameter

## printdiff {doc}

    Compare two parts of a FITS file, including entire FITS files,
    FITS `HDUList` objects and FITS ``HDU`` objects.

    Parameters
    ----------
    inputa : str, `HDUList` object, or ``HDU`` object
        The filename of a FITS file, `HDUList`, or ``HDU``
        object to compare to ``inputb``.

    inputb : str, `HDUList` object, or ``HDU`` object
        The filename of a FITS file, `HDUList`, or ``HDU``
        object to compare to ``inputa``.

    ext, extname, extver
        Additional positional arguments are for extension specification if your
        inputs are string filenames (will not work if
        ``inputa`` and ``inputb`` are ``HDU`` objects or `HDUList` objects).
        They are flexible and are best illustrated by examples.  In addition
        to using these arguments positionally you can directly call the
        keyword parameters ``ext``, ``extname``.

        By extension number::

            printdiff('inA.fits', 'inB.fits', 0)      # the primary HDU
            printdiff('inA.fits', 'inB.fits', 2)      # the second extension
            printdiff('inA.fits', 'inB.fits', ext=2)  # the second extension

        By name, i.e., ``EXTNAME`` value (if unique). ``EXTNAME`` values are
        not case sensitive:

            printdiff('inA.fits', 'inB.fits', 'sci')
            printdiff('inA.fits', 'inB.fits', extname='sci')  # equivalent

        By combination of ``EXTNAME`` and ``EXTVER`` as separate
        arguments or as a tuple::

            printdiff('inA.fits', 'inB.fits', 'sci', 2)    # EXTNAME='SCI'
                                                           # & EXTVER=2
            printdiff('inA.fits', 'inB.fits', extname='sci', extver=2)
                                                           # equivalent
            printdiff('inA.fits', 'inB.fits', ('sci', 2))  # equivalent

        Ambiguous or conflicting specifications will raise an exception::

            printdiff('inA.fits', 'inB.fits',
                      ext=('sci', 1), extname='err', extver=2)

    kwargs
        Any additional keyword arguments to be passed to
        `~astropy.io.fits.FITSDiff`.

    Notes
    -----
    The primary use for the `printdiff` function is to allow quick print out
    of a FITS difference report and will write to ``sys.stdout``.
    To save the diff report to a file please use `~astropy.io.fits.FITSDiff`
    directly.
    

## printdiff#assign:extension {lead}
Pop extension keywords

## printdiff#if:isinstance(inputa, str) and has_extensions/assign:modea, closeda {lead}
Use handy _getext to interpret any ext keywords, but
will need to close a if  fails

## printdiff#if:isinstance(inputa, str) and has_extensions/try~1 {lead}
Have to close a if b doesn't make it

## printdiff#if:isinstance(inputa, str) and has_extensions/try~2/call:print {lead}
See below print for note

## printdiff#if:isinstance(inputa, str) and has_extensions/elif:isinstance(inputa, _ValidHDU) and has_extensions {lead}
If input is not a string, can feed HDU objects or HDUList directly,
but can't currently handle extensions

## printdiff#if:isinstance(inputa, str) and has_extensions/else {lead}
This function is EXCLUSIVELY for printing the diff report to screen
in a one-liner call, hence the use of print instead of logging

## tabledump#assign:mode, closed {lead}
allow file object to already be opened in any of the valid modes
and leave the file in the same state (opened or closed) as when
the function was called

## tabledump#try {lead}
Create the default data file name if one was not provided

## tabledump#try/call:f[ext].dump {lead}
Dump the data from the HDU to the files

## _getext {doc}

    Open the input file, return the `HDUList` and the extension.

    This supports several different styles of extension selection.  See the
    :func:`getdata()` documentation for the different possibilities.
    

## _getext#if:len(args) == 1 {lead}
This code would be much simpler if just one way of specifying an
extension were picked.  But now we need to support all possible ways for
the time being.

## _getext#if:len(args) == 1/if:_is_int(args[0]) or (isinstance(ext, tuple) and len(ext) == 2) {lead}
Must be either an extension number, an extension name, or an
(extname, extver) tuple

## _getext#if:len(args) == 1/if:_is_int(args[0]) or (isinstance(ext, tuple) and len(ext) == 2)/elif:isinstance(args[0], str)/if:ext is not None or extname is not None {lead}
The first arg is an extension name; it could still be valid
to provide an extver kwarg

## _getext#if:len(args) == 1/if:_is_int(args[0]) or (isinstance(ext, tuple) and len(ext) == 2)/else/assign:ext {lead}
Take whatever we have as the ext argument; we'll validate it
below

## _getext#if:len(args) == 1/elif:len(args) == 2/if:ext is not None or extname is not None or extver is not None {lead}
Must be an extname and extver

## _makehdu#if:hdu.__class__ in (_BaseHDU, _ValidHDU)/if:(isinstance(data, np.ndarray) and data.dtype.fields is not None) or isinstance(data, np.recarray) {lead}
The HDU type was unrecognized, possibly due to a
nonexistent/incomplete header

## _get_file_mode {doc}

    Allow file object to already be opened in any of the valid modes and
    and leave the file in the same state (opened or closed) as when
    the function was called.
    
