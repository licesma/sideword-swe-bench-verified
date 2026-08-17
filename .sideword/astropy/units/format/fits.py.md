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
    

## Fits._generate_unit_names#assign:bases {lead}
Note about deprecated units: before v2.0, several units were treated
as deprecated (G, barn, erg, Angstrom, angstrom). However, in the
FITS 3.0 standard, these units are explicitly listed in the allowed
units, but deprecated in the IAU Style Manual (McNally 1988). So
after discussion (https://github.com/astropy/astropy/issues/2933),
these units have been removed from the lists of deprecated units and
bases.

## Fits.to_string#assign:unit {lead}
Remove units that aren't known to the format
