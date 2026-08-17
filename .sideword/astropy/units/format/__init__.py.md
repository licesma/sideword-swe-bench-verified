---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

A collection of different unit formats.


## <module>#import:sys {lead}
This is pretty atrocious, but it will prevent a circular import for those
formatters that need access to the units.core module An entry for it should
exist in sys.modules since astropy.units.core imports this module

## get_format {doc}

    Get a formatter by name.

    Parameters
    ----------
    format : str or `astropy.units.format.Base` instance or subclass
        The name of the format, or the format instance or subclass
        itself.

    Returns
    -------
    format : `astropy.units.format.Base` instance
        The requested formatter.
    
