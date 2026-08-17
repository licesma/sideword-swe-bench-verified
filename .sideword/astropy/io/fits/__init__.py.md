---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see PYFITS.rst

## <module> {doc}

A package for reading and writing FITS files and manipulating their
contents.

A module for reading and writing Flexible Image Transport System
(FITS) files.  This file format was endorsed by the International
Astronomical Union in 1999 and mandated by NASA as the standard format
for storing high energy astrophysics data.  For details of the FITS
standard, see the NASA/Science Office of Standards and Technology
publication, NOST 100-2.0.


## Conf {lead}
Set module-global boolean variables
TODO: Make it possible to set these variables via environment variables
again, once support for that is added to Astropy

## Conf {doc}

    Configuration parameters for `astropy.io.fits`.
    

## <module>#import:.~1 {lead}
Public API compatibility imports
These need to come after the global config variables, as some of the
submodules use them
