---
style: plain
---

## <module> {doc}

=====================================================
Convert a 3-color image (JPG) to separate FITS images
=====================================================

This example opens an RGB JPEG image and writes out each channel as a separate
FITS (image) file.

This example uses `pillow <https://python-pillow.org>`_ to read the image,
`matplotlib.pyplot` to display the image, and `astropy.io.fits` to save FITS files.


*By: Erik Bray, Adrian Price-Whelan*

*License: BSD*




## <module>#import:matplotlib.pyplot {lead}
\#############################################################################
Set up matplotlib and use a nicer set of plot parameters

## image {lead}
\#############################################################################
Load and display the original 3-color jpeg image:

## <module>#assign:r, g, b {lead}
\#############################################################################
Split the three channels (RGB) and get the data as Numpy arrays. The arrays
are flattened, so they are 1-dimensional:

## r_data#arg:r.getdata() {trail}
data is now an array of length ysize*xsize

## <module>#assign:r_data~2 {lead}
\#############################################################################
Reshape the image arrays to be 2-dimensional:

## <module>#assign:r_data~2/arg:ysize {trail}
data is now a matrix (ysize, xsize)

## red {lead}
\#############################################################################
Write out the channels as separate FITS images.
Add and visualize header info

## <module>#assign:red.header['LATOBS'] {trail}
add spurious header info

## <module>#import:os {lead}
\#############################################################################
Delete the files created
