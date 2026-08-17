---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This module contains functions/values used repeatedly in different modules of
the ``builtin_frames`` package.


## EQUINOX_J2000 {lead}
The UTC time scale is not properly defined prior to 1960, so Time('B1950',
scale='utc') will emit a warning. Instead, we use Time('B1950', scale='tai')
which is equivalent, but does not emit a warning.

## DEFAULT_OBSTIME {lead}
This is a time object that is the default "obstime" when such an attribute is
necessary.  Currently, we use J2000.

## _DEFAULT_PM {lead}
comes from the mean of the 1962-2014 IERS B data

## get_polar_motion {doc}

    gets the two polar motion components in radians for use with apio13
    

## get_polar_motion#assign:xp, yp, status {lead}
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
    

## norm#if:np.__version__ == '1.14.0'/return {lead}
there is a bug in numpy v1.14.0 (fixed in 1.14.1) that causes
this einsum call to break with the default of optimize=True
see https://github.com/astropy/astropy/issues/7051

## get_cip {doc}

    Find the X, Y coordinates of the CIP and the CIO locator, s.

    Parameters
    ----------
    jd1 : float or `np.ndarray`
        First part of two part Julian date (TDB)
    jd2 : float or `np.ndarray`
        Second part of two part Julian date (TDB)

    Returns
    --------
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

    The companion function ``eraAtciqz`` is meant to be its inverse. However, this
    is not true for directions close to the Solar centre, since the light deflection
    calculations are numerically unstable and therefore not reversible.

    This version sidesteps that problem by artificially reducing the light deflection
    for directions which are within 90 arcseconds of the Sun's position. This is the
    same approach used by the ERFA functions above, except that they use a threshold of
    9 arcseconds.

    Parameters
    ----------
    ri : float or `~numpy.ndarray`
        right ascension, radians
    di : float or `~numpy.ndarray`
        declination, radians
    astrom : eraASTROM array
        ERFA astrometry context, as produced by, e.g. ``eraApci13`` or ``eraApcs13``

    Returns
    --------
    rc : float or `~numpy.ndarray`
    dc : float or `~numpy.ndarray`
    

## aticq#assign:pos {lead}
RA, Dec to cartesian unit vectors

## aticq#assign:ppr {lead}
Bias-precession-nutation, giving GCRS proper direction.

## aticq#assign:d~1 {lead}
Aberration, giving GCRS natural direction

## aticq#assign:d~2 {lead}
Light deflection by the Sun, giving BCRS coordinate direction

## aticq#assign:rc, dc {lead}
ICRS astrometric RA, Dec

## atciqz {doc}

    A slightly modified version of the ERFA function ``eraAtciqz``.

    ``eraAtciqz`` performs the transformations between two coordinate systems,
    with the details of the transformation being encoded into the ``astrom`` array.

    The companion function ``eraAticq`` is meant to be its inverse. However, this
    is not true for directions close to the Solar centre, since the light deflection
    calculations are numerically unstable and therefore not reversible.

    This version sidesteps that problem by artificially reducing the light deflection
    for directions which are within 90 arcseconds of the Sun's position. This is the
    same approach used by the ERFA functions above, except that they use a threshold of
    9 arcseconds.

    Parameters
    ----------
    rc : float or `~numpy.ndarray`
        right ascension, radians
    dc : float or `~numpy.ndarray`
        declination, radians
    astrom : eraASTROM array
        ERFA astrometry context, as produced by, e.g. ``eraApci13`` or ``eraApcs13``

    Returns
    --------
    ri : float or `~numpy.ndarray`
    di : float or `~numpy.ndarray`
    

## atciqz#assign:pco {lead}
BCRS coordinate direction (unit vector).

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
    -----------
    time : `~astropy.time.Time`
        time at which to calculate position and velocity of Earth

    Returns
    --------
    earth_pv : `np.ndarray`
        Barycentric position and velocity of Earth, in au and au/day
    earth_helio : `np.ndarray`
        Heliocentric position of Earth in au
    

## prepare_earth_position_vel#import:..solar_system {lead}
this goes here to avoid circular import errors

## prepare_earth_position_vel#assign:earth_pv~1 {lead}
get barycentric position and velocity of earth

## prepare_earth_position_vel#assign:sun {lead}
get heliocentric position of earth, preparing it for passing to erfa.

## prepare_earth_position_vel#assign:earth_pv~2 {lead}
Also prepare earth_pv for passing to erfa, which wants xyz in last
dimension, and pos/vel in one-but-last.
(Note could use np.stack once our minimum numpy version is >=1.10.)
