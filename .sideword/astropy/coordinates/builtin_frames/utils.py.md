---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This module contains functions/values used repeatedly in different modules of
the ``builtin_frames`` package.


## EQUINOX_J2000 {lead}
We use tt as the time scale for this equinoxes, primarily because it is the
convention for J2000 (it is unclear if there is any "right answer" for B1950)
while #8600 makes this the default behavior, we show it here to ensure it's
clear which is used here

## DEFAULT_OBSTIME {lead}
This is a time object that is the default "obstime" when such an attribute is
necessary.  Currently, we use J2000.

## EARTH_CENTER {lead}
This is an EarthLocation that is the default "location" when such an attribute is
necessary. It is the centre of the Earth.

## _DEFAULT_PM {lead}
comes from the mean of the 1962-2014 IERS B data

## get_polar_motion {doc}

    gets the two polar motion components in radians for use with apio
    

## get_polar_motion#assign:iers_table {lead}
Get the polar motion from the IERS table

## _warn_iers {doc}

    Generate a warning for an IERSRangeerror

    Parameters
    ----------
    ierserr : An `~astropy.utils.iers.IERSRangeError`
    

## get_dut1utc {doc}

    This function is used to get UT1-UTC in coordinates because normally it
    gives an error outside the IERS range, but in coordinates we want to allow
    it to go through but with a warning.
    

## get_jd12 {doc}

    Gets ``jd1`` and ``jd2`` from a time object in a particular scale.

    Parameters
    ----------
    time : `~astropy.time.Time`
        The time to get the jds for
    scale : str
        The time scale to get the jds for

    Returns
    -------
    jd1 : float
    jd2 : float
    

## norm {doc}

    Normalise a p-vector.
    

## pav2pv {doc}

    Combine p- and v- vectors into a pv-vector.
    

## get_cip {doc}

    Find the X, Y coordinates of the CIP and the CIO locator, s.

    Parameters
    ----------
    jd1 : float or `np.ndarray`
        First part of two part Julian date (TDB)
    jd2 : float or `np.ndarray`
        Second part of two part Julian date (TDB)

    Returns
    -------
    x : float or `np.ndarray`
        x coordinate of the CIP
    y : float or `np.ndarray`
        y coordinate of the CIP
    s : float or `np.ndarray`
        CIO locator, s
    

## get_cip#assign:rpnb {lead}
classical NPB matrix, IAU 2006/2000A

## get_cip#assign:x, y {lead}
CIP X, Y coordinates from array

## get_cip#assign:s {lead}
CIO locator, s

## aticq {doc}

    A slightly modified version of the ERFA function ``eraAticq``.

    ``eraAticq`` performs the transformations between two coordinate systems,
    with the details of the transformation being encoded into the ``astrom`` array.

    There are two issues with the version of aticq in ERFA. Both are associated
    with the handling of light deflection.

    The companion function ``eraAtciqz`` is meant to be its inverse. However, this
    is not true for directions close to the Solar centre, since the light deflection
    calculations are numerically unstable and therefore not reversible.

    This version sidesteps that problem by artificially reducing the light deflection
    for directions which are within 90 arcseconds of the Sun's position. This is the
    same approach used by the ERFA functions above, except that they use a threshold of
    9 arcseconds.

    In addition, ERFA's aticq assumes a distant source, so there is no difference between
    the object-Sun vector and the observer-Sun vector. This can lead to errors of up to a
    few arcseconds in the worst case (e.g a Venus transit).

    Parameters
    ----------
    srepr : `~astropy.coordinates.SphericalRepresentation`
        Astrometric GCRS or CIRS position of object from observer
    astrom : eraASTROM array
        ERFA astrometry context, as produced by, e.g. ``eraApci13`` or ``eraApcs13``

    Returns
    -------
    rc : float or `~numpy.ndarray`
        Right Ascension in radians
    dc : float or `~numpy.ndarray`
        Declination in radians
    

## aticq#assign:srepr_distance {lead}
ignore parallax effects if no distance, or far away

## aticq#assign:pos {lead}
RA, Dec to cartesian unit vectors

## aticq#assign:ppr {lead}
Bias-precession-nutation, giving GCRS proper direction.

## aticq#assign:d~1 {lead}
Aberration, giving GCRS natural direction

## aticq#assign:d~2 {lead}
Light deflection by the Sun, giving BCRS coordinate direction

## aticq#for:j in range(5)/if:ignore_distance/assign:q {lead}
No distance to object, assume a long way away

## aticq#for:j in range(5)/if:ignore_distance/else/assign:eh {lead}
Find BCRS direction of Sun to object.
astrom['eh'] and astrom['em'] contain Sun to observer unit vector,
and distance, respectively.

## aticq#for:j in range(5)/if:ignore_distance/else/assign:q~1 {lead}
unit vector from Sun to object

## aticq#for:j in range(5)/if:ignore_distance/else/assign:q~2 {lead}
calculation above is extremely unstable very close to the sun
in these situations, default back to ldsun-style behaviour,
since this is reversible and drops to zero within stellar limb

## aticq#assign:rc, dc {lead}
ICRS astrometric RA, Dec

## atciqz {doc}

    A slightly modified version of the ERFA function ``eraAtciqz``.

    ``eraAtciqz`` performs the transformations between two coordinate systems,
    with the details of the transformation being encoded into the ``astrom`` array.

    There are two issues with the version of atciqz in ERFA. Both are associated
    with the handling of light deflection.

    The companion function ``eraAticq`` is meant to be its inverse. However, this
    is not true for directions close to the Solar centre, since the light deflection
    calculations are numerically unstable and therefore not reversible.

    This version sidesteps that problem by artificially reducing the light deflection
    for directions which are within 90 arcseconds of the Sun's position. This is the
    same approach used by the ERFA functions above, except that they use a threshold of
    9 arcseconds.

    In addition, ERFA's atciqz assumes a distant source, so there is no difference between
    the object-Sun vector and the observer-Sun vector. This can lead to errors of up to a
    few arcseconds in the worst case (e.g a Venus transit).

    Parameters
    ----------
    srepr : `~astropy.coordinates.SphericalRepresentation`
        Astrometric ICRS position of object from observer
    astrom : eraASTROM array
        ERFA astrometry context, as produced by, e.g. ``eraApci13`` or ``eraApcs13``

    Returns
    -------
    ri : float or `~numpy.ndarray`
        Right Ascension in radians
    di : float or `~numpy.ndarray`
        Declination in radians
    

## atciqz#assign:srepr_distance {lead}
ignore parallax effects if no distance, or far away

## atciqz#assign:pco {lead}
BCRS coordinate direction (unit vector).

## atciqz#if:ignore_distance {lead}
Find BCRS direction of Sun to object

## atciqz#if:ignore_distance/assign:q {lead}
No distance to object, assume a long way away

## atciqz#if:ignore_distance/else/assign:eh {lead}
Find BCRS direction of Sun to object.
astrom['eh'] and astrom['em'] contain Sun to observer unit vector,
and distance, respectively.

## atciqz#if:ignore_distance/else/assign:q~1 {lead}
unit vector from Sun to object

## atciqz#if:ignore_distance/else/assign:q~2 {lead}
calculation above is extremely unstable very close to the sun
in these situations, default back to ldsun-style behaviour,
since this is reversible and drops to zero within stellar limb

## atciqz#assign:pnat {lead}
Light deflection by the Sun, giving BCRS natural direction.

## atciqz#assign:ppr {lead}
Aberration, giving GCRS proper direction.

## atciqz#assign:pi {lead}
Bias-precession-nutation, giving CIRS proper direction.
Has no effect if matrix is identity matrix, in which case gives GCRS ppr.

## atciqz#assign:ri, di {lead}
CIRS (GCRS) RA, Dec

## prepare_earth_position_vel {doc}

    Get barycentric position and velocity, and heliocentric position of Earth

    Parameters
    ----------
    time : `~astropy.time.Time`
        time at which to calculate position and velocity of Earth

    Returns
    -------
    earth_pv : `np.ndarray`
        Barycentric position and velocity of Earth, in au and au/day
    earth_helio : `np.ndarray`
        Heliocentric position of Earth in au
    

## prepare_earth_position_vel#import:astropy.coordinates.solar_system {lead}
this goes here to avoid circular import errors

## prepare_earth_position_vel#import:astropy.coordinates.solar_system {post}
get barycentric position and velocity of earth

## prepare_earth_position_vel#if:ephemeris == 'builtin' {lead}
if we are using the builtin erfa based ephemeris,
we can use the fact that epv00 already provides all we need.
This avoids calling epv00 twice, once
in get_body_barycentric_posvel('earth') and once in
get_body_barycentric('sun')

## prepare_earth_position_vel#if:ephemeris == 'builtin'/else {lead}
all other ephemeris providers probably don't have a shortcut like this

## prepare_earth_position_vel#if:ephemeris == 'builtin'/else/assign:sun {lead}
get heliocentric position of earth, preparing it for passing to erfa.

## prepare_earth_position_vel#if:ephemeris == 'builtin'/else/assign:earth_pv {lead}
Also prepare earth_pv for passing to erfa, which wants it as
a structured dtype.

## get_offset_sun_from_barycenter {doc}

    Returns the offset of the Sun center from the solar-system barycenter (SSB).

    Parameters
    ----------
    time : `~astropy.time.Time`
        Time at which to calculate the offset
    include_velocity : `bool`
        If ``True``, attach the velocity as a differential.  Defaults to ``False``.
    reverse : `bool`
        If ``True``, return the offset of the barycenter from the Sun.  Defaults to ``False``.

    Returns
    -------
    `~astropy.coordinates.CartesianRepresentation`
        The offset
    

## get_offset_sun_from_barycenter#if:include_velocity/import:astropy.coordinates.solar_system {lead}
Import here to avoid a circular import

## get_offset_sun_from_barycenter#if:include_velocity/else/import:astropy.coordinates.solar_system {lead}
Import here to avoid a circular import
