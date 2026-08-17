---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see PYFITS.rst

## <module>#import:astropy.utils.compat.optional_deps {lead}
NOTE: Python can be built without bz2.

## FITS_SIGNATURE {lead}
FITS file signature as per RFC 4047

## fitsopen {doc}
Factory function to open a FITS file and return an `HDUList` object.

    Parameters
    ----------
    name : str, file-like or `pathlib.Path`
        File to be opened.

    mode : str, optional
        Open mode, 'readonly', 'update', 'append', 'denywrite', or
        'ostream'. Default is 'readonly'.

        If ``name`` is a file object that is already opened, ``mode`` must
        match the mode the file was opened with, readonly (rb), update (rb+),
        append (ab+), ostream (w), denywrite (rb)).

    memmap : bool, optional
        Is memory mapping to be used? This value is obtained from the
        configuration item ``astropy.io.fits.Conf.use_memmap``.
        Default is `True`.

    save_backup : bool, optional
        If the file was opened in update or append mode, this ensures that
        a backup of the original file is saved before any changes are flushed.
        The backup has the same name as the original file with ".bak" appended.
        If "file.bak" already exists then "file.bak.1" is used, and so on.
        Default is `False`.

    cache : bool, optional
        If the file name is a URL, `~astropy.utils.data.download_file` is used
        to open the file.  This specifies whether or not to save the file
        locally in Astropy's download cache. Default is `True`.

    lazy_load_hdus : bool, optional
        To avoid reading all the HDUs and headers in a FITS file immediately
        upon opening.  This is an optimization especially useful for large
        files, as FITS has no way of determining the number and offsets of all
        the HDUs in a file without scanning through the file and reading all
        the headers. Default is `True`.

        To disable lazy loading and read all HDUs immediately (the old
        behavior) use ``lazy_load_hdus=False``.  This can lead to fewer
        surprises--for example with lazy loading enabled, ``len(hdul)``
        can be slow, as it means the entire FITS file needs to be read in
        order to determine the number of HDUs.  ``lazy_load_hdus=False``
        ensures that all HDUs have already been loaded after the file has
        been opened.

        .. versionadded:: 1.3

    uint : bool, optional
        Interpret signed integer data where ``BZERO`` is the central value and
        ``BSCALE == 1`` as unsigned integer data.  For example, ``int16`` data
        with ``BZERO = 32768`` and ``BSCALE = 1`` would be treated as
        ``uint16`` data. Default is `True` so that the pseudo-unsigned
        integer convention is assumed.

    ignore_missing_end : bool, optional
        Do not raise an exception when opening a file that is missing an
        ``END`` card in the last header. Default is `False`.

    ignore_missing_simple : bool, optional
        Do not raise an exception when the SIMPLE keyword is missing. Note
        that io.fits will raise a warning if a SIMPLE card is present but
        written in a way that does not follow the FITS Standard.
        Default is `False`.

        .. versionadded:: 4.2

    checksum : bool, str, optional
        If `True`, verifies that both ``DATASUM`` and ``CHECKSUM`` card values
        (when present in the HDU header) match the header and data of all HDU's
        in the file.  Updates to a file that already has a checksum will
        preserve and update the existing checksums unless this argument is
        given a value of 'remove', in which case the CHECKSUM and DATASUM
        values are not checked, and are removed when saving changes to the
        file. Default is `False`.

    disable_image_compression : bool, optional
        If `True`, treats compressed image HDU's like normal binary table
        HDU's.  Default is `False`.

    do_not_scale_image_data : bool, optional
        If `True`, image data is not scaled using BSCALE/BZERO values
        when read.  Default is `False`.

    character_as_bytes : bool, optional
        Whether to return bytes for string columns, otherwise unicode strings
        are returned, but this does not respect memory mapping and loads the
        whole column in memory when accessed. Default is `False`.

    ignore_blank : bool, optional
        If `True`, the BLANK keyword is ignored if present.
        Default is `False`.

    scale_back : bool, optional
        If `True`, when saving changes to a file that contained scaled image
        data, restore the data to the original type and reapply the original
        BSCALE/BZERO values. This could lead to loss of accuracy if scaling
        back to integer values after performing floating point operations on
        the data. Default is `False`.

    output_verify : str
        Output verification option.  Must be one of ``"fix"``,
        ``"silentfix"``, ``"ignore"``, ``"warn"``, or
        ``"exception"``.  May also be any combination of ``"fix"`` or
        ``"silentfix"`` with ``"+ignore"``, ``+warn``, or ``+exception"
        (e.g. ``"fix+warn"``).  See :ref:`astropy:verify` for more info.

    use_fsspec : bool, optional
        Use `fsspec.open` to open the file? Defaults to `False` unless
        ``name`` starts with the Amazon S3 storage prefix ``s3://`` or the
        Google Cloud Storage prefix ``gs://``.  Can also be used for paths
        with other prefixes (e.g., ``http://``) but in this case you must
        explicitly pass ``use_fsspec=True``.
        Use of this feature requires the optional ``fsspec`` package.
        A ``ModuleNotFoundError`` will be raised if the dependency is missing.

        .. versionadded:: 5.2

    fsspec_kwargs : dict, optional
        Keyword arguments passed on to `fsspec.open`. This can be used to
        configure cloud storage credentials and caching behavior.
        For example, pass ``fsspec_kwargs={"anon": True}`` to enable
        anonymous access to Amazon S3 open data buckets.
        See ``fsspec``'s documentation for available parameters.

        .. versionadded:: 5.2

    Returns
    -------
    hdulist : `HDUList`
        `HDUList` containing all of the header data units in the file.

    

## fitsopen#if:memmap is None/assign:memmap {lead}
distinguish between True (kwarg explicitly set)
and None (preference for memmap in config, might be ignored)

## HDUList {doc}

    HDU list class.  This is the top-level FITS object.  When a FITS
    file is opened, a `HDUList` object is returned.
    

## HDUList.__init__ {doc}

        Construct a `HDUList` object.

        Parameters
        ----------
        hdus : BaseHDU or sequence thereof, optional
            The HDU object(s) to comprise the `HDUList`.  Should be
            instances of HDU classes like `ImageHDU` or `BinTableHDU`.

        file : file-like, bytes, optional
            The opened physical file associated with the `HDUList`
            or a bytes object containing the contents of the FITS
            file.
        

## HDUList._open_kwargs {lead}
For internal use only--the keyword args passed to fitsopen /
HDUList.fromfile/string when opening the file

## HDUList.__init__#if:file is None~1 {lead}
If we have read all the HDUs from the file or not
The assumes that all HDUs have been written when we first opened the
file; we do not currently support loading additional HDUs from a file
while it is being streamed to.  In the future that might be supported
but for now this is only used for the purpose of lazy-loading of
existing HDUs.

## HDUList.__init__#if:file is None~1/elif:self._file is not None/assign:self._read_all {lead}
Should never attempt to read HDUs in ostream mode

## HDUList.__init__#if:isinstance(hdus, _ValidHDU) {lead}
can take one HDU, as well as a list of HDU's as input

## HDUList.__init__#if:file is None~2/call:self.update_extend {lead}
Only do this when initializing from an existing list of HDUs
When initializing from a file, this will be handled by the
append method after the first HDU is read

## HDUList.__repr__#assign:is_fsspec_file {lead}
Special case: if the FITS file is located on a remote file system
and has not been fully read yet, we return a simplified repr to
avoid downloading the entire file.  We can tell that a file is remote
from the fact that the ``fsspec`` package was used to open it.

## HDUList.__repr__#call:self.readall {lead}
In order to correctly repr an HDUList we need to load all the
HDUs as well

## HDUList.__iter__#for:idx in itertools.count() {lead}
While effectively this does the same as:
for idx in range(len(self)):
    yield self[idx]
the more complicated structure is here to prevent the use of len(),
which would break the lazy loading

## HDUList.__getitem__ {doc}

        Get an HDU from the `HDUList`, indexed by number or name.
        

## HDUList.__getitem__#if:isinstance(key, slice) {lead}
If the key is a slice we need to make sure the necessary HDUs
have been loaded before passing the slice on to super.

## HDUList.__getitem__#if:isinstance(key, slice)/if:max_idx is None {lead}
Check for and handle the case when no maximum was
specified (e.g. [1:]).

## HDUList.__getitem__#if:isinstance(key, slice)/if:max_idx is None/assign:max_idx {lead}
We need all of the HDUs, so load them
and reset the maximum to the actual length.

## HDUList.__getitem__#if:isinstance(key, slice)/assign:max_idx~2 {lead}
Just in case the max_idx is negative...

## HDUList.__getitem__#if:isinstance(key, slice)/if:max_idx >= number_loaded/for:i in range(number_loaded, max_idx) {lead}
We need more than we have, try loading up to and including
max_idx. Note we do not try to be clever about skipping HDUs
even though key.step might conceivably allow it.

## HDUList.__getitem__#if:isinstance(key, slice)/if:max_idx >= number_loaded/for:i in range(number_loaded, max_idx)/if:not self._read_next_hdu() {lead}
Read until max_idx or to the end of the file, whichever
comes first.

## HDUList.__getitem__#if:isinstance(key, slice)/try/except:IndexError/if:self._read_all {lead}
Raise a more helpful IndexError if the file was not fully read.

## HDUList.__getitem__#try {lead}
Originally this used recursion, but hypothetically an HDU with
a very large number of HDUs could blow the stack, so use a loop
instead

## HDUList.__getitem__#try/except:IndexError/if:self._read_all {lead}
Raise a more helpful IndexError if the file was not fully read.

## HDUList.__contains__ {doc}

        Returns `True` if ``item`` is an ``HDU`` _in_ ``self`` or a valid
        extension specification (e.g., integer extension number, extension
        name, or a tuple of extension name and an extension version)
        of a ``HDU`` in ``self``.

        

## HDUList.__setitem__ {doc}

        Set an HDU to the `HDUList`, indexed by number or name.
        

## HDUList.__delitem__ {doc}

        Delete an HDU from the `HDUList`, indexed by number or name.
        

## HDUList.__enter__ {lead}
Support the 'with' statement

## HDUList.fromfile {doc}

        Creates an `HDUList` instance from a file-like object.

        The actual implementation of ``fitsopen()``, and generally shouldn't
        be used directly.  Use :func:`open` instead (and see its
        documentation for details of the parameters accepted by this method).
        

## HDUList.fromstring {doc}

        Creates an `HDUList` instance from a string or other in-memory data
        buffer containing an entire FITS file.  Similar to
        :meth:`HDUList.fromfile`, but does not accept the mode or memmap
        arguments, as they are only relevant to reading from a file on disk.

        This is useful for interfacing with other libraries such as CFITSIO,
        and may also be useful for streaming applications.

        Parameters
        ----------
        data : str, buffer-like, etc.
            A string or other memory buffer containing an entire FITS file.
            Buffer-like objects include :class:`~bytes`, :class:`~bytearray`,
            :class:`~memoryview`, and :class:`~numpy.ndarray`.
            It should be noted that if that memory is read-only (such as a
            Python string) the returned :class:`HDUList`'s data portions will
            also be read-only.
        **kwargs : dict
            Optional keyword arguments.  See
            :func:`astropy.io.fits.open` for details.

        Returns
        -------
        hdul : HDUList
            An :class:`HDUList` object representing the in-memory FITS file.
        

## HDUList.fromstring#try/call:np.ndarray {lead}
Test that the given object supports the buffer interface by
ensuring an ndarray can be created from it

## HDUList.fileinfo {doc}

        Returns a dictionary detailing information about the locations
        of the indexed HDU within any associated file.  The values are
        only valid after a read or write of the associated file with
        no intervening changes to the `HDUList`.

        Parameters
        ----------
        index : int
            Index of HDU for which info is to be returned.

        Returns
        -------
        fileinfo : dict or None

            The dictionary details information about the locations of
            the indexed HDU within an associated file.  Returns `None`
            when the HDU is not associated with a file.

            Dictionary contents:

            ========== ========================================================
            Key        Value
            ========== ========================================================
            file       File object associated with the HDU
            filename   Name of associated file object
            filemode   Mode in which the file was opened (readonly,
                       update, append, denywrite, ostream)
            resized    Flag that when `True` indicates that the data has been
                       resized since the last read/write so the returned values
                       may not be valid.
            hdrLoc     Starting byte location of header in file
            datLoc     Starting byte location of data block in file
            datSpan    Data size including padding
            ========== ========================================================

        

## HDUList.fileinfo#if:self._file is not None/if:not output/assign:f {lead}
OK, the HDU associated with this index is not yet
tied to the file associated with the HDUList.  The only way
to get the file object is to check each of the HDU's in the
list until we find the one associated with the file.

## HDUList.__copy__ {doc}

        Return a shallow copy of an HDUList.

        Returns
        -------
        copy : `HDUList`
            A shallow copy of this `HDUList` object.

        

## HDUList.copy {lead}
Syntactic sugar for `__copy__()` magic method

## HDUList.pop {doc}
Remove an item from the list and return it.

        Parameters
        ----------
        index : int, str, tuple of (string, int), optional
            An integer value of ``index`` indicates the position from which
            ``pop()`` removes and returns an HDU. A string value or a tuple
            of ``(string, int)`` functions as a key for identifying the
            HDU to be removed and returned. If ``key`` is a tuple, it is
            of the form ``(key, ver)`` where ``ver`` is an ``EXTVER``
            value that must match the HDU being searched for.

            If the key is ambiguous (e.g. there are multiple 'SCI' extensions)
            the first match is returned.  For a more precise match use the
            ``(name, ver)`` pair.

            If even the ``(name, ver)`` pair is ambiguous the numeric index
            must be used to index the duplicate HDU.

        Returns
        -------
        hdu : BaseHDU
            The HDU object at position indicated by ``index`` or having name
            and version specified by ``index``.
        

## HDUList.pop#call:self.readall {lead}
Make sure that HDUs are loaded before attempting to pop

## HDUList.insert {doc}

        Insert an HDU into the `HDUList` at the given ``index``.

        Parameters
        ----------
        index : int
            Index before which to insert the new HDU.

        hdu : BaseHDU
            The HDU object to insert
        

## HDUList.insert#if:index == 0 or num_hdus == 0/if:num_hdus != 0/if:isinstance(self[0], GroupsHDU) {lead}
We are inserting a new Primary HDU so we need to
make the current Primary HDU into an extension HDU.

## HDUList.insert#if:index == 0 or num_hdus == 0/if:num_hdus != 0/call:super().insert {lead}
Insert it into position 1, then delete HDU at position 0.

## HDUList.insert#if:index == 0 or num_hdus == 0/if:not isinstance(hdu, (PrimaryHDU, _NonstandardHDU))/if:isinstance(hdu, ImageHDU) {lead}
You passed in an Extension HDU but we need a Primary HDU.
If you provided an ImageHDU then we can convert it to
a primary HDU and use that.

## HDUList.insert#if:index == 0 or num_hdus == 0/if:not isinstance(hdu, (PrimaryHDU, _NonstandardHDU))/if:isinstance(hdu, ImageHDU)/else/assign:phdu {lead}
You didn't provide an ImageHDU so we create a
simple Primary HDU and append that first before
we append the new Extension HDU.

## HDUList.insert#if:index == 0 or num_hdus == 0/else/if:isinstance(hdu, PrimaryHDU)/assign:hdu {lead}
You passed a Primary HDU but we need an Extension HDU
so create an Extension HDU from the input Primary HDU.

## HDUList.insert#call:self.update_extend {lead}
make sure the EXTEND keyword is in primary HDU if there is extension

## HDUList.append {doc}

        Append a new HDU to the `HDUList`.

        Parameters
        ----------
        hdu : BaseHDU
            HDU to add to the `HDUList`.
        

## HDUList.append#if:len(self) > 0/if:isinstance(hdu, PrimaryHDU)/assign:hdu {lead}
You passed a Primary HDU but we need an Extension HDU
so create an Extension HDU from the input Primary HDU.
TODO: This isn't necessarily sufficient to copy the HDU;
_header_offset and friends need to be copied too.

## HDUList.append#if:len(self) > 0/else/if:not isinstance(hdu, (PrimaryHDU, _NonstandardHDU))/if:isinstance(hdu, ImageHDU) {lead}
You passed in an Extension HDU but we need a Primary
HDU.
If you provided an ImageHDU then we can convert it to
a primary HDU and use that.

## HDUList.append#if:len(self) > 0/else/if:not isinstance(hdu, (PrimaryHDU, _NonstandardHDU))/if:isinstance(hdu, ImageHDU)/else/assign:phdu {lead}
You didn't provide an ImageHDU so we create a
simple Primary HDU and append that first before
we append the new Extension HDU.

## HDUList.append#call:self.update_extend {lead}
make sure the EXTEND keyword is in primary HDU if there is extension

## HDUList.index_of {doc}

        Get the index of an HDU from the `HDUList`.

        Parameters
        ----------
        key : int, str, tuple of (string, int) or BaseHDU
            The key identifying the HDU.  If ``key`` is a tuple, it is of the
            form ``(name, ver)`` where ``ver`` is an ``EXTVER`` value that must
            match the HDU being searched for.

            If the key is ambiguous (e.g. there are multiple 'SCI' extensions)
            the first match is returned.  For a more precise match use the
            ``(name, ver)`` pair.

            If even the ``(name, ver)`` pair is ambiguous (it shouldn't be
            but it's not impossible) the numeric index must be used to index
            the duplicate HDU.

            When ``key`` is an HDU object, this function returns the
            index of that HDU object in the ``HDUList``.

        Returns
        -------
        index : int
            The index of the HDU in the `HDUList`.

        Raises
        ------
        ValueError
            If ``key`` is an HDU object and it is not found in the ``HDUList``.
        KeyError
            If an HDU specified by the ``key`` that is an extension number,
            extension name, or a tuple of extension name and version is not
            found in the ``HDUList``.

        

## HDUList.index_of#for:idx, hdu in enumerate(self)/if:(name == _key or (_key == "PRIMARY" and idx == 0)) and ( _ver is None or _ver == hdu.ver ) {lead}
'PRIMARY' should always work as a reference to the first HDU

## HDUList._positive_index_of {doc}

        Same as index_of, but ensures always returning a positive index
        or zero.

        (Really this should be called non_negative_index_of but it felt
        too long.)

        This means that if the key is a negative integer, we have to
        convert it to the corresponding positive index.  This means
        knowing the length of the HDUList, which in turn means loading
        all HDUs.  Therefore using negative indices on HDULists is inherently
        inefficient.
        

## HDUList.readall {doc}

        Read data of all HDUs into memory.
        

## HDUList.flush {doc}

        Force a write of the `HDUList` back to the file (for append and
        update modes only).

        Parameters
        ----------
        output_verify : str
            Output verification option.  Must be one of ``"fix"``,
            ``"silentfix"``, ``"ignore"``, ``"warn"``, or
            ``"exception"``.  May also be any combination of ``"fix"`` or
            ``"silentfix"`` with ``"+ignore"``, ``+warn``, or ``+exception"
            (e.g. ``"fix+warn"``).  See :ref:`astropy:verify` for more info.

        verbose : bool
            When `True`, print verbose messages
        

## HDUList.flush#if:save_backup and self._file.mode in ("append", "update")/if:os.path.exists(filename)/assign:backup {lead}
The the file doesn't actually exist anymore for some reason
then there's no point in trying to make a backup

## HDUList.flush#if:self._file.mode in ("append", "ostream")/for:hdu in self/if:hdu._new {lead}
only append HDU's which are "new"

## HDUList.update_extend {doc}

        Make sure that if the primary header needs the keyword ``EXTEND`` that
        it has it and it is correct.
        

## HDUList.update_extend#if:not isinstance(self[0], PrimaryHDU)/return {lead}
A PrimaryHDU will be automatically inserted at some point, but it
might not have been added yet

## HDUList.writeto {doc}

        Write the `HDUList` to a new file.

        Parameters
        ----------
        fileobj : str, file-like or `pathlib.Path`
            File to write to.  If a file object, must be opened in a
            writeable mode.

        output_verify : str
            Output verification option.  Must be one of ``"fix"``,
            ``"silentfix"``, ``"ignore"``, ``"warn"``, or
            ``"exception"``.  May also be any combination of ``"fix"`` or
            ``"silentfix"`` with ``"+ignore"``, ``+warn``, or ``+exception"
            (e.g. ``"fix+warn"``).  See :ref:`astropy:verify` for more info.

        overwrite : bool, optional
            If ``True``, overwrite the output file if it exists. Raises an
            ``OSError`` if ``False`` and the output file exists. Default is
            ``False``.

        checksum : bool
            When `True` adds both ``DATASUM`` and ``CHECKSUM`` cards
            to the headers of all HDU's written to the file.
        

## HDUList.writeto#call:self.update_extend {lead}
make sure the EXTEND keyword is there if there is extension

## HDUList.writeto#assign:closed {lead}
make note of whether the input file object is already open, in which
case we should not close it after writing (that should be the job
of the caller)

## HDUList.writeto#assign:fileobj {lead}
This can accept an open file object that's open to write only, or in
append/update modes but only if the file doesn't exist.

## HDUList.close {doc}

        Close the associated FITS file and memmap object, if any.

        Parameters
        ----------
        output_verify : str
            Output verification option.  Must be one of ``"fix"``,
            ``"silentfix"``, ``"ignore"``, ``"warn"``, or
            ``"exception"``.  May also be any combination of ``"fix"`` or
            ``"silentfix"`` with ``"+ignore"``, ``+warn``, or ``+exception"
            (e.g. ``"fix+warn"``).  See :ref:`astropy:verify` for more info.

        verbose : bool
            When `True`, print out verbose messages.

        closed : bool
            When `True`, close the underlying file object.
        

## HDUList.close#try/finally/for:hdu in self {lead}
Give individual HDUs an opportunity to do on-close cleanup

## HDUList.info {doc}

        Summarize the info of the HDUs in this `HDUList`.

        Note that this function prints its results to the console---it
        does not return a value.

        Parameters
        ----------
        output : file-like or bool, optional
            A file-like object to write the output to.  If `False`, does not
            output to a file and instead returns a list of tuples representing
            the HDU info.  Writes to ``sys.stdout`` by default.
        

## HDUList.filename {doc}

        Return the file name associated with the HDUList object if one exists.
        Otherwise returns None.

        Returns
        -------
        filename : str
            A string containing the file name associated with the HDUList
            object if an association exists.  Otherwise returns None.

        

## HDUList._readfrom {doc}

        Provides the implementations from HDUList.fromfile and
        HDUList.fromstring, both of which wrap this method, as their
        implementations are largely the same.
        

## HDUList._readfrom#if:fileobj is not None/if:not isinstance(fileobj, _File)/assign:fileobj {lead}
instantiate a FITS file object (ffo)

## HDUList._readfrom#if:fileobj is not None/assign:mode {lead}
The Astropy mode is determined by the _File initializer if the
supplied mode was None

## HDUList._readfrom#if:fileobj is not None/else/if:mode is None/assign:mode {lead}
The default mode

## HDUList._readfrom#if:fileobj is not None/else/assign:hdulist/arg:file {post}
This method is currently only called from HDUList.fromstring and
HDUList.fromfile.  If fileobj is None then this must be the
fromstring case; the data type of ``data`` will be checked in the
_BaseHDU.fromstring call.

## HDUList._readfrom#if:not ignore_missing_simple and hdulist._file and hdulist._file.mode != "ostream" and hdulist._file.size > 0/assign:simple {lead}
FITS signature is supposed to be in the first 30 bytes, but to
allow reading various invalid files we will check in the first
card (80 bytes).

## HDUList._readfrom#if:not ignore_missing_simple and hdulist._file and hdulist._file.mode != "ostream" and hdulist._file.size > 0/if:not match_sig/assign:match_sig_relaxed {lead}
Check the SIMPLE card is there but not written correctly

## HDUList._readfrom#assign:hdulist._open_kwargs {lead}
Store additional keyword args that were passed to fits.open

## HDUList._readfrom#if:fileobj is not None and fileobj.writeonly/return {lead}
Output stream--not interested in reading/parsing
the HDUs--just writing to the output file

## HDUList._readfrom#assign:read_one {lead}
Make sure at least the PRIMARY HDU can be read

## HDUList._readfrom#if:not read_one and mode in ("readonly", "denywrite") {lead}
If we're trying to read only and no header units were found,
raise an exception

## HDUList._readfrom#if:not read_one and mode in ("readonly", "denywrite")/if:hdulist._file.close_on_error {lead}
Close the file if necessary (issue #6168)

## HDUList._readfrom#if:not lazy_load_hdus or kwargs.get("checksum") is True/while:hdulist._read_next_hdu() {lead}
Go ahead and load all HDUs

## HDUList._readfrom#assign:hdulist._resize {lead}
initialize/reset attributes to be used in "update/append" mode

## HDUList._try_while_unread_hdus {doc}

        Attempt an operation that accesses an HDU by index/name
        that can fail if not all HDUs have been read yet.  Keep
        reading HDUs until the operation succeeds or there are no
        more HDUs to read.
        

## HDUList._read_next_hdu {doc}

        Lazily load a single HDU from the fileobj or data string the `HDUList`
        was opened from, unless no further HDUs are found.

        Returns True if a new HDU was loaded, or False otherwise.
        

## HDUList._read_next_hdu#try/try {lead}
read all HDUs

## HDUList._read_next_hdu#try/try/if:fileobj is not None/try/if:len(self) > 0 {lead}
Make sure we're back to the end of the last read
HDU

## HDUList._read_next_hdu#try/try/if:fileobj is not None/try/except:OSError/if:self._file.close_on_error {lead}
Close the file: see
https://github.com/astropy/astropy/issues/6168


## HDUList._read_next_hdu#try/try/if:len(self) == 1/call:self.update_extend {lead}
Check for an extension HDU and update the EXTEND
keyword of the primary HDU accordingly

## HDUList._read_next_hdu#try/try/except:(VerifyError, ValueError) {lead}
check in the case there is extra space after the last HDU or
corrupted HDU

## HDUList._verify#if:len(self) > 0 and (not isinstance(self[0], PrimaryHDU)) and (not isinstance(self[0], _NonstandardHDU)) {lead}
the first (0th) element must be a primary HDU

## HDUList._verify#for:idx, hdu in enumerate(self) {lead}
each element calls their own verify

## HDUList._flush_update {doc}
Implements flushing changes to a file in update mode.

## HDUList._flush_update#for:hdu in self/call:hdu._prewriteto {lead}
Need to all _prewriteto() for each HDU first to determine if
resizing will be necessary

## HDUList._flush_update#try/if:self._resize or self._file.compression {lead}
if the HDUList is resized, need to write out the entire contents of
the hdulist to the file.

## HDUList._flush_update#try/if:self._resize or self._file.compression/else/for:hdu in self {lead}
if not resized, update in place

## HDUList._flush_update#try/for:hdu in self {lead}
reset the modification attributes after updating

## HDUList._flush_resize {doc}

        Implements flushing changes in update mode when parts of one or more HDU
        need to be resized.
        

## HDUList._flush_resize#if:not self._file.file_like/if:self._file.compression == "gzip" {lead}
The underlying file is an actual file object.  The HDUList is
resized, so we need to write it to a tmp file, delete the
original file, and rename the tmp file to the original file.

## HDUList._flush_resize#if:not self._file.file_like/with:self.fromfile(new_file, mode="append")/if:sys.platform.startswith("win")/assign:mmaps {lead}
Collect a list of open mmaps to the data; this well be
used later.  See below.

## HDUList._flush_resize#if:not self._file.file_like/if:sys.platform.startswith("win")~1/for:idx, mmap, arr in mmaps {lead}
Close all open mmaps to the data.  This is only necessary on
Windows, which will not allow a file to be renamed or deleted
until all handles to that file have been closed.

## HDUList._flush_resize#if:not self._file.file_like/call:os.rename {lead}
reopen the renamed new file with "update" mode

## HDUList._flush_resize#if:not self._file.file_like/for:hdu in self/if:hdu._has_data and _get_array_mmap(hdu.data) is not None {lead}
Need to update the _file attribute and close any open mmaps
on each HDU

## HDUList._flush_resize#if:not self._file.file_like/if:sys.platform.startswith("win")~2/for:idx, mmap, arr in mmaps {lead}
On Windows, all the original data mmaps were closed above.
However, it's possible that the user still has references to
the old data which would no longer work (possibly even cause
a segfault if they try to access it).  This replaces the
buffers used by the original arrays with the buffers of mmap
arrays created from the new file.  This seems to work, but
it's a flaming hack and carries no guarantees that it won't
lead to odd behavior in practice.  Better to just not keep
references to data from files that had to be resized upon
flushing (on Windows--again, this is no problem on Linux).

## HDUList._flush_resize#if:not self._file.file_like/if:sys.platform.startswith("win")~2/for:idx, mmap, arr in mmaps/if:mmap is not None/with:warnings.catch_warnings() {lead}
https://github.com/numpy/numpy/issues/8628

## HDUList._flush_resize#if:not self._file.file_like/if:sys.platform.startswith("win")~2/del:mmaps {trail}
Just to be sure

## HDUList._flush_resize#if:not self._file.file_like/else/call:self.writeto {lead}
The underlying file is not a file object, it is a file like
object.  We can't write out to a file, we must update the file
like object in place.  To do this, we write out to a temporary
file, then delete the contents in our file like object, then
write the contents of the temporary file to the now empty file
like object.

## HDUList._flush_resize#if:not self._file.file_like/else/call:hdulist.close {lead}
Close the temporary file and delete it.

## HDUList._flush_resize#assign:self._resize {lead}
reset the resize attributes after updating

## HDUList._wasresized {doc}

        Determine if any changes to the HDUList will require a file resize
        when flushing the file.

        Side effect of setting the objects _resize attribute.
        

## HDUList._wasresized#if:not self._resize/for:hdu in self {lead}
determine if any of the HDU is resized

## HDUList._wasresized#if:not self._resize/for:hdu in self/assign:nbytes~1 {lead}
Header:

## HDUList._wasresized#if:not self._resize/for:hdu in self/if:not hdu._has_data {lead}
Data:
