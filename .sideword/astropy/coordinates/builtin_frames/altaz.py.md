---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## AltAz {doc}

    A coordinate or frame in the Altitude-Azimuth system (Horizontal
    coordinates) with respect to the WGS84 ellipsoid.  Azimuth is oriented
    East of North (i.e., N=0, E=90 degrees).  Altitude is also known as
    elevation angle, so this frame is also in the Azimuth-Elevation system.

    This frame is assumed to *include* refraction effects if the ``pressure``
    frame attribute is non-zero.

    The frame attributes are listed under **Other Parameters**, which are
    necessary for transforming from AltAz to some other system.
    

## AltAz.secz {doc}

        Secant of the zenith angle for this coordinate, a common estimate of
        the airmass.
        

## AltAz.zen {doc}

        The zenith angle (or zenith distance / co-altitude) for this coordinate.
        

## <module> {post}
self-transform defined in icrs_observed_transforms.py
