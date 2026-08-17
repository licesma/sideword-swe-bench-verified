---
style: plain
---

## <module> {lead}
This file includes the definition of a mix-in class that provides the low-
and high-level WCS API to the astropy.wcs.WCS object. We keep this code
isolated in this mix-in class to avoid making the main wcs.py file too
long.

## <module>#assign:VELOCITY_FRAMES['GALACTOC'] {lead~1}
The spectra velocity frames below are needed for FITS spectral WCS
 (see Greisen 06 table 12) but aren't yet defined as real
astropy.coordinates frames, so we instead define them here as instances
of existing coordinate frames with offset velocities. In future we should
make these real frames so that users can more easily recognize these
velocity frames when used in SpectralCoord.

## <module>#assign:VELOCITY_FRAMES['GALACTOC'] {lead~2}
This frame is defined as a velocity of 220 km/s in the
direction of l=90, b=0. The rotation velocity is defined
in:

  Kerr and Lynden-Bell 1986, Review of galactic constants.

NOTE: this may differ from the assumptions of galcen_v_sun
in the Galactocentric frame - the value used here is
the one adopted by the WCS standard for spectral
transformations.

## <module>#assign:VELOCITY_FRAMES['LOCALGRP'] {lead}
This frame is defined as a velocity of 300 km/s in the
direction of l=90, b=0. This is defined in:

  Transactions of the IAU Vol. XVI B Proceedings of the
  16th General Assembly, Reports of Meetings of Commissions:
  Comptes Rendus Des Séances Des Commissions, Commission 28,
  p201.

Note that these values differ from those used by CASA
(308 km/s towards l=105, b=-7) but we use the above values
since these are the ones defined in Greisen et al (2006).

## <module>#assign:VELOCITY_FRAMES['CMBDIPOL'] {lead}
This frame is defined as a velocity of 368 km/s in the
direction of l=263.85, b=48.25. This is defined in:

  Bennett et al. (2003), First-Year Wilkinson Microwave
  Anisotropy Probe (WMAP) Observations: Preliminary Maps
  and Basic Results

Note that in that paper, the dipole is expressed as a
temperature (T=3.346 +/- 0.017mK)

## CTYPE_TO_UCD1 {lead~1}
Mapping from CTYPE axis name to UCD1

## CTYPE_TO_UCD1#key:RA {lead}
Celestial coordinates

## CTYPE_TO_UCD1#key:FREQ {lead}
Spectral coordinates (WCS paper 3)

## CTYPE_TO_UCD1#key:FREQ {trail}
Frequency

## CTYPE_TO_UCD1#key:ENER {trail}
Energy

## CTYPE_TO_UCD1#key:WAVN {trail}
Wavenumber

## CTYPE_TO_UCD1#key:WAVE {trail}
Vacuum wavelength

## CTYPE_TO_UCD1#key:VRAD {trail}
Radio velocity

## CTYPE_TO_UCD1#key:VOPT {trail}
Optical velocity

## CTYPE_TO_UCD1#key:ZOPT {trail}
Redshift

## CTYPE_TO_UCD1#key:AWAV {trail}
Air wavelength

## CTYPE_TO_UCD1#key:VELO {trail}
Apparent radial velocity

## CTYPE_TO_UCD1#key:BETA {trail}
Beta factor (v/c)

## CTYPE_TO_UCD1#key:STOKES {trail}
STOKES parameters

## CTYPE_TO_UCD1#key:TIME {lead}
Time coordinates (https://www.aanda.org/articles/aa/pdf/2015/02/aa24653-14.pdf)

## CTYPE_TO_UCD1#key:DIST {lead}
Distance coordinates

## CTYPE_TO_UCD1 {lead~2}
UT() and TT() are handled separately in world_axis_physical_types

## CTYPE_TO_UCD1_CUSTOM {lead}
Keep a list of additional custom mappings that have been registered. This
is kept as a list in case nested context managers are used

## FITSWCSAPIMixin {doc}

    A mix-in class that is intended to be inherited by the
    :class:`~astropy.wcs.WCS` class and provides the low- and high-level WCS API
    

## FITSWCSAPIMixin.world_axis_physical_types#for:ctype in self.wcs.ctype {lead}
TODO: need to support e.g. TT(TAI)

## FITSWCSAPIMixin.axis_correlation_matrix#if:self.has_distortion {lead}
If there are any distortions present, we assume that there may be
correlations between all axes. Maybe if some distortions only apply
to the image plane we can improve this?

## FITSWCSAPIMixin.axis_correlation_matrix#assign:matrix {lead}
Assuming linear world coordinates along each axis, the correlation
matrix would be given by whether or not the PC matrix is zero

## FITSWCSAPIMixin.axis_correlation_matrix#assign:celestial {lead}
We now need to check specifically for celestial coordinates since
these can assume correlations because of spherical distortions. For
each celestial coordinate we copy over the pixel dependencies from
the other celestial coordinates.

## FITSWCSAPIMixin.world_to_pixel_values#import:astropy.wcs.wcs {lead}
avoid circular import

## FITSWCSAPIMixin.world_to_pixel_values#try/except:NoConvergence/assign:pixel {lead}
use best_solution contained in the exception and format the same
way as all_world2pix does (using _array_converter)

## FITSWCSAPIMixin._get_components_and_classes#assign:wcs_hash {lead~1}
The aim of this function is to return whatever is needed for
world_axis_object_components and world_axis_object_classes. It's easier
to figure it out in one go and then return the values and let the
properties return part of it.

## FITSWCSAPIMixin._get_components_and_classes#assign:wcs_hash {lead~2}
Since this method might get called quite a few times, we need to cache
it. We start off by defining a hash based on the attributes of the
WCS that matter here (we can't just use the WCS object as a hash since
it is mutable)

## FITSWCSAPIMixin._get_components_and_classes#if:getattr(self, '_components_and_classes_cache', None) is not None {lead}
If the cache is present, we need to check that the 'hash' matches.

## FITSWCSAPIMixin._get_components_and_classes#import:astropy.wcs.utils {lead}
Avoid circular imports by importing here

## FITSWCSAPIMixin._get_components_and_classes#if:self.has_celestial {lead}
Let's start off by checking whether the WCS has a pair of celestial
components

## FITSWCSAPIMixin._get_components_and_classes#if:self.has_celestial/try/except:ValueError/assign:celestial_frame {lead}
Some WCSes, e.g. solar, can be recognized by WCSLIB as being
celestial but we don't necessarily have frames for them.

## FITSWCSAPIMixin._get_components_and_classes#if:self.has_spectral {lead}
Next, we check for spectral components

## FITSWCSAPIMixin._get_components_and_classes#if:self.has_spectral/assign:ispec {lead}
Find index of spectral coordinate

## FITSWCSAPIMixin._get_components_and_classes#if:self.has_spectral/if:np.isnan(self.wcs.obsgeo[0]) {lead~1}
Determine observer location and velocity

## FITSWCSAPIMixin._get_components_and_classes#if:self.has_spectral/if:np.isnan(self.wcs.obsgeo[0]) {lead~2}
TODO: determine how WCS standard would deal with observer on a
spacecraft far from earth. For now assume the obsgeo parameters,
if present, give the geocentric observer location.

## FITSWCSAPIMixin._get_components_and_classes#if:self.has_spectral/if:np.isnan(self.wcs.obsgeo[0])/else/assign:tscale {lead}
Get the time scale from TIMESYS or fall back to 'utc'

## FITSWCSAPIMixin._get_components_and_classes#if:self.has_spectral/if:self.has_celestial and celestial_frame is not None {lead~1}
Determine target

## FITSWCSAPIMixin._get_components_and_classes#if:self.has_spectral/if:self.has_celestial and celestial_frame is not None {lead~2}
This is tricker. In principle the target for each pixel is the
celestial coordinates of the pixel, but we then need to be very
careful about SSYSOBS which is tricky. For now, we set the
target using the reference celestial coordinate in the WCS (if
any).

## FITSWCSAPIMixin._get_components_and_classes#if:self.has_spectral/if:self.has_celestial and celestial_frame is not None/assign:target~1 {lead~1}
NOTE: celestial_frame was defined higher up

## FITSWCSAPIMixin._get_components_and_classes#if:self.has_spectral/if:self.has_celestial and celestial_frame is not None/assign:target~1 {lead~2}
NOTE: we set the distance explicitly to avoid warnings in SpectralCoord

## FITSWCSAPIMixin._get_components_and_classes#if:self.has_spectral/if:observer is not None {lead}
SpectralCoord does not work properly if either observer or target
are not convertible to ICRS, so if this is the case, we (for now)
drop the observer and target from the SpectralCoord and warn the
user.

## FITSWCSAPIMixin._get_components_and_classes#if:self.has_spectral/if:ctype == 'ZOPT' {lead}
NOTE: below we include Quantity in classes['spectral'] instead
of SpectralCoord - this is because we want to also be able to
accept plain quantities.

## FITSWCSAPIMixin._get_components_and_classes.redshift_from_spectralcoord#if:observer is None or spectralcoord.observer is None or spectralcoord.target is None {lead}
TODO: check target is consistent between WCS and SpectralCoord,
if they are not the transformation doesn't make conceptual sense.

## FITSWCSAPIMixin._get_components_and_classes.beta_from_spectralcoord#assign:doppler_equiv {lead}
TODO: check target is consistent between WCS and SpectralCoord,
if they are not the transformation doesn't make conceptual sense.

## FITSWCSAPIMixin._get_components_and_classes.value_from_spectralcoord#if:observer is None or spectralcoord.observer is None or spectralcoord.target is None {lead}
TODO: check target is consistent between WCS and SpectralCoord,
if they are not the transformation doesn't make conceptual sense.

## FITSWCSAPIMixin._get_components_and_classes#if:'time' in self.world_axis_physical_types {lead}
We can then make sure we correctly return Time objects where appropriate
(https://www.aanda.org/articles/aa/pdf/2015/02/aa24653-14.pdf)

## FITSWCSAPIMixin._get_components_and_classes#if:'time' in self.world_axis_physical_types/for:i in range(self.naxis)/if:self.world_axis_physical_types[i] == 'time'/assign:reference_time_delta {lead}
Initialize delta

## FITSWCSAPIMixin._get_components_and_classes#if:'time' in self.world_axis_physical_types/for:i in range(self.naxis)/if:self.world_axis_physical_types[i] == 'time'/assign:scale {lead}
Extract time scale

## FITSWCSAPIMixin._get_components_and_classes#if:'time' in self.world_axis_physical_types/for:i in range(self.naxis)/if:self.world_axis_physical_types[i] == 'time'/if:'(' in scale {lead}
Drop sub-scales

## FITSWCSAPIMixin._get_components_and_classes#if:'time' in self.world_axis_physical_types/for:i in range(self.naxis)/if:self.world_axis_physical_types[i] == 'time'/if:scale == 'gps' {lead}
TODO: consider having GPS as a scale in Time
For now GPS is not a scale, we approximate this by TAI - 19s

## FITSWCSAPIMixin._get_components_and_classes#if:'time' in self.world_axis_physical_types/for:i in range(self.naxis)/if:self.world_axis_physical_types[i] == 'time'/assign:trefpos {lead}
Determine location

## FITSWCSAPIMixin._get_components_and_classes#if:'time' in self.world_axis_physical_types/for:i in range(self.naxis)/if:self.world_axis_physical_types[i] == 'time'/if:trefpos.startswith('topocent')/if:np.any(np.isnan(self.wcs.obsgeo[:3])) {lead}
Note that some headers use TOPOCENT instead of TOPOCENTER

## FITSWCSAPIMixin._get_components_and_classes#if:'time' in self.world_axis_physical_types/for:i in range(self.naxis)/if:self.world_axis_physical_types[i] == 'time'/if:trefpos.startswith('topocent')/else/call:warnings.warn {lead}
TODO: implement support for more locations when Time supports it

## FITSWCSAPIMixin._get_components_and_classes#for:i in range(self.naxis) {lead}
Fallback: for any remaining components that haven't been identified, just
return Quantity as the class to use

## FITSWCSAPIMixin._get_components_and_classes#assign:self._components_and_classes_cache {lead}
Keep a cached version of result
