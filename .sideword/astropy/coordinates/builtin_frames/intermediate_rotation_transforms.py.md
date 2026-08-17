---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

Contains the transformation functions for getting to/from ITRS, TEME, GCRS, and CIRS.
These are distinct from the ICRS and AltAz functions because they are just
rotations without aberration corrections or offsets.


## teme_to_itrs_mat {lead}
\# first define helper functions

## teme_to_itrs_mat#assign:gst {lead}
Sidereal time, rotates from ITRS to mean equinox
Use 1982 model for consistency with Vallado et al (2006)
http://www.celestrak.com/publications/aiaa/2006-6753/AIAA-2006-6753.pdf

## teme_to_itrs_mat#assign:xp, yp {lead}
Polar Motion
Do not include TIO locator s' because it is not used in Vallado 2006

## teme_to_itrs_mat#return {lead}
rotation matrix
c2tcio expects a GCRS->CIRS matrix as it's first argument.
Here, we just set that to an I-matrix, because we're already
in TEME and the difference between TEME and CIRS is just the
rotation by the sidereal time rather than the Earth Rotation Angle

## gcrs_to_cirs_mat#return {lead}
celestial-to-intermediate matrix

## cirs_to_itrs_mat#assign:xp, yp {lead}
compute the polar motion p-matrix

## cirs_to_itrs_mat#assign:era {lead}
now determine the Earth Rotation Angle for the input obstime
era00 accepts UT1, so we convert if need be

## cirs_to_itrs_mat#return {lead}
c2tcio expects a GCRS->CIRS matrix, but we just set that to an I-matrix
because we're already in CIRS

## tete_to_itrs_mat {doc}
Compute the polar motion p-matrix at the given time.

    If the nutation-precession matrix is already known, it should be passed in,
    as this is by far the most expensive calculation.
    

## tete_to_itrs_mat#assign:ujd1, ujd2 {lead}
now determine the greenwich apparent sidereal time for the input obstime
we use the 2006A model for consistency with RBPN matrix use in GCRS <-> TETE

## tete_to_itrs_mat#if:rbpn is None/assign:gast {lead}
erfa.gst06a calls pnm06a to calculate rbpn and then gst06. Use it in
favour of getting rbpn with erfa.pnm06a to avoid a possibly large array.

## tete_to_itrs_mat#return {lead}
c2tcio expects a GCRS->CIRS matrix, but we just set that to an I-matrix
because we're already in CIRS equivalent frame

## get_location_gcrs {doc}
Create a GCRS frame at the location and obstime.

    The reference frame z axis must point to the Celestial Intermediate Pole
    (as is the case for CIRS and TETE).

    This function is here to avoid location.get_gcrs(obstime), which would
    recalculate matrices that are already available below (and return a GCRS
    coordinate, rather than a frame with obsgeoloc and obsgeovel).  Instead,
    it uses the private method that allows passing in the matrices.

    

## gcrs_to_tete#decorator:frame_transform_graph.transform {lead}
now the actual transforms

## gcrs_to_tete#assign:rbpn {lead}
Classical NPB matrix, IAU 2006/2000A
(same as in builtin_frames.utils.get_cip).

## gcrs_to_tete#assign:loc_gcrs {lead}
Get GCRS coordinates for the target observer location and time.

## gcrs_to_tete#assign:crepr {lead}
Now we are relative to the correct observer, do the transform to TETE.
These rotations are defined at the geocenter, but can be applied to
topocentric positions as well, assuming rigid Earth. See p57 of
https://www.usno.navy.mil/USNO/astronomical-applications/publications/Circular_179.pdf

## tete_to_gcrs#assign:rbpn {lead}
Compute the pn matrix, and then multiply by its transpose.

## tete_to_gcrs#assign:loc_gcrs {lead}
We now have a GCRS vector for the input location and obstime.
Turn it into a GCRS frame instance.

## tete_to_gcrs#return {lead}
Finally, do any needed offsets (no-op if same obstime and location)

## tete_to_itrs#assign:tete_coo2 {lead}
first get us to TETE at the target obstime, and location (no-op if same)

## tete_to_itrs#assign:pmat {lead}
now get the pmatrix

## itrs_to_tete#assign:pmat {lead}
compute the pmatrix, and then multiply by its transpose

## itrs_to_tete#return {lead}
now do any needed offsets (no-op if same obstime and location)

## gcrs_to_cirs#assign:pmat {lead}
first get the pmatrix

## gcrs_to_cirs#assign:loc_gcrs {lead}
Get GCRS coordinates for the target observer location and time.

## gcrs_to_cirs#assign:crepr {lead}
Now we are relative to the correct observer, do the transform to CIRS.

## cirs_to_gcrs#assign:pmat {lead}
Compute the pmatrix, and then multiply by its transpose,

## cirs_to_gcrs#assign:loc_gcrs {lead}
We now have a GCRS vector for the input location and obstime.
Turn it into a GCRS frame instance.

## cirs_to_gcrs#return {lead}
Finally, do any needed offsets (no-op if same obstime and location)

## cirs_to_itrs#assign:cirs_coo2 {lead}
first get us to CIRS at the target obstime, and location (no-op if same)

## cirs_to_itrs#assign:pmat {lead}
now get the pmatrix

## itrs_to_cirs#assign:pmat {lead}
compute the pmatrix, and then multiply by its transpose

## itrs_to_cirs#return {lead}
now do any needed offsets (no-op if same obstime and location)

## gcrs_to_precessedgeo#decorator:frame_transform_graph.transform {lead}
TODO: implement GCRS<->CIRS if there's call for it.  The thing that's awkward
is that they both have obstimes, so an extra set of transformations are necessary.
so unless there's a specific need for that, better to just have it go through the above
two steps anyway

## gcrs_to_precessedgeo#assign:gcrs_coo {lead}
first get us to GCRS with the right attributes (might be a no-op)

## gcrs_to_precessedgeo#assign:pmat {lead}
now precess to the requested equinox

## precessedgeo_to_gcrs#assign:pmat {lead}
first un-precess

## precessedgeo_to_gcrs#return {lead}
then move to the GCRS that's actually desired

## teme_to_itrs#assign:pmat {lead}
use the pmatrix to transform to ITRS in the source obstime

## teme_to_itrs#return {lead}
transform the ITRS coordinate to the target obstime

## itrs_to_teme#assign:itrs_coo2 {lead}
transform the ITRS coordinate to the target obstime

## itrs_to_teme#assign:pmat {lead}
compute the pmatrix, and then multiply by its transpose

## <module>#call:frame_transform_graph._add_merged_transform~1 {lead}
Create loopback transformations
