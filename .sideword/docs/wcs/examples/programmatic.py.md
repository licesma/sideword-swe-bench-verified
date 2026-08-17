---
style: plain
---

## <module> {lead}
Set the WCS information manually by setting properties of the WCS
object.

## w {lead}
Create a new WCS object.  The number of axes must be set
from the start

## <module>#assign:w.wcs.crpix {lead}
Set up an "Airy's zenithal" projection
Vector properties may be set with Python lists, or Numpy arrays

## pixcrd {lead}
Three pixel coordinates of interest.
The pixel coordinates are pairs of [X, Y].
The "origin" argument indicates whether the input coordinates
are 0-based (as in Numpy arrays) or
1-based (as in the FITS convention, for example coordinates
coming from DS9).

## world {lead}
Convert pixel coordinates to world coordinates.
The second argument is "origin" -- in this case we're declaring we
have 0-based (Numpy-like) coordinates.

## pixcrd2 {lead}
Convert the same coordinates back to pixel coordinates.

## <module>#assert:np.max(np.abs(pixcrd - pixcrd2)) < 1e-6 {lead}
These should be the same as the original pixel coordinates, modulo
some floating-point error.

## x {lead}
The example below illustrates the use of "origin" to convert between
0- and 1- based coordinates when executing the forward and backward
WCS transform.

## header {lead}
Now, write out the WCS object as a FITS header

## hdu {lead}
header is an astropy.io.fits.Header object.  We can use it to create a new
PrimaryHDU and write it to a file.

## hdu#arg:header {post}
Save to FITS file
hdu.writeto('test.fits')
