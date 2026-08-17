---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}
This module implements the base CCDData class.

## _config_ccd_requires_unit {lead}
Global value which can turn on/off the unit requirements when creating a
CCDData. Should be used with care because several functions actually break
if the unit is None!

## _arithmetic {doc}
Decorator factory which temporarily disables the need for a unit when
    creating a new CCDData instance. The final result must have a unit.

    Parameters
    ----------
    op : function
        The function to apply. Supported are:

        - ``np.add``
        - ``np.subtract``
        - ``np.multiply``
        - ``np.true_divide``

    Notes
    -----
    Should only be used on CCDData ``add``, ``subtract``, ``divide`` or
    ``multiply`` because only these methods from NDArithmeticMixin are
    overwritten.
    

## _arithmetic.decorator.inner#assign:_config_ccd_requires_unit~2 {lead}
Wrap it again as CCDData so it checks the final unit.

## CCDData.__init__#if:_config_ccd_requires_unit and self.unit is None {lead}
Check if a unit is set. This can be temporarily disabled by the
_CCDDataUnit contextmanager.

## CCDData._slice_wcs {doc}

        Override the WCS slicing behaviour so that the wcs attribute continues
        to be an `astropy.wcs.WCS`.
        

## CCDData.to_hdu {doc}
Creates an HDUList object from a CCDData object.

        Parameters
        ----------
        hdu_mask, hdu_uncertainty, hdu_flags, hdu_psf : str or None, optional
            If it is a string append this attribute to the HDUList as
            `~astropy.io.fits.ImageHDU` with the string as extension name.
            Flags are not supported at this time. If ``None`` this attribute
            is not appended.
            Default is ``'MASK'`` for mask, ``'UNCERT'`` for uncertainty,
            ``'PSFIMAGE'`` for psf, and `None` for flags.

        wcs_relax : bool
            Value of the ``relax`` parameter to use in converting the WCS to a
            FITS header using `~astropy.wcs.WCS.to_header`. The common
            ``CTYPE`` ``RA---TAN-SIP`` and ``DEC--TAN-SIP`` requires
            ``relax=True`` for the ``-SIP`` part of the ``CTYPE`` to be
            preserved.

        key_uncertainty_type : str, optional
            The header key name for the class name of the uncertainty (if any)
            that is used to store the uncertainty type in the uncertainty hdu.
            Default is ``UTYPE``.

            .. versionadded:: 3.1

        as_image_hdu : bool
            If this option is `True`, the first item of the returned
            `~astropy.io.fits.HDUList` is a `~astropy.io.fits.ImageHDU`, instead
            of the default `~astropy.io.fits.PrimaryHDU`.

        Raises
        ------
        ValueError
            - If ``self.mask`` is set but not a `numpy.ndarray`.
            - If ``self.uncertainty`` is set but not a astropy uncertainty type.
            - If ``self.uncertainty`` is set but has another unit then
              ``self.data``.

        NotImplementedError
            Saving flags is not supported.

        Returns
        -------
        hdulist : `~astropy.io.fits.HDUList`
        

## CCDData.to_hdu#if:isinstance(self.header, fits.Header)/assign:header {lead}
Copy here so that we can modify the HDU header by adding WCS
information without changing the header of the CCDData object.

## CCDData.to_hdu#if:isinstance(self.header, fits.Header)/else/assign:dummy_ccd {lead}
Because _insert_in_metadata_fits_safe is written as a method
we need to create a dummy CCDData instance to hold the FITS
header we are constructing. This probably indicates that
_insert_in_metadata_fits_safe should be rewritten in a more
sensible way...

## CCDData.to_hdu#if:self.wcs/assign:wcs_header {lead}
Simply extending the FITS header with the WCS can lead to
duplicates of the WCS keywords; iterating over the WCS
header should be safer.

Turns out if I had read the io.fits.Header.extend docs more
carefully, I would have realized that the keywords exist to
avoid duplicates and preserve, as much as possible, the
structure of the commentary cards.

Note that until astropy/astropy#3967 is closed, the extend
will fail if there are comment cards in the WCS header but
not header.

## CCDData.to_hdu#if:hdu_mask and self.mask is not None/if:not hasattr(self.mask, "shape") {lead}
Always assuming that the mask is a np.ndarray (check that it has
a 'shape').

## CCDData.to_hdu#if:hdu_mask and self.mask is not None/assign:hduMask {lead}
Convert boolean mask to uint since io.fits cannot handle bool.

## CCDData.to_hdu#if:hdu_uncertainty and self.uncertainty is not None/assign:uncertainty_cls {lead}
We need to save some kind of information which uncertainty was
used so that loading the HDUList can infer the uncertainty type.
No idea how this can be done so only allow StdDevUncertainty.

## CCDData.to_hdu#if:hdu_uncertainty and self.uncertainty is not None/if:hasattr(self.uncertainty, "unit") and self.uncertainty.unit is not None {lead}
Assuming uncertainty is an StdDevUncertainty save just the array
this might be problematic if the Uncertainty has a unit differing
from the data so abort for different units. This is important for
astropy > 1.2

## CCDData.to_hdu#if:hdu_psf and self.psf is not None/assign:hdu_psf {lead}
The PSF is an image, so write it as a separate ImageHDU.

## CCDData.copy {doc}

        Return a copy of the CCDData object.
        

## CCDData._insert_in_metadata_fits_safe {doc}

        Insert key/value pair into metadata in a way that FITS can serialize.

        Parameters
        ----------
        key : str
            Key to be inserted in dictionary.

        value : str or None
            Value to be inserted.

        Notes
        -----
        This addresses a shortcoming of the FITS standard. There are length
        restrictions on both the ``key`` (8 characters) and ``value`` (72
        characters) in the FITS standard. There is a convention for handling
        long keywords and a convention for handling long values, but the
        two conventions cannot be used at the same time.

        This addresses that case by checking the length of the ``key`` and
        ``value`` and, if necessary, shortening the key.
        

## CCDData.known_invalid_fits_unit_strings {lead}
A dictionary mapping "known" invalid fits unit

## _KEEP_THESE_KEYWORDS_IN_HEADER {lead}
These need to be importable by the tests...

## _generate_wcs_and_update_header {doc}

    Generate a WCS object from a header and remove the WCS-specific
    keywords from the header.

    Parameters
    ----------
    hdr : astropy.io.fits.header or other dict-like

    Returns
    -------
    new_header, wcs
    

## _generate_wcs_and_update_header#try {lead}
Try constructing a WCS object.

## _generate_wcs_and_update_header#try/except:Exception/call:log.info {lead}
Normally WCS only raises Warnings and doesn't fail but in rare
cases (malformed header) it could fail...

## _generate_wcs_and_update_header#if:not wcs.wcs.ctype[0] {lead}
Test for success by checking to see if the wcs ctype has a non-empty
value, return None for wcs if ctype is empty.

## _generate_wcs_and_update_header#assign:new_hdr {post}
If the keywords below are in the header they are also added to WCS.
It seems like they should *not* be removed from the header, though.

## _generate_wcs_and_update_header#if:(_PCs & set(wcs_header)) and (_CDs & set(new_hdr)) {lead}
Check that this does not result in an inconsistent header WCS if the WCS
is converted back to a header.

## _generate_wcs_and_update_header#if:(_PCs & set(wcs_header)) and (_CDs & set(new_hdr))/for:cd in _CDs {lead}
The PCi_j representation is used by the astropy.wcs object,
so CDi_j keywords were not removed from new_hdr. Remove them now.

## _generate_wcs_and_update_header#if:wcs.sip is not None {lead~1}
The other case -- CD in the header produced by astropy.wcs -- should
never happen based on [1], which computes the matrix in PC form.
[1]: https://github.com/astropy/astropy/blob/1cf277926d3598dd672dd528504767c37531e8c9/cextern/wcslib/C/wcshdr.c#L596

The test test_ccddata.test_wcs_keyword_removal_for_wcs_test_files() does
check for the possibility that both PC and CD are present in the result
so if the implementation of to_header changes in wcslib in the future
then the tests should catch it, and then this code will need to be
updated.

## _generate_wcs_and_update_header#if:wcs.sip is not None {lead~2}
We need to check for any SIP coefficients that got left behind if the
header has SIP.

## fits_ccddata_reader {doc}

    Generate a CCDData object from a FITS file.

    Parameters
    ----------
    filename : str
        Name of fits file.

    hdu : int, str, tuple of (str, int), optional
        Index or other identifier of the Header Data Unit of the FITS
        file from which CCDData should be initialized. If zero and
        no data in the primary HDU, it will search for the first
        extension HDU with data. The header will be added to the primary HDU.
        Default is ``0``.

    unit : `~astropy.units.Unit`, optional
        Units of the image data. If this argument is provided and there is a
        unit for the image in the FITS header (the keyword ``BUNIT`` is used
        as the unit, if present), this argument is used for the unit.
        Default is ``None``.

    hdu_uncertainty : str or None, optional
        FITS extension from which the uncertainty should be initialized. If the
        extension does not exist the uncertainty of the CCDData is ``None``.
        Default is ``'UNCERT'``.

    hdu_mask : str or None, optional
        FITS extension from which the mask should be initialized. If the
        extension does not exist the mask of the CCDData is ``None``.
        Default is ``'MASK'``.

    hdu_flags : str or None, optional
        Currently not implemented.
        Default is ``None``.

    key_uncertainty_type : str, optional
        The header key name where the class name of the uncertainty  is stored
        in the hdu of the uncertainty (if any).
        Default is ``UTYPE``.

        .. versionadded:: 3.1

    hdu_psf : str or None, optional
        FITS extension from which the psf image should be initialized. If the
        extension does not exist the psf of the CCDData is `None`.

    kwd :
        Any additional keyword parameters are passed through to the FITS reader
        in :mod:`astropy.io.fits`; see Notes for additional discussion.

    Notes
    -----
    FITS files that contained scaled data (e.g. unsigned integer images) will
    be scaled and the keywords used to manage scaled data in
    :mod:`astropy.io.fits` are disabled.
    

## fits_ccddata_reader#with:fits.open(filename, **kwd)/if:hdu_uncertainty is not None and hdu_uncertainty in hdus/assign:unc_type {lead}
For compatibility reasons the default is standard deviation
uncertainty because files could have been created before the
uncertainty type was stored in the header.

## fits_ccddata_reader#with:fits.open(filename, **kwd)/if:hdu_mask is not None and hdu_mask in hdus/assign:mask {lead}
Mask is saved as uint but we want it to be boolean.

## fits_ccddata_reader#with:fits.open(filename, **kwd)/if:hdu == 0 and hdus[hdu].data is None {lead}
search for the first instance with data if
the primary header is empty.

## fits_ccddata_reader#with:fits.open(filename, **kwd)/if:hdu == 0 and hdus[hdu].data is None/for:i in range(len(hdus))/if:hdus.info(hdu)[i][3] == "ImageHDU" and hdus.fileinfo(i)["datSpan"] > 0/call:comb_hdr.extend {lead}
Add header values from the primary header that aren't
present in the extension header.

## fits_ccddata_reader#with:fits.open(filename, **kwd)/if:"bunit" in hdr/if:fits_unit_string.strip().lower() == "adu" {lead}
patch to handle FITS files using ADU for the unit instead of the
standard version of 'adu'

## fits_ccddata_reader#with:fits.open(filename, **kwd)/if:fits_unit_string/if:unit is None/try {lead}
Convert the BUNIT header keyword to a unit and if that's not
possible raise a meaningful error message.

## fits_ccddata_writer {doc}

    Write CCDData object to FITS file.

    Parameters
    ----------
    ccd_data : CCDData
        Object to write.

    filename : str
        Name of file.

    hdu_mask, hdu_uncertainty, hdu_flags, hdu_psf : str or None, optional
        If it is a string append this attribute to the HDUList as
        `~astropy.io.fits.ImageHDU` with the string as extension name.
        Flags are not supported at this time. If ``None`` this attribute
        is not appended.
        Default is ``'MASK'`` for mask, ``'UNCERT'`` for uncertainty,
        ``'PSFIMAGE'`` for psf, and `None` for flags.

    key_uncertainty_type : str, optional
        The header key name for the class name of the uncertainty (if any)
        that is used to store the uncertainty type in the uncertainty hdu.
        Default is ``UTYPE``.

        .. versionadded:: 3.1

    as_image_hdu : bool
        If this option is `True`, the first item of the returned
        `~astropy.io.fits.HDUList` is a `~astropy.io.fits.ImageHDU`, instead of
        the default `~astropy.io.fits.PrimaryHDU`.

    kwd :
        All additional keywords are passed to :py:mod:`astropy.io.fits`

    Raises
    ------
    ValueError
        - If ``self.mask`` is set but not a `numpy.ndarray`.
        - If ``self.uncertainty`` is set but not a
          `~astropy.nddata.StdDevUncertainty`.
        - If ``self.uncertainty`` is set but has another unit then
          ``self.data``.

    NotImplementedError
        Saving flags is not supported.
    
