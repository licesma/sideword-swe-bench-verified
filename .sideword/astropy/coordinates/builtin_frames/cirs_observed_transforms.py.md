---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

Contains the transformation functions for getting to "observed" systems from CIRS.
Currently that just means AltAz.


## cirs_to_altaz#if:np.any(cirs_coo.obstime != altaz_frame.obstime)/assign:cirs_coo {lead}
the only frame attribute for the current CIRS is the obstime, but this
would need to be updated if a future change allowed specifying an
Earth location algorithm or something

## cirs_to_altaz#assign:obstime {lead}
we use the same obstime everywhere now that we know they're the same

## cirs_to_altaz#assign:is_unitspherical {lead}
if the data are UnitSphericalRepresentation, we can skip the distance calculations

## cirs_to_altaz#if:is_unitspherical~1/else/assign:loccirs {lead}
compute an "astrometric" ra/dec -i.e., the direction of the
displacement vector from the observer to the target in CIRS

## cirs_to_altaz#assign:jd1, jd2 {lead}
first set up the astrometry context for CIRS<->AltAz

## cirs_to_altaz#assign:astrom/arg:xp {trail}
polar motion

## cirs_to_altaz#assign:astrom/arg:altaz_frame.pressure.value {lead}
all below are already in correct units because they are QuantityFrameAttribues

## cirs_to_altaz#if:is_unitspherical~2/else/assign:locitrs {lead}
now we get the distance as the cartesian distance from the earth
location to the coordinate location

## altaz_to_cirs#assign:jd1, jd2 {lead}
first set up the astrometry context for ICRS<->CIRS at the altaz_coo time

## altaz_to_cirs#assign:astrom/arg:xp {trail}
polar motion

## altaz_to_cirs#assign:astrom/arg:altaz_coo.pressure.value {lead}
all below are already in correct units because they are QuantityFrameAttribues

## altaz_to_cirs#assign:cirs_ra, cirs_dec {lead}
the 'A' indicates zen/az inputs

## altaz_to_cirs#if:isinstance(altaz_coo.data, UnitSphericalRepresentation) or altaz_coo.cartesian.x.unit == u.one/assign:cirs_at_aa_time {post}
treat the output of atoiq as an "astrometric" RA/DEC, so to get the
actual RA/Dec from the observers vantage point, we have to reverse
the vector operation of cirs_to_altaz (see there for more detail)

## altaz_to_cirs#return {lead}
this final transform may be a no-op if the obstimes are the same

## altaz_to_altaz#return {lead}
for now we just implement this through CIRS to make sure we get everything
covered
