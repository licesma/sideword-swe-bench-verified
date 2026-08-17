---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## HADec {doc}

    A coordinate or frame in the Hour Angle-Declination system (Equatorial
    coordinates) with respect to the WGS84 ellipsoid.  Hour Angle is oriented
    with respect to upper culmination such that the hour angle is negative to
    the East and positive to the West.

    This frame is assumed to *include* refraction effects if the ``pressure``
    frame attribute is non-zero.

    The frame attributes are listed under **Other Parameters**, which are
    necessary for transforming from HADec to some other system.
    

## HADec.represent_as {doc}

        Ensure the wrap angle for any spherical
        representations.
        

## <module> {post}
self-transform defined in icrs_observed_transforms.py
