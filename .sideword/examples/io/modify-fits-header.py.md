---
style: plain
---

## <module> {doc}

==================
Edit a FITS header
==================

This example describes how to edit a value in a FITS header
using `astropy.io.fits`.

-------------------

*By: Adrian Price-Whelan*

*License: BSD*

-------------------



## <module>#import:astropy.utils.data {lead}
\#############################################################################
Download a FITS file:

## <module>#call:fits.info {lead}
\#############################################################################
Look at contents of the FITS file

## <module>#call:print~1 {lead}
\#############################################################################
Look at the headers of the two extensions:

## <module>#call:fits.setval~1 {lead}
\#############################################################################
`astropy.io.fits` provides an object-oriented interface for reading and
interacting with FITS files, but for small operations (like this example) it
is often easier to use the
`convenience functions <http://docs.astropy.org/en/latest/io/fits/index.html#convenience-functions>`_.

To edit a single header value in the header for extension 0, use the
`~astropy.io.fits.setval()` function. For example, set the OBJECT keyword
to 'M31':

## <module>#call:fits.setval~2 {lead}
\#############################################################################
With no extra arguments, this will modify the header for extension 0, but
this can be changed using the ``ext`` keyword argument. For example, we can
specify extension 1 instead:

## <module>#call:fits.setval~3 {lead}
\#############################################################################
This can also be used to create a new keyword-value pair ("card" in FITS
lingo):

## <module>#with:fits.open(fits_file, 'update') {lead}
\#############################################################################
Again, this is useful for one-off modifications, but can be inefficient
for operations like editing multiple headers in the same file
because `~astropy.io.fits.setval()` loads the whole file each time it
is called. To make several modifications, it's better to load the file once:
