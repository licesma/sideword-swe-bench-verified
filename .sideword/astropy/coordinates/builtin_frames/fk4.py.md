---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## FK4 {doc}

    A coordinate or frame in the FK4 system.

    Note that this is a barycentric version of FK4 - that is, the origin for
    this frame is the Solar System Barycenter, *not* the Earth geocenter.

    The frame attributes are listed under **Other Parameters**.
    

## fk4_to_fk4#decorator:frame_transform_graph.transform {lead}
the "self" transform

## fk4_to_fk4#assign:fnoe_w_eqx1 {lead}
deceptively complicated: need to transform to No E-terms FK4, precess, and
then come back, because precession is non-trivial with E-terms

## FK4NoETerms {doc}

    A coordinate or frame in the FK4 system, but with the E-terms of aberration
    removed.

    The frame attributes are listed under **Other Parameters**.
    

## FK4NoETerms._precession_matrix {doc}

        Compute and return the precession matrix for FK4 using Newcomb's method.
        Used inside some of the transformation functions.

        Parameters
        ----------
        oldequinox : `~astropy.time.Time`
            The equinox to precess from.
        newequinox : `~astropy.time.Time`
            The equinox to precess to.

        Returns
        -------
        newcoord : array
            The precession matrix to transform to the new equinox
        

## fk4noe_to_fk4noe#decorator:frame_transform_graph.transform {lead}
the "self" transform

## fk4_e_terms {lead}
FK4-NO-E to/from FK4 ----------------------------->
Unlike other frames, this module include *two* frame classes for FK4
coordinates - one including the E-terms of aberration (FK4), and
one not including them (FK4NoETerms). The following functions
implement the transformation between these two.

## fk4_e_terms {doc}

    Return the e-terms of aberration vector.

    Parameters
    ----------
    equinox : Time object
        The equinox for which to compute the e-terms
    

## fk4_e_terms#assign:k~1 {lead}
Constant of aberration at J2000; from Explanatory Supplement to the
Astronomical Almanac (Seidelmann, 2005).

## fk4_e_terms#assign:k~1 {trail}
in degrees (v_earth/c ~ 1e-4 rad ~ 0.0057 deg)

## fk4_e_terms#assign:e {lead}
Eccentricity of the Earth's orbit

## fk4_e_terms#assign:g~1 {lead}
Mean longitude of perigee of the solar orbit

## fk4_e_terms#assign:o~1 {lead}
Obliquity of the ecliptic

## fk4_to_fk4_no_e#assign:rep~1 {lead}
Extract cartesian vector

## fk4_to_fk4_no_e#assign:d_orig {lead}
Find distance (for re-normalization)

## fk4_to_fk4_no_e#assign:eterms_a {lead}
Apply E-terms of aberration. Note that this depends on the equinox (not
the observing time/epoch) of the coordinates. See issue #1496 for a
discussion of this.

## fk4_to_fk4_no_e#assign:d_new {lead}
Find new distance (for re-normalization)

## fk4_to_fk4_no_e#assign:rep~4 {lead}
Renormalize

## fk4_to_fk4_no_e#if:isinstance(fk4coord.data, UnitSphericalRepresentation) {lead}
now re-cast into an appropriate Representation, and precess if need be

## fk4_to_fk4_no_e#assign:newobstime {lead}
if no obstime was given in the new frame, use the old one for consistency

## fk4_to_fk4_no_e#if:fk4coord.equinox != fk4noeframe.equinox/assign:fk4noe {lead}
precession

## fk4_no_e_to_fk4#if:fk4noecoord.equinox != fk4frame.equinox {lead}
first precess, if necessary

## fk4_no_e_to_fk4#assign:rep~1 {lead}
Extract cartesian vector

## fk4_no_e_to_fk4#assign:d_orig {lead}
Find distance (for re-normalization)

## fk4_no_e_to_fk4#assign:eterms_a {lead}
Apply E-terms of aberration. Note that this depends on the equinox (not
the observing time/epoch) of the coordinates. See issue #1496 for a
discussion of this.

## fk4_no_e_to_fk4#assign:d_new {lead}
Find new distance (for re-normalization)

## fk4_no_e_to_fk4#assign:rep~3 {lead}
Renormalize

## fk4_no_e_to_fk4#if:isinstance(fk4noecoord.data, UnitSphericalRepresentation) {lead}
now re-cast into an appropriate Representation, and precess if need be
