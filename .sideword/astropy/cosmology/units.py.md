---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}
Cosmological units and equivalencies.


## __all__#item:"dimensionless_redshift" {lead}
redshift equivalencies

## __all__#item:"with_H0" {lead}
other equivalencies

## redshift {lead~1}
\##############################################################################
Cosmological Units

## redshift {lead~2}
This is not formally a unit, but is used in that way in many contexts, and
an appropriate equivalency is only possible if it's treated as a unit.

## littleh {lead}
This is not formally a unit, but is used in that way in many contexts, and
an appropriate equivalency is only possible if it's treated as a unit (see
https://arxiv.org/pdf/1308.4150.pdf for more)
Also note that h or h100 or h_100 would be a better name, but they either
conflict or have numbers in them, which is disallowed

## dimensionless_redshift {lead}
\##############################################################################
Equivalencies

## dimensionless_redshift {doc}
Allow redshift to be 1-to-1 equivalent to dimensionless.

    It is special compared to other equivalency pairs in that it
    allows this independent of the power to which the redshift is raised,
    and independent of whether it is part of a more complicated unit.
    It is similar to u.dimensionless_angles() in this respect.
    

## redshift_distance#assign:cosmology {lead}
get cosmology: None -> default and process str / class

## redshift_distance#with:default_cosmology.set(cosmology) {trail}
if already cosmo, passes through

## redshift_distance.z_to_distance {doc}
Redshift to distance.

## redshift_distance.distance_to_z {doc}
Distance to redshift.

## redshift_hubble#assign:cosmology {lead}
get cosmology: None -> default and process str / class

## redshift_hubble#with:default_cosmology.set(cosmology) {trail}
if already cosmo, passes through

## redshift_hubble.z_to_hubble {doc}
Redshift to Hubble parameter.

## redshift_hubble.hubble_to_z {doc}
Hubble parameter to redshift.

## redshift_hubble.z_to_littleh {doc}
Redshift to :math:`h`-unit Quantity.

## redshift_hubble.littleh_to_z {doc}
:math:`h`-unit Quantity to redshift.

## redshift_temperature#assign:cosmology {lead}
get cosmology: None -> default and process str / class

## redshift_temperature#with:default_cosmology.set(cosmology) {trail}
if already cosmo, passes through

## with_redshift#assign:cosmology {lead}
get cosmology: None -> default and process str / class

## with_redshift#with:default_cosmology.set(cosmology) {trail}
if already cosmo, passes through

## with_redshift#assign:equivs {trail}
will append as built

## with_redshift#if:hubble {lead}
Hubble <-> Redshift

## with_redshift#if:Tcmb {lead}
CMB Temperature <-> Redshift

## with_redshift#if:distance is not None {lead}
Distance <-> Redshift, but need to choose which distance

## with_redshift#return {lead}
-----------

## with_H0 {lead}
===================================================================

## with_H0 {doc}

    Convert between quantities with little-h and the equivalent physical units.

    Parameters
    ----------
    H0 : None or `~astropy.units.Quantity` ['frequency']
        The value of the Hubble constant to assume. If a
        `~astropy.units.Quantity`, will assume the quantity *is* ``H0``. If
        `None` (default), use the ``H0`` attribute from
        :mod:`~astropy.cosmology.default_cosmology`.

    References
    ----------
    For an illuminating discussion on why you may or may not want to use
    little-h at all, see https://arxiv.org/pdf/1308.4150.pdf
    

## <module>#call:u.add_enabled_equivalencies {lead}
===================================================================
Enable the set of default equivalencies.
If the cosmology package is imported, this is added to the list astropy-wide.

## <module>#if:__doc__ is not None {lead~1}
=============================================================================
DOCSTRING

## <module>#if:__doc__ is not None {lead~2}
This generates a docstring for this module that describes all of the
standard units defined here.
