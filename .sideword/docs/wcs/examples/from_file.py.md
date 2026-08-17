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
Note we've silently assumed a NAXIS=2 image here

## load_wcs_from_file#assign:world {lead}
Convert pixel coordinates to world coordinates
The second argument is "origin" -- in this case we're declaring we
have 1-based (Fortran-like) coordinates.

## load_wcs_from_file#assign:pixcrd2 {lead}
Convert the same coordinates back to pixel coordinates.

## load_wcs_from_file#assert:np.max(np.abs(pixcrd - pixcrd2)) < 1e-6 {lead}
These should be the same as the original pixel coordinates, modulo
some floating-point error.
