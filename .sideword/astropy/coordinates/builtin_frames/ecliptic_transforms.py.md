---
style: plain
---

## <module>#import:erfa {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

Contains the transformation functions for getting to/from ecliptic systems.


## _mean_ecliptic_rotation_matrix#return {lead}
This code just calls ecm06, which uses the precession matrix according to the
IAU 2006 model, but leaves out nutation. This brings the results closer to what
other libraries give (see https://github.com/astropy/astropy/pull/6508).

## _true_ecliptic_rotation_matrix#assign:jd1, jd2 {lead}
This code calls the same routines as done in pnm06a from ERFA, which
retrieves the precession matrix (including frame bias) according to
the IAU 2006 model, and including the nutation.
This family of systems is less popular
(see https://github.com/astropy/astropy/pull/6508).

## _true_ecliptic_rotation_matrix#assign:gamb, phib, psib, epsa {lead}
Here, we call the three routines from erfa.pnm06a separately,
so that we can keep the nutation for calculating the true obliquity
(which is a fairly expensive operation); see gh-11000.
pnm06a: Fukushima-Williams angles for frame bias and precession.
(ERFA names short for F-W's gamma_bar, phi_bar, psi_bar and epsilon_A).

## _true_ecliptic_rotation_matrix#assign:dpsi, deps {lead}
pnm06a: Nutation components (in longitude and obliquity).

## _true_ecliptic_rotation_matrix#assign:rnpb {lead}
pnm06a: Equinox based nutation x precession x bias matrix.

## _true_ecliptic_rotation_matrix#assign:obl {lead}
calculate the true obliquity of the ecliptic

## _obliquity_only_rotation_matrix#return {lead}
This code only accounts for the obliquity,
which can be passed explicitly.
The default value is the IAU 1980 value for J2000,
which is computed using obl80 from ERFA:

obl = erfa.obl80(EQUINOX_J2000.jd1, EQUINOX_J2000.jd2) * u.radian

## gcrs_to_geoecliptic#decorator:frame_transform_graph.transform {lead}
MeanEcliptic frames

## gcrs_to_geoecliptic#assign:gcrs_coo2 {lead}
first get us to a 0 pos/vel GCRS at the target equinox

## geoecliptic_to_gcrs#return {lead}
now do any needed offsets (no-op if same obstime and 0 pos/vel)

## icrs_to_helioecliptic#assign:ssb_from_sun {lead}
get the offset of the barycenter from the Sun

## icrs_to_helioecliptic#assign:rmat {lead}
now compute the matrix to precess to the right orientation

## helioecliptic_to_icrs#assign:rmat {lead}
first un-precess from ecliptic to ICRS orientation

## helioecliptic_to_icrs#assign:sun_from_ssb {lead}
now offset back to barycentric, which is the correct center for ICRS

## gcrs_to_true_geoecliptic#decorator:frame_transform_graph.transform {lead}
TrueEcliptic frames

## gcrs_to_true_geoecliptic#assign:gcrs_coo2 {lead}
first get us to a 0 pos/vel GCRS at the target equinox

## true_geoecliptic_to_gcrs#return {lead}
now do any needed offsets (no-op if same obstime and 0 pos/vel)

## icrs_to_true_helioecliptic#assign:ssb_from_sun {lead}
get the offset of the barycenter from the Sun

## icrs_to_true_helioecliptic#assign:rmat {lead}
now compute the matrix to precess to the right orientation

## true_helioecliptic_to_icrs#assign:rmat {lead}
first un-precess from ecliptic to ICRS orientation

## true_helioecliptic_to_icrs#assign:sun_from_ssb {lead}
now offset back to barycentric, which is the correct center for ICRS

## ecliptic_to_iau76_icrs#decorator:frame_transform_graph.transform {lead}
Other ecliptic frames

## ecliptic_to_iau76_icrs#assign:rmat {lead}
first un-precess from ecliptic to ICRS orientation

## ecliptic_to_iau76_icrs#assign:sun_from_ssb {lead}
now offset back to barycentric, which is the correct center for ICRS

## icrs_to_iau76_ecliptic#assign:ssb_from_sun {lead}
get the offset of the barycenter from the Sun

## icrs_to_iau76_ecliptic#assign:rmat {lead}
now compute the matrix to precess to the right orientation

## <module>#call:frame_transform_graph._add_merged_transform~1 {lead}
Create loopback transformations
