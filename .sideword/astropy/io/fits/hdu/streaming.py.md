---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see PYFITS.rst

## StreamingHDU {doc}

    A class that provides the capability to stream data to a FITS file
    instead of requiring data to all be written at once.

    The following pseudocode illustrates its use::

        header = astropy.io.fits.Header()

        for all the cards you need in the header:
            header[key] = (value, comment)

        shdu = astropy.io.fits.StreamingHDU('filename.fits', header)

        for each piece of data:
            shdu.write(data)

        shdu.close()
    

## StreamingHDU.__init__ {doc}

        Construct a `StreamingHDU` object given a file name and a header.

        Parameters
        ----------
        name : file path, file object, or file like object
            The file to which the header and data will be streamed.  If opened,
            the file object must be opened in a writeable binary mode such as
            'wb' or 'ab+'.

        header : `Header` instance
            The header object associated with the data to be written
            to the file.

        Notes
        -----
        The file will be opened and the header appended to the end of
        the file.  If the file does not already exist, it will be
        created, and if the header represents a Primary header, it
        will be written to the beginning of the file.  If the file
        does not exist and the provided header is not a Primary
        header, a default Primary HDU will be inserted at the
        beginning of the file and the provided header will be added as
        the first extension.  If the file does already exist, but the
        provided header represents a Primary header, the header will
        be modified to an image extension header and appended to the
        end of the file.
        

## StreamingHDU.__init__#assign:filename {lead}
handle a file object instead of a file name

## StreamingHDU.__init__#assign:newfile {lead}
Check if the file already exists.  If it does not, check to see
if we were provided with a Primary Header.  If not we will need
to prepend a default PrimaryHDU to the file before writing the
given header.

## StreamingHDU.__init__#if:newfile/else/if:'SIMPLE' in self._header {lead}
This will not be the first extension in the file so we
must change the Primary header provided into an image
extension header.

## StreamingHDU.__init__#assign:tmp_hdu {lead}
TODO : Fix this once the HDU writing API is cleaned up

## StreamingHDU.__init__#assign:tmp_hdu._header {lead}
Passing self._header as an argument to _BaseHDU() will cause its
values to be modified in undesired ways...need to have a better way
of doing this

## StreamingHDU.__enter__ {lead}
Support the 'with' statement

## StreamingHDU.write {doc}

        Write the given data to the stream.

        Parameters
        ----------
        data : ndarray
            Data to stream to the file.

        Returns
        -------
        writecomplete : int
            Flag that when `True` indicates that all of the required
            data has been written to the stream.

        Notes
        -----
        Only the amount of data specified in the header provided to the class
        constructor may be written to the stream.  If the provided data would
        cause the stream to overflow, an `OSError` exception is
        raised and the data is not written. Once sufficient data has been
        written to the stream to satisfy the amount specified in the header,
        the stream is padded to fill a complete FITS block and no more data
        will be accepted. An attempt to write more data after the stream has
        been filled will raise an `OSError` exception. If the
        dtype of the input data does not match what is expected by the header,
        a `TypeError` exception is raised.
        

## StreamingHDU.write#if:data.dtype.str[0] != '>'/assign:output {lead}
byteswap little endian arrays before writing

## StreamingHDU.write#if:self._ffo.tell() - self._data_offset == self._size/call:self._ffo.write {lead}
the stream is full so pad the data to the next FITS block

## StreamingHDU.size {doc}

        Return the size (in bytes) of the data portion of the HDU.
        

## StreamingHDU.close {doc}

        Close the physical FITS file.
        
