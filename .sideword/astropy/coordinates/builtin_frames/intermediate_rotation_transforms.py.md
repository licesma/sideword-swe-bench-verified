---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

Contains the transformation functions for getting to/from ITRS, GCRS, and CIRS.
These are distinct from the ICRS and AltAz functions because they are just
rotations without aberration corrections or offsets.


## gcrs_to_cirs_mat {lead}
\# first define helper functions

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

## gcrs_to_cirs#decorator:frame_transform_graph.transform {lead}
now the actual transforms

## gcrs_to_cirs#assign:gcrs_coo2 {lead}
first get us to a 0 pos/vel GCRS at the target obstime

## gcrs_to_cirs#assign:pmat {lead}
now get the pmatrix

## cirs_to_gcrs#assign:pmat {lead}
compute the pmatrix, and then multiply by its transpose

## cirs_to_gcrs#return {lead}
now do any needed offsets (no-op if same obstime and 0 pos/vel)

## cirs_to_itrs#assign:cirs_coo2 {lead}
first get us to CIRS at the target obstime

## cirs_to_itrs#assign:pmat {lead}
now get the pmatrix

## itrs_to_cirs#assign:pmat {lead}
compute the pmatrix, and then multiply by its transpose

## itrs_to_cirs#return {lead}
now do any needed offsets (no-op if same obstime)

## itrs_to_itrs#return {lead}
this self-transform goes through CIRS right now, which implicitly also
goes back to ICRS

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
