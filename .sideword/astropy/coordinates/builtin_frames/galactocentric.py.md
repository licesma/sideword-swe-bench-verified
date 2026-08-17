---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## _ROLL0 {lead}
Measured by minimizing the difference between a plane of coordinates along
  l=0, b=[-90,90] and the Galactocentric x-z plane
This is not used directly, but accessed via `get_roll0`.  We define it here to
prevent having to create new Angle objects every time `get_roll0` is called.

## Galactocentric {doc}

    A coordinate or frame in the Galactocentric system. This frame
    requires specifying the Sun-Galactic center distance, and optionally
    the height of the Sun above the Galactic midplane.

    The position of the Sun is assumed to be on the x axis of the final,
    right-handed system. That is, the x axis points from the position of
    the Sun projected to the Galactic midplane to the Galactic center --
    roughly towards :math:`(l,b) = (0^\circ,0^\circ)`. For the default
    transformation (:math:`{\rm roll}=0^\circ`), the y axis points roughly
    towards Galactic longitude :math:`l=90^\circ`, and the z axis points
    roughly towards the North Galactic Pole (:math:`b=90^\circ`).

    The default position of the Galactic Center in ICRS coordinates is
    taken from Reid et al. 2004,
    http://adsabs.harvard.edu/abs/2004ApJ...616..872R.

    .. math::

        {\rm RA} = 17:45:37.224~{\rm hr}\\
        {\rm Dec} = -28:56:10.23~{\rm deg}

    The default distance to the Galactic Center is 8.3 kpc, e.g.,
    Gillessen et al. (2009),
    https://ui.adsabs.harvard.edu/#abs/2009ApJ...692.1075G/abstract

    The default height of the Sun above the Galactic midplane is taken to
    be 27 pc, as measured by Chen et al. (2001),
    https://ui.adsabs.harvard.edu/#abs/2001ApJ...553..184C/abstract

    The default solar motion relative to the Galactic center is taken from a
    combination of Schönrich et al. (2010) [for the peculiar velocity] and
    Bovy (2015) [for the circular velocity at the solar radius],
    https://ui.adsabs.harvard.edu/#abs/2010MNRAS.403.1829S/abstract
    https://ui.adsabs.harvard.edu/#abs/2015ApJS..216...29B/abstract

    For a more detailed look at the math behind this transformation, see
    the document :ref:`coordinates-galactocentric`.

    The frame attributes are listed under **Other Parameters**.
    

## Galactocentric.galcen_coord {lead}
frame attributes

## Galactocentric.__init__#if:'galcen_ra' in kwargs or 'galcen_dec' in kwargs {lead}
backwards-compatibility

## Galactocentric.get_roll0 {doc}

        The additional roll angle (about the final x axis) necessary to align
        the final z axis to match the Galactic yz-plane.  Setting the ``roll``
        frame attribute to  -this method's return value removes this rotation,
        allowing the use of the `Galactocentric` frame in more general contexts.
        

## Galactocentric.get_roll0#return {lead}
note that the actual value is defined at the module level.  We make at
a property here because this module isn't actually part of the public
API, so it's better for it to be accessable from Galactocentric

## get_matrix_vectors {lead}
ICRS to/from Galactocentric ----------------------->

## get_matrix_vectors {doc}

    Use the ``inverse`` argument to get the inverse transformation, matrix and
    offsets to go from Galactocentric to ICRS.
    

## get_matrix_vectors#assign:gcf {lead}
shorthand

## get_matrix_vectors#assign:mat1 {lead}
rotation matrix to align x(ICRS) with the vector to the Galactic center

## get_matrix_vectors#assign:mat0 {lead}
extra roll away from the Galactic x-z plane

## get_matrix_vectors#assign:R {lead}
construct transformation matrix and use it

## get_matrix_vectors#assign:translation {lead}
Now need to translate by Sun-Galactic center distance around x' and
rotate about y' to account for tilt due to Sun's height above the plane

## get_matrix_vectors#assign:A {lead}
compute total matrices

## get_matrix_vectors#assign:offset {lead}
Now we re-align the translation vector to account for the Sun's height
above the midplane

## get_matrix_vectors#if:inverse/assign:A {lead}
the inverse of a rotation matrix is a transpose, which is much faster
  and more stable to compute
