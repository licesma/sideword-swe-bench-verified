---
style: plain
---

## <module>#import:erfa {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

Contains the transformation functions for getting to "observed" systems from ICRS.


## icrs_to_observed#assign:is_unitspherical {lead}
if the data are UnitSphericalRepresentation, we can skip the distance calculations

## icrs_to_observed#assign:astrom {lead}
first set up the astrometry context for ICRS<->observed

## icrs_to_observed#if:is_unitspherical~1 {lead}
correct for parallax to find BCRS direction from observer (as in erfa.pmpx)

## icrs_to_observed#assign:cirs_ra, cirs_dec {lead}
convert to topocentric CIRS

## icrs_to_observed#if:isinstance(observed_frame, AltAz) {lead}
now perform observed conversion

## observed_to_icrs#assign:is_unitspherical {lead}
if the data are UnitSphericalRepresentation, we can skip the distance calculations

## observed_to_icrs#if:isinstance(observed_coo, AltAz)/assign:coord_type {lead}
the 'A' indicates zen/az inputs

## observed_to_icrs#assign:astrom {lead}
first set up the astrometry context for ICRS<->CIRS at the observed_coo time

## observed_to_icrs#assign:cirs_ra, cirs_dec {lead}
Topocentric CIRS

## observed_to_icrs#assign:bcrs_ra, bcrs_dec {lead}
BCRS (Astrometric) direction to source

## observed_to_icrs#if:is_unitspherical~2 {lead}
Correct for parallax to get ICRS representation

## <module>#call:frame_transform_graph._add_merged_transform~1 {lead}
Create loopback transformations

## <module>#call:frame_transform_graph._add_merged_transform~2/arg:HADec~1 {post}
for now we just implement this through ICRS to make sure we get everything
covered
Before, this was using CIRS as intermediate frame, however this is much
slower than the direct observed<->ICRS transform added in 4.3
due to how the frame attribute broadcasting works, see
https://github.com/astropy/astropy/pull/10994#issuecomment-722617041
