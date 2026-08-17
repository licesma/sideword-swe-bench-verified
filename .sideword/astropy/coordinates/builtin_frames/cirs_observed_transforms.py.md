---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

Contains the transformation functions for getting to "observed" systems from CIRS.


## cirs_to_observed#assign:is_unitspherical {lead}
if the data are UnitSphericalRepresentation, we can skip the distance calculations

## cirs_to_observed#assign:usrepr {lead}
We used to do "astrometric" corrections here, but these are no longer necesssary
CIRS has proper topocentric behaviour

## cirs_to_observed#assign:astrom {lead}
first set up the astrometry context for CIRS<->observed

## cirs_to_observed#if:is_unitspherical/else/assign:rep {lead}
since we've transformed to CIRS at the observatory location, just use CIRS distance

## observed_to_cirs#if:isinstance(observed_coo, AltAz)/assign:coord_type {lead}
the 'A' indicates zen/az inputs

## observed_to_cirs#assign:astrom {lead}
first set up the astrometry context for ICRS<->CIRS at the observed_coo time

## observed_to_cirs#return {lead}
this final transform may be a no-op if the obstimes and locations are the same
