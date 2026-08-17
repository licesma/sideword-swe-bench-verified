---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module>#import:.fk5 {lead}
these are needed for defining the NGP

## Galactic {doc}

    A coordinate or frame in the Galactic coordinate system.

    This frame is used in a variety of Galactic contexts because it has as its
    x-y plane the plane of the Milky Way.  The positive x direction (i.e., the
    l=0, b=0 direction) points to the center of the Milky Way and the z-axis
    points toward the North Galactic Pole (following the IAU's 1958 definition
    [1]_). However, unlike the `~astropy.coordinates.Galactocentric` frame, the
    *origin* of this frame in 3D space is the solar system barycenter, not
    the center of the Milky Way.
    

## Galactic._ngp_B1950 {lead~1}
North galactic pole and zeropoint of l in FK4/FK5 coordinates. Needed for
transformations to/from FK4/5

## Galactic._ngp_B1950 {lead~2}
These are from the IAU's definition of galactic coordinates

## Galactic._ngp_J2000 {lead}
These are *not* from Reid & Brunthaler 2004 - instead, they were
derived by doing:

>>> FK4NoETerms(ra=192.25*u.degree, dec=27.4*u.degree).transform_to(FK5())

This gives better consistency with other codes than using the values
from Reid & Brunthaler 2004 and the best self-consistency between FK5
-> Galactic and FK5 -> FK4 -> Galactic. The lon0 angle was found by
optimizing the self-consistency.
