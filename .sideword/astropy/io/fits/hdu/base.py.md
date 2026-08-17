---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see PYFITS.rst

## __all__#item:"InvalidHDUException" {lead}
classes

## InvalidHDUException {doc}

    A custom exception class used mainly to signal to _BaseHDU.__new__ that
    an HDU cannot possibly be considered valid, and must be assumed to be
    corrupted.
    

## _hdu_class_from_header {doc}

    Iterates through the subclasses of _BaseHDU and uses that class's
    match_header() method to determine which subclass to instantiate.

    It's important to be aware that the class hierarchy is traversed in a
    depth-last order.  Each match_header() should identify an HDU type as
    uniquely as possible.  Abstract types may choose to simply return False
    or raise NotImplementedError to be skipped.

    If any unexpected exceptions are raised while evaluating
    match_header(), the type is taken to be _CorruptedHDU.

    Used primarily by _BaseHDU._readfrom_internal and _BaseHDU._from_data to
    find an appropriate HDU class to use based on values in the header.
    

## _hdu_class_from_header#assign:klass {trail}
By default, if no subclasses are defined

## _hdu_class_from_header#if:header/for:c in reversed(list(itersubclasses(cls)))/try/if:not ( c.__module__.startswith("astropy.io.fits.") or c in cls._hdu_registry ) {lead}
HDU classes built into astropy.io.fits are always considered,
but extension HDUs must be explicitly registered

## _BaseHDU {lead}
TODO: Come up with a better __repr__ for HDUs (and for HDULists, for that
matter)

## _BaseHDU {doc}
Base class for all HDU (header data unit) classes.

## _BaseHDU._standard {lead}
This HDU type is part of the FITS standard

## _BaseHDU._padding_byte {lead}
Byte to use for padding out blocks

## _BaseHDU._header {lead}
_header uses a descriptor to delay the loading of the fits.Header object
until it is necessary.

## _BaseHDU._data_replaced {lead}
This internal variable is used to track whether the data attribute
still points to the same data array as when the HDU was originally
created (this does not track whether the data is actually the same
content-wise)

## _BaseHDU.__init_subclass__#assign:data_prop {lead}
Add the same data.deleter to all HDUs with a data property.
It's unfortunate, but there's otherwise no straightforward way
that a property can inherit setters/deleters of the property of the
same name on base classes.

## _BaseHDU.__init_subclass__.data {lead}
Don't do anything if the class has already explicitly
set the deleter for its data property

## _BaseHDU.__init_subclass__.data#if:self._file is not None and self._data_loaded {lead}
The deleter

## _BaseHDU.__init_subclass__.data#if:self._file is not None and self._data_loaded/assign:has_getrefcount {lead}
sys.getrefcount is CPython specific and not on PyPy.

## _BaseHDU.__init_subclass__.data#if:self._file is not None and self._data_loaded/del:self.__dict__["data"] {lead}
Manually delete *now* so that FITS_rec.__del__
cleanup can happen if applicable

## _BaseHDU.__init_subclass__.data#if:self._file is not None and self._data_loaded/if:has_getrefcount and data_refcount == 2 {lead}
Don't even do this unless the *only* reference to the
.data array was the one we're deleting by deleting
this attribute; if any other references to the array
are hanging around (perhaps the user ran ``data =
hdu.data``) don't even consider this:

## _BaseHDU.name~1#return {lead}
Convert the value to a string to be flexible in some pathological
cases (see ticket #96)

## _BaseHDU.fromstring {doc}

        Creates a new HDU object of the appropriate type from a string
        containing the HDU's entire header and, optionally, its data.

        Note: When creating a new HDU from a string without a backing file
        object, the data of that HDU may be read-only.  It depends on whether
        the underlying string was an immutable Python str/bytes object, or some
        kind of read-write memory buffer such as a `memoryview`.

        Parameters
        ----------
        data : str, bytearray, memoryview, ndarray
            A byte string containing the HDU's header and data.

        checksum : bool, optional
            Check the HDU's checksum and/or datasum.

        ignore_missing_end : bool, optional
            Ignore a missing end card in the header data.  Note that without the
            end card the end of the header may be ambiguous and resulted in a
            corrupt HDU.  In this case the assumption is that the first 2880
            block that does not begin with valid FITS header data is the
            beginning of the data.

        **kwargs : optional
            May consist of additional keyword arguments specific to an HDU
            type--these correspond to keywords recognized by the constructors of
            different HDU classes such as `PrimaryHDU`, `ImageHDU`, or
            `BinTableHDU`.  Any unrecognized keyword arguments are simply
            ignored.
        

## _BaseHDU.readfrom {doc}

        Read the HDU from a file.  Normally an HDU should be opened with
        :func:`open` which reads the entire HDU list in a FITS file.  But this
        method is still provided for symmetry with :func:`writeto`.

        Parameters
        ----------
        fileobj : file-like
            Input FITS file.  The file's seek pointer is assumed to be at the
            beginning of the HDU.

        checksum : bool
            If `True`, verifies that both ``DATASUM`` and ``CHECKSUM`` card
            values (when present in the HDU header) match the header and data
            of all HDU's in the file.

        ignore_missing_end : bool
            Do not issue an exception when opening a file that is missing an
            ``END`` card in the last header.
        

## _BaseHDU.readfrom#if:not isinstance(fileobj, _File) {lead}
TODO: Figure out a way to make it possible for the _File
constructor to be a noop if the argument is already a _File

## _BaseHDU.readfrom#call:fileobj.seek {lead}
If the checksum had to be checked the data may have already been read
from the file, in which case we don't want to seek relative

## _BaseHDU.writeto {doc}

        Write the HDU to a new file. This is a convenience method to
        provide a user easier output interface if only one HDU needs
        to be written to a file.

        Parameters
        ----------
        name : path-like or file-like
            Output FITS file.  If the file object is already opened, it must
            be opened in a writeable mode.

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
            to the header of the HDU when written to the file.
        

## _BaseHDU._from_data {doc}

        Instantiate the HDU object after guessing the HDU class from the
        FITS Header.
        

## _BaseHDU._readfrom_internal {doc}

        Provides the bulk of the internal implementation for readfrom and
        fromstring.

        For some special cases, supports using a header that was already
        created, and just using the input data for the actual array data.
        

## _BaseHDU._readfrom_internal#if:isinstance(data, _File)/if:header is None/try/assign:header_str, header {lead}
First we try to read the header with the fast parser
from _BasicHeader, which will read only the standard
8 character keywords to get the structural keywords
that are needed to build the HDU object.

## _BaseHDU._readfrom_internal#if:isinstance(data, _File)/if:header is None/try/except:Exception/call:data.seek {lead}
If the fast header parsing failed, then fallback to
the classic Header parser, which has better support
and reporting for the various issues that can be found
in the wild.

## _BaseHDU._readfrom_internal#if:isinstance(data, _File)/assign:data_offset {trail}
*after* reading the header

## _BaseHDU._readfrom_internal#if:isinstance(data, _File)/else/try/call:np.ndarray {lead}
Test that the given object supports the buffer interface by
ensuring an ndarray can be created from it

## _BaseHDU._readfrom_internal#assign:cls {lead}
Determine the appropriate arguments to pass to the constructor from
self._kwargs.  self._kwargs contains any number of optional arguments
that may or may not be valid depending on the HDU type

## _BaseHDU._readfrom_internal#if:Parameter.VAR_KEYWORD not in (x.kind for x in sig.parameters.values())/for:key in kwargs {lead}
If __init__ accepts arbitrary keyword arguments, then we can go
ahead and pass all keyword arguments; otherwise we need to delete
any that are invalid

## _BaseHDU._readfrom_internal#try/except:TypeError/if:isinstance(header, _BasicHeader) {lead}
This may happen because some HDU class (e.g. GroupsHDU) wants
to set a keyword on the header, which is not possible with the
_BasicHeader. While HDU classes should not need to modify the
header in general, sometimes this is needed to fix it. So in
this case we build a full Header and try again to create the
HDU object.

## _BaseHDU._readfrom_internal#assign:hdu._file {lead}
One of these may be None, depending on whether the data came from a
file or a string buffer--later this will be further abstracted

## _BaseHDU._readfrom_internal#assign:hdu._header_offset {trail}
beginning of the header area

## _BaseHDU._readfrom_internal#assign:hdu._data_offset {trail}
beginning of the data area

## _BaseHDU._readfrom_internal#assign:size {lead}
data area size, including padding

## _BaseHDU._readfrom_internal#if:isinstance(hdu._header, _BasicHeader)/del:hdu._header {lead}
Delete the temporary _BasicHeader.
We need to do this before an eventual checksum computation,
since it needs to modify temporarily the header

The header string is stored in the HDU._header_str attribute,
so that it can be used directly when we need to create the
classic Header object, without having to parse again the file.

## _BaseHDU._readfrom_internal#if:checksum and checksum != "remove" and isinstance(hdu, _ValidHDU) {lead}
Checksums are not checked on invalid HDU types

## _BaseHDU._get_raw_data {doc}

        Return raw array from either the HDU's memory buffer or underlying
        file.
        

## _BaseHDU._prewriteto {lead}
TODO: Rework checksum handling so that it's not necessary to add a
checksum argument here
TODO: The BaseHDU class shouldn't even handle checksums since they're
only implemented on _ValidHDU...

## _BaseHDU._prewriteto#call:self._update_checksum {lead}
Handle checksum

## _BaseHDU._update_pseudo_int_scale_keywords {doc}

        If the data is signed int 8, unsigned int 16, 32, or 64,
        add BSCALE/BZERO cards to header.
        

## _BaseHDU._update_pseudo_int_scale_keywords#if:self._has_data and self._standard and _is_pseudo_integer(self.data.dtype)/if:"TFIELDS" in self._header {lead}
CompImageHDUs need TFIELDS immediately after GCOUNT,
so BSCALE has to go after TFIELDS if it exists.

## _BaseHDU._update_checksum {doc}
Update the 'CHECKSUM' and 'DATASUM' keywords in the header (or
        keywords with equivalent semantics given by the ``checksum_keyword``
        and ``datasum_keyword`` arguments--see for example ``CompImageHDU``
        for an example of why this might need to be overridden).
        

## _BaseHDU._update_checksum#assign:modified {lead}
If the data is loaded it isn't necessarily 'modified', but we have no
way of knowing for sure

## _BaseHDU._postwriteto#if:self._has_data and self._standard and _is_pseudo_integer(self.data.dtype) {lead}
If data is unsigned integer 16, 32 or 64, remove the
BSCALE/BZERO cards

## _BaseHDU._writedata#if:self._data_loaded or self._data_needs_rescale/if:size > 0 and _pad_length(size) > 0 {lead}
pad the FITS data block
to avoid a bug in the lustre filesystem client, don't
write zero-byte objects

## _BaseHDU._writedata#if:self._data_loaded or self._data_needs_rescale/if:size > 0 and _pad_length(size) > 0/call:fileobj.write {lead}
TODO: Not that this is ever likely, but if for some odd
reason _padding_byte is > 0x80 this will fail; but really if
somebody's custom fits format is doing that, they're doing it
wrong and should be reprimanded harshly.

## _BaseHDU._writedata#if:self._data_loaded or self._data_needs_rescale/else/assign:size {lead}
The data has not been modified or does not need need to be
rescaled, so it can be copied, unmodified, directly from an
existing file or buffer

## _BaseHDU._writedata#call:fileobj.flush~2 {lead}
flush, to make sure the content is written

## _BaseHDU._writedata#return {lead}
return both the location and the size of the data area

## _BaseHDU._writedata_internal {doc}

        The beginning and end of most _writedata() implementations are the
        same, but the details of writing the data array itself can vary between
        HDU types, so that should be implemented in this method.

        Should return the size in bytes of the data written.
        

## _BaseHDU._writedata_direct_copy {doc}
Copies the data directly from one file/buffer to the new file.

        For now this is handled by loading the raw data from the existing data
        (including any padding) via a memory map or from an already in-memory
        buffer and using Numpy's existing file-writing facilities to write to
        the new file.

        If this proves too slow a more direct approach may be used.
        

## _BaseHDU._writeto {lead}
TODO: This is the start of moving HDU writing out of the _File class;
Though right now this is an internal private method (though still used by
HDUList, eventually the plan is to have this be moved into writeto()
somehow...

## _BaseHDU._writeto_internal#if:not inplace or self._new {lead}
For now fileobj is assumed to be a _File object

## _BaseHDU._writeto_internal#if:not inplace or self._new/if:self._new {lead}
Set the various data location attributes on newly-written HDUs

## _BaseHDU._writeto_internal#if:self._header._modified/call:self._file.seek {lead}
Seek to the original header location in the file

## _BaseHDU._writeto_internal#if:self._header._modified/assign:hdrloc, hdrsize {lead}
This should update hdrloc with he header location in the new file

## _BaseHDU._writeto_internal#if:self._header._modified/assign:datloc {lead}
If the data is to be written below with self._writedata, that
will also properly update the data location; but it should be
updated here too

## _BaseHDU._writeto_internal#if:self._header._modified/elif:copy/call:self._file.seek {lead}
Seek to the original header location in the file

## _BaseHDU._writeto_internal#if:self._header._modified/elif:copy/assign:hdrloc {lead}
Before writing, update the hdrloc with the current file position,
which is the hdrloc for the new file

## _BaseHDU._writeto_internal#if:self._header._modified/elif:copy/assign:datloc {lead}
The header size is unchanged, but the data location may be
different from before depending on if previous HDUs were resized

## _BaseHDU._writeto_internal#if:self._data_loaded/if:self.data is not None/if:copy or self._data_replaced {lead}
Seek through the array's bases for an memmap'd array; we
can't rely on the _File object to give us this info since
the user may have replaced the previous mmap'd array

## _BaseHDU._writeto_internal#if:self._data_loaded/if:self.data is not None/if:copy or self._data_replaced/assign:array_mmap {lead}
Of course, if we're copying the data to a new file
we don't care about flushing the original mmap;
instead just read it into the new file

## _BaseHDU._close#if:closed and self._data_loaded and _get_array_mmap(self.data) is not None {lead}
If the data was mmap'd, close the underlying mmap (this will
prevent any future access to the .data attribute if there are
not other references to it; if there are other references then
it is up to the user to clean those up

## _AllHDU {lead}
For backwards-compatibility, though nobody should have
been using this directly:

## register_hdu {lead}
For convenience...
TODO: register_hdu could be made into a class decorator which would be pretty
cool, but only once 2.6 support is dropped.

## _CorruptedHDU {doc}

    A Corrupted HDU class.

    This class is used when one or more mandatory `Card`s are
    corrupted (unparsable), such as the ``BITPIX``, ``NAXIS``, or
    ``END`` cards.  A corrupted HDU usually means that the data size
    cannot be calculated or the ``END`` card is not found.  In the case
    of a missing ``END`` card, the `Header` may also contain the binary
    data

    .. note::
       In future, it may be possible to decipher where the last block
       of the `Header` ends, but this task may be difficult when the
       extension is a `TableHDU` containing ASCII data.
    

## _CorruptedHDU.size {doc}

        Returns the size (in bytes) of the HDU's data part.
        

## _CorruptedHDU.size#if:self._buffer is not None {lead}
Note: On compressed files this might report a negative size; but the
file is corrupt anyways so I'm not too worried about it.

## _NonstandardHDU {doc}

    A Non-standard HDU class.

    This class is used for a Primary HDU when the ``SIMPLE`` Card has
    a value of `False`.  A non-standard HDU comes from a file that
    resembles a FITS file but departs from the standards in some
    significant way.  One example would be files where the numbers are
    in the DEC VAX internal storage format rather than the standard
    FITS most significant byte first.  The header for this HDU should
    be valid.  The data for this HDU is read from the file as a byte
    stream that begins at the first byte after the header ``END`` card
    and continues until the end of the file.
    

## _NonstandardHDU.match_header {doc}

        Matches any HDU that has the 'SIMPLE' keyword but is not a standard
        Primary or Groups HDU.
        

## _NonstandardHDU.match_header#assign:card {lead}
The SIMPLE keyword must be in the first card

## _NonstandardHDU.match_header#if:card.keyword == "SIMPLE" {lead}
The check that 'GROUPS' is missing is a bit redundant, since the
match_header for GroupsHDU will always be called before this one.

## _NonstandardHDU.size {doc}

        Returns the size (in bytes) of the HDU's data part.
        

## _NonstandardHDU._writedata {doc}

        Differs from the base class :class:`_writedata` in that it doesn't
        automatically add padding, and treats the data as a string of raw bytes
        instead of an array.
        

## _NonstandardHDU._writedata#if:self.data is not None/call:fileobj.flush {lead}
flush, to make sure the content is written

## _NonstandardHDU._writedata#return {lead}
return both the location and the size of the data area

## _NonstandardHDU.data {doc}

        Return the file data.
        

## _NonstandardHDU._verify#for:card in self._header.cards {lead}
verify each card

## _ValidHDU {doc}

    Base class for all HDUs which are not corrupted.
    

## _ValidHDU.__init__#if:header is not None and not isinstance(header, (Header, _BasicHeader))/raise:ValueError {lead}
TODO: Instead maybe try initializing a new Header object from
whatever is passed in as the header--there are various types
of objects that could work for this...

## _ValidHDU._checksum {lead}
NOTE:  private data members _checksum and _datasum are used by the
utility script "fitscheck" to detect missing checksums.

## _ValidHDU.match_header {doc}

        Matches any HDU that is not recognized as having either the SIMPLE or
        XTENSION keyword in its header's first card, but is nonetheless not
        corrupted.

        TODO: Maybe it would make more sense to use _NonstandardHDU in this
        case?  Not sure...
        

## _ValidHDU.size {doc}

        Size (in bytes) of the data portion of the HDU.
        

## _ValidHDU.filebytes {doc}

        Calculates and returns the number of bytes that this HDU will write to
        a file.
        

## _ValidHDU.filebytes#return {lead}
TODO: Fix this once new HDU writing API is settled on

## _ValidHDU.fileinfo {doc}

        Returns a dictionary detailing information about the locations
        of this HDU within any associated file.  The values are only
        valid after a read or write of the associated file with no
        intervening changes to the `HDUList`.

        Returns
        -------
        dict or None
            The dictionary details information about the locations of
            this HDU within an associated file.  Returns `None` when
            the HDU is not associated with a file.

            Dictionary contents:

            ========== ================================================
            Key        Value
            ========== ================================================
            file       File object associated with the HDU
            filemode   Mode in which the file was opened (readonly, copyonwrite,
                       update, append, ostream)
            hdrLoc     Starting byte location of header in file
            datLoc     Starting byte location of data block in file
            datSpan    Data size including padding
            ========== ================================================
        

## _ValidHDU.copy {doc}

        Make a copy of the HDU, both header and data are copied.
        

## _ValidHDU._verify#if:isinstance(self, ExtensionHDU) {lead}
Verify location and value of mandatory keywords.
Do the first card here, instead of in the respective HDU classes, so
the checking is in order, in case of required cards in wrong order.

## _ValidHDU._verify#if:naxis < 1000/for:keyword in self._header {lead}
Remove NAXISj cards where j is not in range 1, naxis inclusive.

## _ValidHDU._verify#if:"EXTNAME" in self._header {lead}
Verify that the EXTNAME keyword exists and is a string

## _ValidHDU._verify#for:card in self._header.cards {lead}
verify each card

## _ValidHDU.req_cards {lead}
TODO: Improve this API a little bit--for one, most of these arguments
could be optional

## _ValidHDU.req_cards {doc}

        Check the existence, location, and value of a required `Card`.

        Parameters
        ----------
        keyword : str
            The keyword to validate

        pos : int, callable
            If an ``int``, this specifies the exact location this card should
            have in the header.  Remember that Python is zero-indexed, so this
            means ``pos=0`` requires the card to be the first card in the
            header.  If given a callable, it should take one argument--the
            actual position of the keyword--and return `True` or `False`.  This
            can be used for custom evaluation.  For example if
            ``pos=lambda idx: idx > 10`` this will check that the keyword's
            index is greater than 10.

        test : callable
            This should be a callable (generally a function) that is passed the
            value of the given keyword and returns `True` or `False`.  This can
            be used to validate the value associated with the given keyword.

        fix_value : str, int, float, complex, bool, None
            A valid value for a FITS keyword to to use if the given ``test``
            fails to replace an invalid value.  In other words, this provides
            a default value to use as a replacement if the keyword's current
            value is invalid.  If `None`, there is no replacement value and the
            keyword is unfixable.

        option : str
            Output verification option.  Must be one of ``"fix"``,
            ``"silentfix"``, ``"ignore"``, ``"warn"``, or
            ``"exception"``.  May also be any combination of ``"fix"`` or
            ``"silentfix"`` with ``"+ignore"``, ``+warn``, or ``+exception"
            (e.g. ``"fix+warn"``).  See :ref:`astropy:verify` for more info.

        errlist : list
            A list of validation errors already found in the FITS file; this is
            used primarily for the validation system to collect errors across
            multiple HDUs and multiple calls to `req_cards`.

        Notes
        -----
        If ``pos=None``, the card can be anywhere in the header.  If the card
        does not exist, the new card will have the ``fix_value`` as its value
        when created.  Also check the card's value by using the ``test``
        argument.
        

## _ValidHDU.req_cards#if:_is_int(pos) {lead}
If pos is an int, insert at the given position (and convert it to a
lambda)

## _ValidHDU.req_cards#if:index is None {lead}
if the card does not exist

## _ValidHDU.req_cards#if:index is None/if:fixable/assign:card {lead}
use repr to accommodate both string and non-string types
Boolean is also OK in this constructor

## _ValidHDU.req_cards#if:index is None/else/if:pos is not None {lead}
if the supposed location is specified

## _ValidHDU.req_cards#if:index is None/else/if:test {lead}
if value checking is specified

## _ValidHDU.add_datasum {doc}

        Add the ``DATASUM`` card to this HDU with the value set to the
        checksum calculated for the data.

        Parameters
        ----------
        when : str, optional
            Comment string for the card that by default represents the
            time when the checksum was calculated

        datasum_keyword : str, optional
            The name of the header keyword to store the datasum value in;
            this is typically 'DATASUM' per convention, but there exist
            use cases in which a different keyword should be used

        Returns
        -------
        checksum : int
            The calculated datasum

        Notes
        -----
        For testing purposes, provide a ``when`` argument to enable the comment
        value in the card to remain consistent.  This will enable the
        generation of a ``CHECKSUM`` card with a consistent value.
        

## _ValidHDU.add_checksum {doc}

        Add the ``CHECKSUM`` and ``DATASUM`` cards to this HDU with
        the values set to the checksum calculated for the HDU and the
        data respectively.  The addition of the ``DATASUM`` card may
        be overridden.

        Parameters
        ----------
        when : str, optional
            comment string for the cards; by default the comments
            will represent the time when the checksum was calculated
        override_datasum : bool, optional
            add the ``CHECKSUM`` card only
        checksum_keyword : str, optional
            The name of the header keyword to store the checksum value in; this
            is typically 'CHECKSUM' per convention, but there exist use cases
            in which a different keyword should be used

        datasum_keyword : str, optional
            See ``checksum_keyword``

        Notes
        -----
        For testing purposes, first call `add_datasum` with a ``when``
        argument, then call `add_checksum` with a ``when`` argument and
        ``override_datasum`` set to `True`.  This will provide consistent
        comments for both cards and enable the generation of a ``CHECKSUM``
        card with a consistent value.
        

## _ValidHDU.add_checksum#if:not override_datasum/assign:data_cs {lead}
Calculate and add the data checksum to the header.

## _ValidHDU.add_checksum#if:not override_datasum/else/assign:data_cs {lead}
Just calculate the data checksum

## _ValidHDU.add_checksum#if:datasum_keyword in self._header {lead}
Add the CHECKSUM card to the header with a value of all zeros.

## _ValidHDU.verify_datasum {doc}

        Verify that the value in the ``DATASUM`` keyword matches the value
        calculated for the ``DATASUM`` of the current HDU data.

        Returns
        -------
        valid : int
            - 0 - failure
            - 1 - success
            - 2 - no ``DATASUM`` keyword present
        

## _ValidHDU.verify_datasum#if:"DATASUM" in self._header/if:datasum == int(self._header["DATASUM"])/else/return {lead}
Failed

## _ValidHDU.verify_checksum {doc}

        Verify that the value in the ``CHECKSUM`` keyword matches the
        value calculated for the current HDU CHECKSUM.

        Returns
        -------
        valid : int
            - 0 - failure
            - 1 - success
            - 2 - no ``CHECKSUM`` keyword present
        

## _ValidHDU.verify_checksum#if:"CHECKSUM" in self._header/if:checksum == self._header["CHECKSUM"]/else/return {lead}
Failed

## _ValidHDU._verify_checksum_datasum {doc}

        Verify the checksum/datasum values if the cards exist in the header.
        Simply displays warnings if either the checksum or datasum don't match.
        

## _ValidHDU._get_timestamp {doc}

        Return the current timestamp in ISO 8601 format, with microseconds
        stripped off.

        Ex.: 2007-05-30T19:05:11
        

## _ValidHDU._calculate_datasum {doc}

        Calculate the value for the ``DATASUM`` card in the HDU.
        

## _ValidHDU._calculate_datasum#if:not self._data_loaded/if:self.size > 0 {lead}
This is the case where the data has not been read from the file
yet.  We find the data in the file, read it, and calculate the
datasum.

## _ValidHDU._calculate_checksum {doc}

        Calculate the value of the ``CHECKSUM`` card in the HDU.
        

## _ValidHDU._calculate_checksum#assign:s~1 {lead}
Convert the header to bytes.

## _ValidHDU._calculate_checksum#assign:cs {lead}
Calculate the checksum of the Header and data.

## _ValidHDU._calculate_checksum#assign:s~2 {lead}
Encode the checksum into a string.

## _ValidHDU._calculate_checksum#assign:self._header[checksum_keyword]~2 {lead}
Return the header card value.

## _ValidHDU._compute_checksum {doc}

        Compute the ones-complement checksum of a sequence of bytes.

        Parameters
        ----------
        data
            a memory region to checksum

        sum32
            incremental checksum value from another region

        Returns
        -------
        ones complement checksum
        

## _ValidHDU._compute_checksum#for:i in range(0, len(data), blocklen)/assign:length/arg:blocklen {trail}
????

## _ValidHDU._compute_hdu_checksum {doc}

        Translated from FITS Checksum Proposal by Seaman, Pence, and Rots.
        Use uint32 literals as a hedge against type promotion to int64.

        This code should only be called with blocks of 2880 bytes
        Longer blocks result in non-standard checksums with carry overflow
        Historically,  this code *was* called with larger blocks and for that
        reason still needs to be for backward compatibility.
        

## _ValidHDU._MASK {lead}
_MASK and _EXCLUDE used for encoding the checksum value into a character
string.

## _ValidHDU._encode_byte {doc}

        Encode a single byte.
        

## _ValidHDU._char_encode {doc}

        Encodes the checksum ``value`` using the algorithm described
        in SPR section A.7.2 and returns it as a 16 character string.

        Parameters
        ----------
        value
            a checksum

        Returns
        -------
        ascii encoded checksum
        

## ExtensionHDU {doc}

    An extension HDU class.

    This class is the base class for the `TableHDU`, `ImageHDU`, and
    `BinTableHDU` classes.
    

## ExtensionHDU.match_header {doc}

        This class should never be instantiated directly.  Either a standard
        extension HDU type should be used for a specific extension, or
        NonstandardExtHDU should be used.
        

## ExtensionHDU.writeto {doc}

        Works similarly to the normal writeto(), but prepends a default
        `PrimaryHDU` are required by extension HDUs (which cannot stand on
        their own).
        

## ExtensionHDU._verify#assign:naxis {lead}
Verify location and value of mandatory keywords.

## _ExtensionHDU {lead}
For backwards compatibility, though this needs to be deprecated
TODO: Mark this as deprecated

## NonstandardExtHDU {doc}

    A Non-standard Extension HDU class.

    This class is used for an Extension HDU when the ``XTENSION``
    `Card` has a non-standard value.  In this case, Astropy can figure
    out how big the data is but not what it is.  The data for this HDU
    is read from the file as a byte stream that begins at the first
    byte after the header ``END`` card and continues until the
    beginning of the next header or the end of the file.
    

## NonstandardExtHDU.match_header {doc}

        Matches any extension HDU that is not one of the standard extension HDU
        types.
        

## NonstandardExtHDU.match_header#assign:standard_xtensions {lead}
A3DTABLE is not really considered a 'standard' extension, as it was
sort of the prototype for BINTABLE; however, since our BINTABLE
implementation handles A3DTABLE HDUs it is listed here.

## NonstandardExtHDU.match_header#return {lead}
The check that xtension is not one of the standard types should be
redundant.

## NonstandardExtHDU.data {doc}

        Return the file data.
        

## _NonstandardExtHDU {lead}
TODO: Mark this as deprecated
