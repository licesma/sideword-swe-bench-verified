---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This module contains convenience functions implementing some of the
algorithms contained within Jean Meeus, 'Astronomical Algorithms',
second edition, 1998, Willmann-Bell.


## _MOON_L_R {lead}
Meeus 1998: table 47.A
  D   M   M'  F   l    r

## _MOON_B {lead}
Meeus 1998: table 47.B
  D   M   M'  F   b

## _MOON_B#item:(0, 0, 1, -3, 777) {lead}
second column

## calc_moon {doc}

    Lunar position model ELP2000-82 of (Chapront-Touze' and Chapront, 1983, 124, 50)

    This is the simplified version of Jean Meeus, Astronomical Algorithms,
    second edition, 1998, Willmann-Bell. Meeus claims approximate accuracy of 10"
    in longitude and 4" in latitude, with no specified time range.

    Tests against JPL ephemerides show accuracy of 10 arcseconds and 50 km over the
    date range CE 1950-2050.

    Parameters
    -----------
    t : `~astropy.time.Time`
        Time of observation.

    Returns
    --------
    skycoord : `~astropy.coordinates.SkyCoord`
        ICRS Coordinate for the body
    

## calc_moon#assign:T {lead}
number of centuries since J2000.0.
This should strictly speaking be in Ephemeris Time, but TDB or TT
will introduce error smaller than intrinsic accuracy of algorithm.

## calc_moon#assign:Lc {lead}
constants that are needed for all calculations

## calc_moon#assign:suml~3 {lead}
ensure units

## calc_moon#assign:jd1, jd2 {lead}
nutation of longitude

## calc_moon#assign:lon {lead}
calculate ecliptic coordinates

## calc_moon#assign:ecliptic_coo {lead}
Meeus algorithm gives GeocentricTrueEcliptic coordinates
