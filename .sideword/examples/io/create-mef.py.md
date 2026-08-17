---
style: plain
---

## <module> {doc}

=====================================================
Create a multi-extension FITS (MEF) file from scratch
=====================================================

This example demonstrates how to create a multi-extension FITS (MEF)
file from scratch using `astropy.io.fits`.

-------------------

*By: Erik Bray*

*License: BSD*

-------------------



## <module>#import:astropy.io {lead}
\#############################################################################
HDUList objects are used to hold all the HDUs in a FITS file. This
``HDUList`` class is a subclass of Python's builtin `list`. and can be
created from scratch. For example, to create a FITS file with
three extensions:

## <module>#call:new_hdul.writeto~1 {lead}
\#############################################################################
Write out the new file to disk:

## hdu1 {lead}
\#############################################################################
Alternatively, the HDU instances can be created first (or read from an
existing FITS file).

Create a multi-extension FITS file with two empty IMAGE extensions (a
default PRIMARY HDU is prepended automatically if one is not specified;
we use ``overwrite=True`` to overwrite the file if it already exists):

## <module>#call:os.remove {lead}
\#############################################################################
Finally, we'll remove the file we created:
