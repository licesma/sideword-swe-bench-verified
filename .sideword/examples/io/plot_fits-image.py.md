---
style: plain
---

## <module> {doc}

=======================================
Read and plot an image from a FITS file
=======================================

This example opens an image stored in a FITS file and displays it to the screen.

This example uses `astropy.utils.data` to download the file, `astropy.io.fits` to open
the file, and `matplotlib.pyplot` to display the image.

-------------------

*By: Lia R. Corrales, Adrian Price-Whelan, Kelle Cruz*

*License: BSD*

-------------------



## <module>#import:matplotlib.pyplot {lead}
\#############################################################################
Set up matplotlib and use a nicer set of plot parameters

## <module>#import:astropy.utils.data {lead}
\#############################################################################
Download the example FITS files used by this example:

## <module>#call:fits.info {lead}
\#############################################################################
Use `astropy.io.fits.info()` to display the structure of the file:

## image_data {lead}
\#############################################################################
Generally the image information is located in the Primary HDU, also known
as extension 0. Here, we use `astropy.io.fits.getdata()` to read the image
data from this first extension using the keyword argument ``ext=0``:

## <module>#call:print {lead}
\#############################################################################
The data is now stored as a 2D numpy array. Print the dimensions using the
shape attribute:

## <module>#call:plt.figure {lead}
\#############################################################################
Display the image data:
