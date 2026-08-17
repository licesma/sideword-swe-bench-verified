---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This package defines the astrophysics-specific units.  They are also
available in the `astropy.units` namespace.


## <module>#call:set_enabled_units {lead}
To ensure si units of the constants can be interpreted.

## <module>#call:def_unit~1 {lead}
\##########################################################################
LENGTH

## <module>#call:def_unit~4/arg:format {lead}
LaTeX jupiter symbol requires wasysym

## <module>#call:def_unit~5/arg:format {lead}
LaTeX earth symbol requires wasysym

## <module>#call:def_unit~7 {lead}
\##########################################################################
AREAS

## <module>#call:def_unit~8 {lead}
\##########################################################################
ANGULAR MEASUREMENTS

## <module>#call:def_unit~9 {lead}
\##########################################################################
MASS

## <module>#call:def_unit~10/arg:format {lead}
LaTeX jupiter symbol requires wasysym

## <module>#call:def_unit~11/arg:format {lead}
LaTeX earth symbol requires wasysym

## <module>#call:def_unit~14 {lead}
Unified atomic mass unit

## <module>#call:def_unit~15 {lead~1}
\#########################################################################
ENERGY

## <module>#call:def_unit~15 {lead~2}
Here, explicitly convert the planck constant to 'eV s' since the constant
can override that to give a more precise value that takes into account
covariances between e and h.  Eventually, this may also be replaced with
just `_si.Ryd.to(eV)`.

## <module>#call:def_unit~16 {lead}
\##########################################################################
ILLUMINATION

## <module>#call:def_unit~17 {lead}
\##########################################################################
SPECTRAL DENSITY

## <module>#call:def_unit~20 {lead~1}
\##########################################################################
MISCELLANEOUS

## <module>#call:def_unit~20 {lead~2}
Some of these are very FITS-specific and perhaps considered a mistake.
Maybe they should be moved into the FITS format class?
TODO: This is defined by the FITS standard as "relative to the sun".
Is that mass, volume, what?

## <module>#call:def_unit~21 {lead}
\##########################################################################
EVENTS

## <module>#call:def_unit~23 {lead}
\##########################################################################
MISCELLANEOUS

## <module>#del:UnitBase {lead}
\##########################################################################
CLEANUP

## <module>#import:.utils {lead~1}
\##########################################################################
DOCSTRING

## <module>#import:.utils {lead~2}
This generates a docstring for this module that describes all of the
standard units defined here.
