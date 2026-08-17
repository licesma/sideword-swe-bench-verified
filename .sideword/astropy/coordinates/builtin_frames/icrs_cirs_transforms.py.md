---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

Contains the transformation functions for getting from ICRS/HCRS to CIRS and
anything in between (currently that means GCRS)


## icrs_to_cirs#decorator:frame_transform_graph.transform {lead}
First the ICRS/CIRS related transforms

## icrs_to_cirs#assign:jd1, jd2 {lead}
first set up the astrometry context for ICRS<->CIRS

## icrs_to_cirs#if:icrs_coo.data.get_name() == 'unitspherical' or icrs_coo.data.to_cartesian().x.unit == u.one/assign:usrepr {lead}
if no distance, just do the infinite-distance/no parallax calculation

## icrs_to_cirs#if:icrs_coo.data.get_name() == 'unitspherical' or icrs_coo.data.to_cartesian().x.unit == u.one/else/assign:astrom_eb {lead}
When there is a distance,  we first offset for parallax to get the
astrometric coordinate direction and *then* run the ERFA transform for
no parallax/PM. This ensures reversibility and is more sensible for
inside solar system objects

## cirs_to_icrs#assign:jd1, jd2 {lead}
set up the astrometry context for ICRS<->cirs and then convert to
astrometric coordinate direction

## cirs_to_icrs#if:cirs_coo.data.get_name() == 'unitspherical' or cirs_coo.data.to_cartesian().x.unit == u.one/assign:newrep {lead}
if no distance, just use the coordinate direction to yield the
infinite-distance/no parallax answer

## cirs_to_icrs#if:cirs_coo.data.get_name() == 'unitspherical' or cirs_coo.data.to_cartesian().x.unit == u.one/assign:newrep {post}
When there is a distance, apply the parallax/offset to the SSB as the
last step - ensures round-tripping with the icrs_to_cirs transform

## cirs_to_icrs#if:cirs_coo.data.get_name() == 'unitspherical' or cirs_coo.data.to_cartesian().x.unit == u.one/else/assign:intermedrep {lead}
the distance in intermedrep is *not* a real distance as it does not
include the offset back to the SSB

## cirs_to_cirs#if:np.all(from_coo.obstime == to_frame.obstime)/else/return {lead}
the CIRS<-> CIRS transform actually goes through ICRS.  This has a
subtle implication that a point in CIRS is uniquely determined
by the corresponding astrometric ICRS coordinate *at its
current time*.  This has some subtle implications in terms of GR, but
is sort of glossed over in the current scheme because we are dropping
distances anyway.

## icrs_to_gcrs#decorator:frame_transform_graph.transform {lead}
Now the GCRS-related transforms to/from ICRS

## icrs_to_gcrs#assign:pv {lead}
first set up the astrometry context for ICRS<->GCRS. There are a few steps...
get the position and velocity arrays for the observatory.  Need to
have xyz in last dimension, and pos/vel in one-but-last.
(Note could use np.stack once our minimum numpy version is >=1.10.)

## icrs_to_gcrs#assign:jd1, jd2 {lead}
find the position and velocity of earth

## icrs_to_gcrs#assign:astrom {lead}
get astrometry context object, astrom.

## icrs_to_gcrs#if:icrs_coo.data.get_name() == 'unitspherical' or icrs_coo.data.to_cartesian().x.unit == u.one/assign:usrepr {lead}
if no distance, just do the infinite-distance/no parallax calculation

## icrs_to_gcrs#if:icrs_coo.data.get_name() == 'unitspherical' or icrs_coo.data.to_cartesian().x.unit == u.one/else/assign:astrom_eb {lead}
When there is a distance,  we first offset for parallax to get the
BCRS coordinate direction and *then* run the ERFA transform for no
parallax/PM. This ensures reversibility and is more sensible for
inside solar system objects

## gcrs_to_icrs#assign:pv {lead}
set up the astrometry context for ICRS<->GCRS and then convert to BCRS
coordinate direction

## gcrs_to_icrs#if:gcrs_coo.data.get_name() == 'unitspherical' or gcrs_coo.data.to_cartesian().x.unit == u.one/assign:newrep {lead}
if no distance, just use the coordinate direction to yield the
infinite-distance/no parallax answer

## gcrs_to_icrs#if:gcrs_coo.data.get_name() == 'unitspherical' or gcrs_coo.data.to_cartesian().x.unit == u.one/assign:newrep {post}
When there is a distance, apply the parallax/offset to the SSB as the
last step - ensures round-tripping with the icrs_to_gcrs transform

## gcrs_to_icrs#if:gcrs_coo.data.get_name() == 'unitspherical' or gcrs_coo.data.to_cartesian().x.unit == u.one/else/assign:intermedrep {lead}
the distance in intermedrep is *not* a real distance as it does not
include the offset back to the SSB

## gcrs_to_gcrs#if:np.all(from_coo.obstime == to_frame.obstime) and np.all(from_coo.obsgeoloc == to_frame.obsgeoloc)/else/return {lead}
like CIRS, we do this self-transform via ICRS

## gcrs_to_hcrs#if:np.any(gcrs_coo.obstime != hcrs_frame.obstime)/assign:frameattrs {lead}
if they GCRS obstime and HCRS obstime are not the same, we first
have to move to a GCRS where they are.

## gcrs_to_hcrs#assign:pv {lead}
set up the astrometry context for ICRS<->GCRS and then convert to ICRS
coordinate direction

## gcrs_to_hcrs#assign:i_ra {lead}
convert to Quantity objects

## gcrs_to_hcrs#if:gcrs_coo.data.get_name() == 'unitspherical' or gcrs_coo.data.to_cartesian().x.unit == u.one/assign:newrep {lead}
if no distance, just use the coordinate direction to yield the
infinite-distance/no parallax answer

## gcrs_to_hcrs#if:gcrs_coo.data.get_name() == 'unitspherical' or gcrs_coo.data.to_cartesian().x.unit == u.one/assign:newrep/arg:lat {post}
When there is a distance, apply the parallax/offset to the
Heliocentre as the last step to ensure round-tripping with the
hcrs_to_gcrs transform

## gcrs_to_hcrs#if:gcrs_coo.data.get_name() == 'unitspherical' or gcrs_coo.data.to_cartesian().x.unit == u.one/else/assign:intermedrep {lead}
Note that the distance in intermedrep is *not* a real distance as it
does not include the offset back to the Heliocentre

## gcrs_to_hcrs#if:gcrs_coo.data.get_name() == 'unitspherical' or gcrs_coo.data.to_cartesian().x.unit == u.one/else/assign:eh~1 {lead}
astrom['eh'] and astrom['em'] contain Sun to observer unit vector,
and distance, respectively. Shapes are (X) and (X,3), where (X) is the
shape resulting from broadcasting the shape of the times object
against the shape of the pv array.
broadcast em to eh and scale eh

## hcrs_to_icrs#if:isinstance(hcrs_coo.data, UnitSphericalRepresentation) {lead}
this is just an origin translation so without a distance it cannot go ahead

## icrs_to_hcrs#if:isinstance(icrs_coo.data, UnitSphericalRepresentation) {lead}
this is just an origin translation so without a distance it cannot go ahead

## hcrs_to_hcrs#if:np.all(from_coo.obstime == to_frame.obstime)/else/return {lead}
like CIRS, we do this self-transform via ICRS
