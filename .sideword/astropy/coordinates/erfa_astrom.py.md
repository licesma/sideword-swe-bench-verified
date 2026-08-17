---
style: numpy
---

## <module>#import:warnings {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This module contains a helper function to fill erfa.astrom struct and a
ScienceState, which allows to speed up coordinate transformations at the
expense of accuracy.


## ErfaAstrom {doc}

    The default provider for astrometry values.
    A utility class to extract the necessary arguments for
    erfa functions from frame attributes, call the corresponding
    erfa functions and return the astrom object.
    

## ErfaAstrom.apco {doc}

        Wrapper for ``erfa.apco``, used in conversions AltAz <-> ICRS and CIRS <-> ICRS.

        Parameters
        ----------
        frame_or_coord : ``astropy.coordinates.BaseCoordinateFrame`` or ``astropy.coordinates.SkyCoord``
            Frame or coordinate instance in the corresponding frame
            for which to calculate the calculate the astrom values.
            For this function, an AltAz or CIRS frame is expected.
        

## ErfaAstrom.apco#if:hasattr(frame_or_coord, "pressure") {lead}
refraction constants

## ErfaAstrom.apco#if:hasattr(frame_or_coord, "pressure")/assign:refa, refb {lead}
this is an AltAz like frame. Calculate refraction

## ErfaAstrom.apco#if:hasattr(frame_or_coord, "pressure")/else/assign:refa, refb {lead}
This is not an AltAz frame, so don't bother computing refraction

## ErfaAstrom.apcs {doc}

        Wrapper for ``erfa.apcs``, used in conversions GCRS <-> ICRS.

        Parameters
        ----------
        frame_or_coord : ``astropy.coordinates.BaseCoordinateFrame`` or ``astropy.coordinates.SkyCoord``
            Frame or coordinate instance in the corresponding frame
            for which to calculate the calculate the astrom values.
            For this function, a GCRS frame is expected.
        

## ErfaAstrom.apio {doc}

        Slightly modified equivalent of ``erfa.apio``, used in conversions AltAz <-> CIRS.

        Since we use a topocentric CIRS frame, we have dropped the steps needed to calculate
        diurnal aberration.

        Parameters
        ----------
        frame_or_coord : ``astropy.coordinates.BaseCoordinateFrame`` or ``astropy.coordinates.SkyCoord``
            Frame or coordinate instance in the corresponding frame
            for which to calculate the calculate the astrom values.
            For this function, an AltAz frame is expected.
        

## ErfaAstrom.apio#assign:sp {lead}
Calculate erfa.apio input parameters.
TIO locator s'

## ErfaAstrom.apio#assign:theta {lead}
Earth rotation angle.

## ErfaAstrom.apio#assign:lon, lat, height {lead}
Longitude and latitude in radians.

## ErfaAstrom.apio#assign:xp, yp {lead}
Polar motion, rotated onto local meridian

## ErfaAstrom.apio#assign:astrom {lead}
we need an empty astrom structure before we fill in the required sections

## ErfaAstrom.apio#assign:r {lead}
Form the rotation matrix, CIRS to apparent [HA,Dec].

## ErfaAstrom.apio#assign:a~1 {lead}
Solve for local Earth rotation angle.

## ErfaAstrom.apio#assign:c {lead}
Solve for polar motion [X,Y] with respect to local meridian.

## ErfaAstrom.apio#assign:astrom["along"] {lead}
Adjusted longitude.

## ErfaAstrom.apio#assign:astrom["sphi"] {lead}
Functions of latitude.

## ErfaAstrom.apio#assign:astrom["refa"], astrom["refb"] {lead~1}
Omit two steps that are zero for a geocentric observer:
Observer's geocentric position and velocity (m, m/s, CIRS).
Magnitude of diurnal aberration vector.

## ErfaAstrom.apio#assign:astrom["refa"], astrom["refb"] {lead~2}
Refraction constants.

## ErfaAstromInterpolator._get_support_points {doc}

        Calculate support points for the interpolation.

        We divide the MJD by the time resolution (as single float64 values),
        and calculate ceil and floor.
        Then we take the unique and sorted values and scale back to MJD.
        This will create a sparse support for non-regular input obstimes.
        

## ErfaAstromInterpolator._get_support_points#assign:mjd_u {lead}
unique already does sorting

## ErfaAstromInterpolator._prepare_earth_position_vel {doc}

        Calculate Earth's position and velocity.

        Uses the coarser grid ``support`` to do the calculation, and interpolates
        onto the finer grid ``obstime``.
        

## ErfaAstromInterpolator._prepare_earth_position_vel#assign:earth_pv {lead}
do interpolation

## ErfaAstromInterpolator._get_c2i {doc}

        Calculate the Celestial-to-Intermediate rotation matrix.

        Uses the coarser grid ``support`` to do the calculation, and interpolates
        onto the finer grid ``obstime``.
        

## ErfaAstromInterpolator._get_cip {doc}

        Find the X, Y coordinates of the CIP and the CIO locator, s.

        Uses the coarser grid ``support`` to do the calculation, and interpolates
        onto the finer grid ``obstime``.
        

## ErfaAstromInterpolator._get_polar_motion {doc}

        Find the two polar motion components in radians.

        Uses the coarser grid ``support`` to do the calculation, and interpolates
        onto the finer grid ``obstime``.
        

## ErfaAstromInterpolator.apco {doc}

        Wrapper for ``erfa.apco``, used in conversions AltAz <-> ICRS and CIRS <-> ICRS.

        Parameters
        ----------
        frame_or_coord : ``astropy.coordinates.BaseCoordinateFrame`` or ``astropy.coordinates.SkyCoord``
            Frame or coordinate instance in the corresponding frame
            for which to calculate the calculate the astrom values.
            For this function, an AltAz or CIRS frame is expected.
        

## ErfaAstromInterpolator.apco#assign:earth_pv, earth_heliocentric {lead}
get the position and velocity arrays for the observatory.  Need to
have xyz in last dimension, and pos/vel in one-but-last.

## ErfaAstromInterpolator.apco#if:hasattr(frame_or_coord, "pressure") {lead}
refraction constants

## ErfaAstromInterpolator.apco#if:hasattr(frame_or_coord, "pressure")/assign:refa, refb {lead}
an AltAz like frame. Include refraction

## ErfaAstromInterpolator.apco#if:hasattr(frame_or_coord, "pressure")/else/assign:refa, refb {lead}
a CIRS like frame - no refraction

## ErfaAstromInterpolator.apcs {doc}

        Wrapper for ``erfa.apci``, used in conversions GCRS <-> ICRS.

        Parameters
        ----------
        frame_or_coord : ``astropy.coordinates.BaseCoordinateFrame`` or ``astropy.coordinates.SkyCoord``
            Frame or coordinate instance in the corresponding frame
            for which to calculate the calculate the astrom values.
            For this function, a GCRS frame is expected.
        

## ErfaAstromInterpolator.apcs#assign:earth_pv, earth_heliocentric {lead}
get the position and velocity arrays for the observatory.  Need to
have xyz in last dimension, and pos/vel in one-but-last.

## erfa_astrom {doc}

    ScienceState to select with astrom provider is used in
    coordinate transformations.
    
