---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see PYFITS.rst

## _ImageBaseHDU {doc}
FITS image HDU base class.

    Attributes
    ----------
    header
        image header

    data
        image data
    

## _ImageBaseHDU.__init__#if:data is DELAYED~1/if:header is None {lead}
Presumably if data is DELAYED then this HDU is coming from an
open file, and was not created in memory

## _ImageBaseHDU.__init__#if:data is DELAYED~1/if:header is None/raise:ValueError {lead}
this should never happen

## _ImageBaseHDU.__init__#if:data is DELAYED~1/else/if:isinstance(self, ExtensionHDU) {lead}
TODO: Some of this card manipulation should go into the
PrimaryHDU and GroupsHDU subclasses
construct a list of cards of minimal header

## _ImageBaseHDU.__init__#assign:bzero_in_header {lead}
Keep track of whether BZERO/BSCALE were set from the header so that
values for self._orig_bzero and self._orig_bscale can be set
properly, if necessary, once the data has been set.

## _ImageBaseHDU._axes {lead}
Save off other important values from the header needed to interpret
the image data

## _ImageBaseHDU._bitpix {lead}
Not supplying a default for BITPIX makes sense because BITPIX
is either in the header or should be determined from the dtype of
the data (which occurs when the data is set).

## _ImageBaseHDU._orig_bzero {lead}
These get set again below, but need to be set to sensible defaults
here.

## _ImageBaseHDU.__init__#if:"name" in kwargs and kwargs["name"] {lead}
Set the name attribute if it was provided (if this is an ImageHDU
this will result in setting the EXTNAME keyword of the header as
well)

## _ImageBaseHDU._modified {lead}
Set to True if the data or header is replaced, indicating that
update_header should be called

## _ImageBaseHDU._data_needs_rescale {lead}
This indicates that when the data is accessed or written out
to a new file it will need to be rescaled

## _ImageBaseHDU.__init__#if:data is DELAYED~2/else/assign:self.data {lead}
Setting data will update the header and set _bitpix, _bzero,
and _bscale to the appropriate BITPIX for the data, and always
sets _bzero=0 and _bscale=1.

## _ImageBaseHDU.__init__#if:data is DELAYED~2/else/assign:self._bitpix {lead}
Check again for BITPIX/BSCALE/BZERO in case they changed when the
data was assigned. This can happen, for example, if the input
data is an unsigned int numpy array.

## _ImageBaseHDU.__init__#if:data is DELAYED~2/else/assign:self._bzero {lead}
Do not provide default values for BZERO and BSCALE here because
the keywords will have been deleted in the header if appropriate
after scaling. We do not want to put them back in if they
should not be there.

## _ImageBaseHDU.__init__#if:not bzero_in_header {lead}
Handle case where there was no BZERO/BSCALE in the initial header
but there should be a BSCALE/BZERO now that the data has been set.

## _ImageBaseHDU.match_header {doc}

        _ImageBaseHDU is sort of an abstract class for HDUs containing image
        data (as opposed to table data) and should never be used directly.
        

## _ImageBaseHDU.section {doc}

        Access a section of the image array without loading the entire array
        into memory.  The :class:`Section` object returned by this attribute is
        not meant to be used directly by itself.  Rather, slices of the section
        return the appropriate slice of the data, and loads *only* that section
        into memory.

        Sections are useful for retrieving a small subset of data from a remote
        file that has been opened with the ``use_fsspec=True`` parameter.
        For example, you can use this feature to download a small cutout from
        a large FITS image hosted in the Amazon S3 cloud (see the
        :ref:`astropy:fits-cloud-files` section of the Astropy
        documentation for more details.)

        For local files, sections are mostly obsoleted by memmap support, but
        should still be used to deal with very large scaled images.

        Note that sections cannot currently be written to.  Moreover, any
        in-memory updates to the image's ``.data`` property may not be
        reflected in the slices obtained via ``.section``. See the
        :ref:`astropy:data-sections` section of the documentation for
        more details.
        

## _ImageBaseHDU.shape {doc}

        Shape of the image array--should be equivalent to ``self.data.shape``.
        

## _ImageBaseHDU.shape#return {lead}
Determine from the values read from the header

## _ImageBaseHDU.data~1 {doc}

        Image/array data as a `~numpy.ndarray`.

        Please remember that the order of axes on an Numpy array are opposite
        of the order specified in the FITS file.  For example for a 2D image
        the "rows" or y-axis are the first dimension, and the "columns" or
        x-axis are the second dimension.

        If the data is scaled using the BZERO and BSCALE parameters, this
        attribute returns the data scaled to its physical values unless the
        file was opened with ``do_not_scale_image_data=True``.
        

## _ImageBaseHDU.data~2#if:data is not None/if:not isinstance(data, np.ndarray) and not _is_dask_array(data)/try {lead}
Try to coerce the data into a numpy array--this will work, on
some level, for most objects

## _ImageBaseHDU.data~2#if:self.data is None/else/assign:self._bitpix {lead}
Set new values of bitpix, bzero, and bscale now, but wait to
revise original values until header is updated.

## _ImageBaseHDU.data~2#call:self.update_header {lead}
Update the header, including adding BZERO/BSCALE if new data is
unsigned. Does not change the values of self._bitpix,
self._orig_bitpix, etc.

## _ImageBaseHDU.data~2#assign:self._orig_bitpix {lead~1}
Keep _orig_bitpix as it was until header update is done, then
set it, to allow easier handling of the case of unsigned
integer data being converted to something else. Setting these here
is needed only for the case do_not_scale_image_data=True when
setting the data to unsigned int.

## _ImageBaseHDU.data~2#assign:self._orig_bitpix {lead~2}
If necessary during initialization, i.e. if BSCALE and BZERO were
not in the header but the data was unsigned, the attributes below
will be update in __init__.

## _ImageBaseHDU.data~2#return {lead}
returning the data signals to lazyproperty that we've already handled
setting self.__dict__['data']

## _ImageBaseHDU.update_header {doc}

        Update the header keywords to agree with the data.
        

## _ImageBaseHDU.update_header#if:not ( self._modified or self._header._modified or (self._has_data and self.shape != self.data.shape) )/return {lead}
Not likely that anything needs updating

## _ImageBaseHDU.update_header#call:self._header.set~1 {lead}
Update the BITPIX keyword and ensure it's in the correct
location in the header

## _ImageBaseHDU.update_header#if:self._has_data and self.shape != self.data.shape {lead}
If the data's shape has changed (this may have happened without our
noticing either via a direct update to the data.shape attribute) we
need to update the internal self._axes

## _ImageBaseHDU.update_header#if:"NAXIS" in self._header {lead}
Update the NAXIS keyword and ensure it's in the correct location in
the header

## _ImageBaseHDU.update_header#for:idx, axis in enumerate(self._axes) {lead}
TODO: This routine is repeated in several different classes--it
should probably be made available as a method on all standard HDU
types
add NAXISi if it does not exist

## _ImageBaseHDU.update_header#for:idx in range(len(self._axes) + 1, old_naxis + 1) {lead}
delete extra NAXISi's

## _ImageBaseHDU.update_header#call:self._update_pseudo_int_scale_keywords {lead}
Add BSCALE/BZERO to header if data is unsigned int.

## _ImageBaseHDU._update_header_scale_info {doc}

        Delete BSCALE/BZERO from header if necessary.
        

## _ImageBaseHDU._update_header_scale_info#param:self {post}
Note that _dtype_for_bitpix determines the dtype based on the
"original" values of bitpix, bscale, and bzero, stored in
self._orig_bitpix, etc. It contains the logic for determining which
special cases of BZERO/BSCALE, if any, are auto-detected as following
the FITS unsigned int convention.

## _ImageBaseHDU._update_header_scale_info#if:self._do_not_scale_image_data or ( self._orig_bzero == 0 and self._orig_bscale == 1 ) {lead}
Added original_was_unsigned with the intent of facilitating the
special case of do_not_scale_image_data=True and uint=True
eventually.
FIXME: unused, maybe it should be useful?
if self._dtype_for_bitpix() is not None:
    original_was_unsigned = self._dtype_for_bitpix().kind == 'u'
else:
    original_was_unsigned = False

## _ImageBaseHDU._update_header_scale_info#if:dtype is not None and dtype.kind == "u" and (self._scale_back or self._scale_back is None)/return {lead}
Data is pseudo-unsigned integers, and the scale_back option
was not explicitly set to False, so preserve all the scale
factors

## _ImageBaseHDU._update_header_scale_info#for:keyword in ["BSCALE", "BZERO"]/try/call:self._header.append {lead}
Since _update_header_scale_info can, currently, be called
*after* _prewriteto(), replace these with blank cards so
the header size doesn't change

## _ImageBaseHDU.scale {doc}

        Scale image data by using ``BSCALE``/``BZERO``.

        Call to this method will scale `data` and update the keywords of
        ``BSCALE`` and ``BZERO`` in the HDU's header.  This method should only
        be used right before writing to the output file, as the data will be
        scaled and is therefore not very usable after the call.

        Parameters
        ----------
        type : str, optional
            destination data type, use a string representing a numpy
            dtype name, (e.g. ``'uint8'``, ``'int16'``, ``'float32'``
            etc.).  If is `None`, use the current data type.

        option : str, optional
            How to scale the data: ``"old"`` uses the original ``BSCALE`` and
            ``BZERO`` values from when the data was read/created (defaulting to
            1 and 0 if they don't exist). For integer data only, ``"minmax"``
            uses the minimum and maximum of the data to scale. User-specified
            ``bscale``/``bzero`` values always take precedence.

        bscale, bzero : int, optional
            User-specified ``BSCALE`` and ``BZERO`` values
        

## _ImageBaseHDU.scale#call:self._scale_internal {lead}
Disable blank support for now

## _ImageBaseHDU._scale_internal {doc}

        This is an internal implementation of the `scale` method, which
        also supports handling BLANK properly.

        TODO: This is only needed for fixing #3865 without introducing any
        public API changes.  We should support BLANK better when rescaling
        data, and when that is added the need for this internal interface
        should go away.

        Note: the default of ``blank=0`` merely reflects the current behavior,
        and is not necessarily a deliberate choice (better would be to disallow
        conversion of floats to ints without specifying a BLANK if there are
        NaN/inf values).
        

## _ImageBaseHDU._scale_internal#if:type is None {lead}
Determine the destination (numpy) data type

## _ImageBaseHDU._scale_internal#if:bscale is not None and bzero is not None {lead}
Determine how to scale the data
bscale and bzero takes priority

## _ImageBaseHDU._scale_internal#if:bscale is not None and bzero is not None/elif:option == "minmax" and not issubclass(_type, np.floating)/if:_type == np.uint8 {trail}
uint8 case

## _ImageBaseHDU._scale_internal#if:bscale is not None and bzero is not None/elif:option == "minmax" and not issubclass(_type, np.floating)/if:_type == np.uint8/else/assign:nbytes {lead}
throw away -2^N

## _ImageBaseHDU._scale_internal#if:_zero != 0 {lead}
Do the scaling

## _ImageBaseHDU._scale_internal#if:_zero != 0/if:_is_dask_array(self.data)/else/call:np.add {lead}
0.9.6.3 to avoid out of range error for BZERO = +32768
We have to explicitly cast _zero to prevent numpy from raising an
error when doing self.data -= zero, and we do this instead of
self.data = self.data - zero to avoid doubling memory usage.

## _ImageBaseHDU._scale_internal#if:blank is not None and issubclass(_type, np.integer) {lead}
Set blanks

## _ImageBaseHDU._scale_internal#if:blank is not None and issubclass(_type, np.integer)/assign:self.data[np.isnan(self.data)] {lead}
TODO: Perhaps check that the requested BLANK value fits in the
integer type being scaled to?

## _ImageBaseHDU._scale_internal#assign:self._bitpix {lead}
Update the BITPIX Card to match the data

## _ImageBaseHDU._scale_internal#assign:self._orig_bitpix {lead}
Since the image has been manually scaled, the current
bitpix/bzero/bscale now serve as the 'original' scaling of the image,
as though the original image has been completely replaced

## _ImageBaseHDU._verify#call:self.update_header {lead}
update_header can fix some things that would otherwise cause
verification to fail, so do that now...

## _ImageBaseHDU._verify_blank#if:self._blank is None {lead}
Probably not the best place for this (it should probably happen
in _verify as well) but I want to be able to raise this warning
both when the HDU is created and when written

## _ImageBaseHDU._verify_blank#if:not _is_int(self._blank) {lead}
TODO: Once the FITSSchema framewhere is merged these warnings
should be handled by the schema

## _ImageBaseHDU._prewriteto#if:not inplace and self._data_needs_rescale/assign:_ {lead}
Go ahead and load the scaled image data and update the header
with the correct post-rescaling headers

## _ImageBaseHDU._writedata_internal#if:self.data is None/else/if:sys.byteorder == "little" {lead}
Based on the system type, determine the byteorders that
would need to be swapped to get to big-endian output

## _ImageBaseHDU._writedata_internal#if:self.data is None/else/if:_is_pseudo_integer(self.data.dtype) {lead}
deal with unsigned integer 16, 32 and 64 data

## _ImageBaseHDU._writedata_internal#if:self.data is None/else/if:_is_pseudo_integer(self.data.dtype)/assign:output {lead}
Convert the unsigned array to signed

## _ImageBaseHDU._writedata_internal#if:self.data is None/else/if:should_swap/if:output.flags.writeable/else/call:fileobj.writearray {lead}
For read-only arrays, there is no way around making
a byteswapped copy of the data.

## _ImageBaseHDU._writeinternal_dask#if:_is_pseudo_integer(self.data.dtype) {lead}
deal with unsigned integer 16, 32 and 64 data

## _ImageBaseHDU._writeinternal_dask#if:should_swap/assign:output {lead}
NOTE: the inplace flag to byteswap needs to be False otherwise the array is
byteswapped in place every time it is computed and this affects
the input dask array.

## _ImageBaseHDU._writeinternal_dask#call:fileobj.seek~1 {lead}
Extend the file n_bytes into the future

## _ImageBaseHDU._writeinternal_dask#if:fileobj.fileobj_mode not in ("rb+", "wb+", "ab+")/assign:fp {lead}
Use another file handle if the current one is not in
read/write mode

## _ImageBaseHDU._writeinternal_dask#call:fileobj.seek~2 {lead}
On Windows closing the memmap causes the file pointer to return to 0, so
we need to go back to the end of the data (since padding may be written
after)

## _ImageBaseHDU._dtype_for_bitpix {doc}

        Determine the dtype that the data should be converted to depending on
        the BITPIX value in the header, and possibly on the BSCALE value as
        well.  Returns None if there should not be any change.
        

## _ImageBaseHDU._dtype_for_bitpix#if:self._uint and self._orig_bscale == 1 {lead}
Handle possible conversion to uints if enabled

## _ImageBaseHDU._dtype_for_bitpix#if:bitpix > 16 {trail}
scale integers to Float64

## _ImageBaseHDU._dtype_for_bitpix#if:bitpix > 16/elif:bitpix > 0 {trail}
scale integers to Float32

## _ImageBaseHDU._convert_pseudo_integer {doc}

        Handle "pseudo-unsigned" integers, if the user requested it.  Returns
        the converted data array if so; otherwise returns None.

        In this case case, we don't need to handle BLANK to convert it to NAN,
        since we can't do NaNs with integers, anyway, i.e. the user is
        responsible for managing blanks.
        

## _ImageBaseHDU._convert_pseudo_integer#if:dtype is not None and dtype.kind == "u" {lead}
bool(dtype) is always False--have to explicitly compare to None; this
caused a fair amount of hair loss

## _ImageBaseHDU._convert_pseudo_integer#if:dtype is not None and dtype.kind == "u"/assign:bits {lead}
Convert the input raw data into an unsigned integer array and
then scale the data adjusting for the value of BZERO.  Note that
we subtract the value of BZERO instead of adding because of the
way numpy converts the raw signed array into an unsigned array.

## _ImageBaseHDU._get_scaled_image_data {doc}

        Internal function for reading image data from a file and apply scale
        factors to it.  Normally this is used for the entire image, but it
        supports alternate offset/shape for Section support.
        

## _ImageBaseHDU._get_scaled_image_data#if:self._do_not_scale_image_data or ( self._orig_bzero == 0 and self._orig_bscale == 1 and self._blank is None )/return {lead}
No further conversion of the data is necessary

## _ImageBaseHDU._get_scaled_image_data#try/except:AttributeError {trail}
strict_memmap not set

## _ImageBaseHDU._get_scaled_image_data#if:data is None/assign:blanks {lead}
In these cases, we end up with floating-point arrays and have to
apply bscale and bzero. We may have to handle BLANK and convert
to NaN in the resulting floating-point arrays.
The BLANK keyword should only be applied for integer data (this
is checked in __init__ but it can't hurt to double check here)

## _ImageBaseHDU._get_scaled_image_data#if:data is None/if:self._blank is not None and self._bitpix > 0/if:blanks.sum() < len(blanks) / 8 {lead}
The size of blanks in bytes is the number of elements in
raw_data.flat.  However, if we use np.where instead we will
only use 8 bytes for each index where the condition is true.
So if the number of blank items is fewer than
len(raw_data.flat) / 8, using np.where will use less memory

## _ImageBaseHDU._get_scaled_image_data#if:data is None/if:new_dtype is not None/else {trail}
floating point cases

## _ImageBaseHDU._get_scaled_image_data#if:data is None/if:new_dtype is not None/else/if:self._file is not None and self._file.memmap/elif:not raw_data.flags.writeable/assign:data {lead}
create a writeable copy if needed

## _ImageBaseHDU._get_scaled_image_data#if:data is None/if:new_dtype is not None/else/if:self._file is not None and self._file.memmap/else {lead}
if not memmap, use the space already in memory

## _ImageBaseHDU._summary {doc}

        Summarize the HDU: name, dimensions, and formats.
        

## _ImageBaseHDU._summary#if:self._data_loaded {lead}
if data is touched, use data info.

## _ImageBaseHDU._summary#if:self._data_loaded/else/if:self.shape and all(self.shape)/assign:format {lead}
Only show the format if all the dimensions are non-zero
if data is not touched yet, use header info.

## _ImageBaseHDU._summary#assign:shape {lead}
Display shape in FITS-order

## _ImageBaseHDU._calculate_datasum {doc}

        Calculate the value for the ``DATASUM`` card in the HDU.
        

## _ImageBaseHDU._calculate_datasum#if:self._has_data/assign:d {lead}
We have the data to be used.

## _ImageBaseHDU._calculate_datasum#if:self._has_data/if:_is_pseudo_integer(self.data.dtype) {lead}
First handle the special case where the data is unsigned integer
16, 32 or 64

## _ImageBaseHDU._calculate_datasum#if:self._has_data/if:d.dtype.str[0] != ">" {lead}
Check the byte order of the data.  If it is little endian we
must swap it before calculating the datasum.

## _ImageBaseHDU._calculate_datasum#if:self._has_data/if:d.dtype.str[0] != ">"/if:d.flags.writeable/else/assign:d {lead}
If the data is not writeable, we just make a byteswapped
copy and don't bother changing it back after

## _ImageBaseHDU._calculate_datasum#if:self._has_data/if:byteswapped and not _is_pseudo_integer(self.data.dtype) {lead}
If the data was byteswapped in this method then return it to
its original little-endian order.

## _ImageBaseHDU._calculate_datasum#if:self._has_data/else/return {lead}
This is the case where the data has not been read from the file
yet.  We can handle that in a generic manner so we do it in the
base class.  The other possibility is that there is no data at
all.  This can also be handled in a generic manner.

## Section {doc}

    Class enabling subsets of ImageHDU data to be loaded lazily via slicing.

    Slices of this object load the corresponding section of an image array from
    the underlying FITS file, and applies any BSCALE/BZERO factors.

    Section slices cannot be assigned to, and modifications to a section are
    not saved back to the underlying file.

    See the :ref:`astropy:data-sections` section of the Astropy documentation
    for more details.
    

## Section.shape#return {lead}
Implementing `.shape` enables `astropy.nddata.Cutout2D` to accept
`ImageHDU.section` in place of `.data`.

## Section.__getitem__ {doc}
Returns a slice of HDU data specified by `key`.

        If the image HDU is backed by a file handle, this method will only read
        the chunks of the file needed to extract `key`, which is useful in
        situations where the file is located on a slow or remote file system
        (e.g., cloud storage).
        

## Section.__getitem__#if:not any(k is Ellipsis for k in key)/assign:key {lead}
We can always add a ... at the end, after making note of whether
to return a scalar.

## Section.__getitem__#assign:idx {lead}
Insert extra dimensions as needed.

## Section.__getitem__#for:idx in range(naxis) {lead}
Find all leading axes for which a single point is used.

## Section.__getitem__#for:jdx in range(idx + 1, naxis)/if:indx.npts == axis and indx.contiguous/assign:offset {lead}
The offset needs to multiply the length of all remaining axes

## Section.__getitem__#if:is_contiguous/assign:data {lead}
Note: the actual file read operations are delegated to
`util._array_from_file` via `ImageHDU._get_scaled_image_data`

## Section._getdata#for:idx, (key, axis) in enumerate(zip(keys, self.hdu.shape))/if:isinstance(key, slice)/elif:isiterable(key)/assign:ks {lead}
Handle both integer and boolean arrays.

## Section._getdata#for:idx, (key, axis) in enumerate(zip(keys, self.hdu.shape))/if:isinstance(key, slice)/elif:isiterable(key) {post}
This should always break at some point if _getdata is called.

## Section._getdata#if:any(isinstance(key, slice) or isiterable(key) for key in keys[idx + 1 :])/return {lead}
data contains multidimensional arrays; combine them.

## Section._getdata#if:any(isinstance(key, slice) or isiterable(key) for key in keys[idx + 1 :])/else/return {lead}
Only singleton dimensions remain; concatenate in a 1D array.

## PrimaryHDU {doc}

    FITS primary HDU class.
    

## PrimaryHDU.__init__ {doc}

        Construct a primary HDU.

        Parameters
        ----------
        data : array or ``astropy.io.fits.hdu.base.DELAYED``, optional
            The data in the HDU.

        header : `~astropy.io.fits.Header`, optional
            The header to be used (as a template).  If ``header`` is `None`, a
            minimal header will be provided.

        do_not_scale_image_data : bool, optional
            If `True`, image data is not scaled using BSCALE/BZERO values
            when read. (default: False)

        ignore_blank : bool, optional
            If `True`, the BLANK header keyword will be ignored if present.
            Otherwise, pixels equal to this value will be replaced with
            NaNs. (default: False)

        uint : bool, optional
            Interpret signed integer data where ``BZERO`` is the
            central value and ``BSCALE == 1`` as unsigned integer
            data.  For example, ``int16`` data with ``BZERO = 32768``
            and ``BSCALE = 1`` would be treated as ``uint16`` data.
            (default: True)

        scale_back : bool, optional
            If `True`, when saving changes to a file that contained scaled
            image data, restore the data to the original type and reapply the
            original BSCALE/BZERO values.  This could lead to loss of accuracy
            if scaling back to integer values after performing floating point
            operations on the data.  Pseudo-unsigned integers are automatically
            rescaled unless scale_back is explicitly set to `False`.
            (default: None)
        

## PrimaryHDU.__init__#if:header is None {lead}
insert the keywords EXTEND

## PrimaryHDU.match_header#return {lead}
Due to problems discussed in #5808, we cannot assume the 'GROUPS'
keyword to be True/False, have to check the value

## PrimaryHDU.update_header#if:"EXTEND" in self._header {lead}
Update the position of the EXTEND keyword if it already exists

## PrimaryHDU._verify#if:"EXTEND" in self._header {lead}
Verify location and value of mandatory keywords.
The EXTEND keyword is only mandatory if the HDU has extensions; this
condition is checked by the HDUList object.  However, if we already
have an EXTEND keyword check that its position is correct

## ImageHDU {doc}

    FITS image extension HDU class.
    

## ImageHDU.__init__ {doc}

        Construct an image HDU.

        Parameters
        ----------
        data : array
            The data in the HDU.

        header : `~astropy.io.fits.Header`
            The header to be used (as a template).  If ``header`` is
            `None`, a minimal header will be provided.

        name : str, optional
            The name of the HDU, will be the value of the keyword
            ``EXTNAME``.

        do_not_scale_image_data : bool, optional
            If `True`, image data is not scaled using BSCALE/BZERO values
            when read. (default: False)

        uint : bool, optional
            Interpret signed integer data where ``BZERO`` is the
            central value and ``BSCALE == 1`` as unsigned integer
            data.  For example, ``int16`` data with ``BZERO = 32768``
            and ``BSCALE = 1`` would be treated as ``uint16`` data.
            (default: True)

        scale_back : bool, optional
            If `True`, when saving changes to a file that contained scaled
            image data, restore the data to the original type and reapply the
            original BSCALE/BZERO values.  This could lead to loss of accuracy
            if scaling back to integer values after performing floating point
            operations on the data.  Pseudo-unsigned integers are automatically
            rescaled unless scale_back is explicitly set to `False`.
            (default: None)

        ver : int > 0 or None, optional
            The ver of the HDU, will be the value of the keyword ``EXTVER``.
            If not given or None, it defaults to the value of the ``EXTVER``
            card of the ``header`` or 1.
            (default: None)
        

## ImageHDU.__init__#param:ver {post}
This __init__ currently does nothing differently from the base class,
and is only explicitly defined for the docstring.

## ImageHDU._verify {doc}

        ImageHDU verify method.
        

## ImageHDU._verify#call:self.req_cards {lead}
PCOUNT must == 0, GCOUNT must == 1; the former is verified in
ExtensionHDU._verify, however ExtensionHDU._verify allows PCOUNT
to be >= 0, so we need to check it here

## _IndexInfo.__init__#if:_is_int(indx)/if:indx < 0 {trail}
support negative indexing
