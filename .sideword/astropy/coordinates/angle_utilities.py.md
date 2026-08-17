---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This module contains utility functions for working with angles. These are both
used internally in astropy.coordinates.angles, and of possible.


## <module>#import:numpy {lead}
Third-party

## <module>#import:astropy.units {lead}
Astropy

## angular_separation {doc}

    Angular separation between two points on a sphere.

    Parameters
    ----------
    lon1, lat1, lon2, lat2 : `~astropy.coordinates.Angle`, `~astropy.units.Quantity` or float
        Longitude and latitude of the two points. Quantities should be in
        angular units; floats in radians.

    Returns
    -------
    angular separation : `~astropy.units.Quantity` ['angle'] or float
        Type depends on input; ``Quantity`` in angular units, or float in
        radians.

    Notes
    -----
    The angular separation is calculated using the Vincenty formula [1]_,
    which is slightly more complex and computationally expensive than
    some alternatives, but is stable at at all distances, including the
    poles and antipodes.

    .. [1] https://en.wikipedia.org/wiki/Great-circle_distance
    

## position_angle {doc}

    Position Angle (East of North) between two points on a sphere.

    Parameters
    ----------
    lon1, lat1, lon2, lat2 : `~astropy.coordinates.Angle`, `~astropy.units.Quantity` or float
        Longitude and latitude of the two points. Quantities should be in
        angular units; floats in radians.

    Returns
    -------
    pa : `~astropy.coordinates.Angle`
        The (positive) position angle of the vector pointing from position 1 to
        position 2.  If any of the angles are arrays, this will contain an array
        following the appropriate `numpy` broadcasting rules.

    

## offset_by {doc}

    Point with the given offset from the given point.

    Parameters
    ----------
    lon, lat, posang, distance : `~astropy.coordinates.Angle`, `~astropy.units.Quantity` or float
        Longitude and latitude of the starting point,
        position angle and distance to the final point.
        Quantities should be in angular units; floats in radians.
        Polar points at lat= +/-90 are treated as limit of +/-(90-epsilon) and same lon.

    Returns
    -------
    lon, lat : `~astropy.coordinates.Angle`
        The position of the final point.  If any of the angles are arrays,
        these will contain arrays following the appropriate `numpy` broadcasting rules.
        0 <= lon < 2pi.
    

## offset_by#assign:cos_a {lead}
Calculations are done using the spherical trigonometry sine and cosine rules
of the triangle A at North Pole,   B at starting point,   C at final point
with angles     A (change in lon), B (posang),            C (not used, but negative reciprocal posang)
with sides      a (distance),      b (final co-latitude), c (starting colatitude)
B, a, c are knowns; A and b are unknowns
https://en.wikipedia.org/wiki/Spherical_trigonometry

## offset_by#assign:cos_b {lead}
cosine rule: Know two sides: a,c and included angle: B; get unknown side b

## offset_by#assign:xsin_A {lead}
sin_b = np.sqrt(1 - cos_b**2)
sine rule and cosine rule for A (using both lets arctan2 pick quadrant).
multiplying both sin_A and cos_A by x=sin_b * sin_c prevents /0 errors
at poles.  Correct for the x=0 multiplication a few lines down.
sin_A/sin_a == sin_B/sin_b    # Sine rule

## offset_by#assign:xcos_A {lead}
cos_a == cos_b * cos_c + sin_b * sin_c * cos_A  # cosine rule

## offset_by#assign:small_sin_c {lead}
Treat the poles as if they are infinitesimally far from pole but at given lon

## offset_by#if:small_sin_c.any()/assign:A_pole {lead}
For south pole (cos_c = -1), A = posang; for North pole, A=180 deg - posang

## offset_by#if:small_sin_c.any()/if:A.shape/assign:small_sin_c {lead}
broadcast to ensure the shape is like that of A, which is also
affected by the (possible) shapes of lat, posang, and distance.

## golden_spiral_grid {doc}
Generate a grid of points on the surface of the unit sphere using the
    Fibonacci or Golden Spiral method.

    .. seealso::

        `Evenly distributing points on a sphere <https://stackoverflow.com/questions/9600801/evenly-distributing-n-points-on-a-sphere>`_

    Parameters
    ----------
    size : int
        The number of points to generate.

    Returns
    -------
    rep : `~astropy.coordinates.UnitSphericalRepresentation`
        The grid of points.
    

## uniform_spherical_random_surface {doc}
Generate a random sampling of points on the surface of the unit sphere.

    Parameters
    ----------
    size : int
        The number of points to generate.

    Returns
    -------
    rep : `~astropy.coordinates.UnitSphericalRepresentation`
        The random points.
    

## uniform_spherical_random_surface#assign:rng {trail}
can maybe switch to this being an input later - see #11628

## uniform_spherical_random_volume {doc}
Generate a random sampling of points that follow a uniform volume
    density distribution within a sphere.

    Parameters
    ----------
    size : int
        The number of points to generate.
    max_radius : number, quantity-like, optional
        A dimensionless or unit-ful factor to scale the random distances.

    Returns
    -------
    rep : `~astropy.coordinates.SphericalRepresentation`
        The random points.
    

## uniform_spherical_random_volume#assign:rng {trail}
can maybe switch to this being an input later - see #11628

## <module>#import:astropy.utils.decorators {lead}
\# below here can be deleted in v5.0
