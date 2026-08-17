---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## AltAz {doc}

    A coordinate or frame in the Altitude-Azimuth system (Horizontal
    coordinates).  Azimuth is oriented East of North (i.e., N=0, E=90 degrees).

    This frame is assumed to *include* refraction effects if the ``pressure``
    frame attribute is non-zero.

    The frame attributes are listed under **Other Parameters**, which are
    necessary for transforming from AltAz to some other system.
    

## AltAz.secz {doc}

        Secant if the zenith angle for this coordinate, a common estimate of the
        airmass.
        

## AltAz.zen {doc}

        The zenith angle for this coordinate
        

## <module> {post}
self-transform defined in cirs_observed_transforms.py
