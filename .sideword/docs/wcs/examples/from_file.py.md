---
style: plain
---

## <module> {lead}
Load the WCS information from a fits header, and use it
to convert pixel coordinates to world coordinates.

## load_wcs_from_file#assign:hdulist {lead}
Load the FITS hdulist using astropy.io.fits

## load_wcs_from_file#assign:w {lead}
Parse the WCS keywords in the primary HDU

## load_wcs_from_file#call:print~1 {lead}
Print out the "name" of the WCS, as defined in the FITS header

## load_wcs_from_file#call:w.wcs.print_contents {lead}
Print out all of the settings that were parsed from the header

## load_wcs_from_file#assign:pixcrd {lead}
Three pixel coordinates of interest.
Note we've silently assumed an NAXIS=2 image here.
The pixel coordinates are pairs of [X, Y].
The "origin" argument indicates whether the input coordinates
are 0-based (as in Numpy arrays) or
1-based (as in the FITS convention, for example coordinates
coming from DS9).

## load_wcs_from_file#assign:world {lead}
Convert pixel coordinates to world coordinates
The second argument is "origin" -- in this case we're declaring we
have 0-based (Numpy-like) coordinates.

## load_wcs_from_file#assign:pixcrd2 {lead}
Convert the same coordinates back to pixel coordinates.

## load_wcs_from_file#assert:np.max(np.abs(pixcrd - pixcrd2)) < 1e-6 {lead}
These should be the same as the original pixel coordinates, modulo
some floating-point error.

## load_wcs_from_file#assign:x {lead}
The example below illustrates the use of "origin" to convert between
0- and 1- based coordinates when executing the forward and backward
WCS transform.
