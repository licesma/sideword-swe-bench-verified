---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

Contains the transformation functions for getting to/from ecliptic systems.


## _ecliptic_rotation_matrix#assign:jd1, jd2 {lead}
This code calls pmat06 from ERFA, which retrieves the precession
matrix (including frame bias) according to the IAU 2006 model, but
leaves out the nutation. This matches what ERFA does in the ecm06
function and also brings the results closer to what other libraries
give (see https://github.com/astropy/astropy/pull/6508). However,
notice that this makes the name "TrueEcliptic" misleading, and might
be changed in the future (discussion in the same pull request)

## gcrs_to_geoecliptic#assign:gcrs_coo2 {lead}
first get us to a 0 pos/vel GCRS at the target equinox

## geoecliptic_to_gcrs#return {lead}
now do any needed offsets (no-op if same obstime and 0 pos/vel)

## icrs_to_helioecliptic#import:..solar_system {lead}
get barycentric sun coordinate
this goes here to avoid circular import errors

## icrs_to_helioecliptic#assign:heliocart {lead}
offset to heliocentric

## icrs_to_helioecliptic#assign:rmat {lead}
now compute the matrix to precess to the right orientation

## helioecliptic_to_icrs#assign:rmat {lead}
first un-precess from ecliptic to ICRS orientation

## helioecliptic_to_icrs#import:..solar_system {lead~1}
now offset back to barycentric, which is the correct center for ICRS

## helioecliptic_to_icrs#import:..solar_system {lead~2}
this goes here to avoid circular import errors

## helioecliptic_to_icrs#assign:bary_sun_pos {lead}
get barycentric sun coordinate
