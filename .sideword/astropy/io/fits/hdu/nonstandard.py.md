---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see PYFITS.rst

## FitsHDU {doc}

    A non-standard extension HDU for encapsulating entire FITS files within a
    single HDU of a container FITS file.  These HDUs have an extension (that is
    an XTENSION keyword) of FITS.

    The FITS file contained in the HDU's data can be accessed by the `hdulist`
    attribute which returns the contained FITS file as an `HDUList` object.
    

## FitsHDU.hdulist#call:fileobj.write {lead}
Read the data into a BytesIO--reading directly from the file
won't work (at least for gzipped files) due to problems deep
within the gzip module that make it difficult to read gzip files
embedded in another file

## FitsHDU.fromfile {doc}

        Like `FitsHDU.fromhdulist()`, but creates a FitsHDU from a file on
        disk.

        Parameters
        ----------
        filename : str
            The path to the file to read into a FitsHDU
        compress : bool, optional
            Gzip compress the FITS file
        

## FitsHDU.fromhdulist {doc}

        Creates a new FitsHDU from a given HDUList object.

        Parameters
        ----------
        hdulist : HDUList
            A valid Headerlet object.
        compress : bool, optional
            Gzip compress the FITS file
        

## FitsHDU.fromhdulist#assign:padding {lead}
A proper HDUList should still be padded out to a multiple of 2880
technically speaking

## FitsHDU.fromhdulist#if:len(hdulist) > 1 {lead}
Add the XINDn keywords proposed by Perry, though nothing is done with
these at the moment

## FitsHDU._summary {lead}
TODO: Add header verification

## FitsHDU._summary#return {lead}
TODO: Perhaps make this more descriptive...
