---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

Handles the "FITS" unit format.


## Fits {doc}

    The FITS standard unit format.

    This supports the format defined in the Units section of the `FITS
    Standard <https://fits.gsfc.nasa.gov/fits_standard.html>`_.
    

## Fits._generate_unit_names#assign:names {lead}
add some units up-front for which we don't want to use prefixes
and that have different names from the astropy default.

## Fits.to_string#assign:unit {lead}
Remove units that aren't known to the format

## Fits.to_string#if:base % 1.0 != 0.0/elif:unit.scale != 1.0/call:parts.append {lead}
We could override format_exponential_notation to set the
scale factor but that would give the wrong impression that
all values in FITS are set that way.  So, instead do it
here, and use a unity-scale unit for the rest.
