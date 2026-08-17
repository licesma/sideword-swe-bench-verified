---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module>#call:def_unit~1 {lead}
\##########################################################################
LENGTH

## <module>#call:def_unit~8 {lead}
\##########################################################################
AREAS

## <module>#call:def_unit~9 {lead}
\##########################################################################
VOLUMES

## <module>#call:def_unit~16 {lead}
\##########################################################################
MASS

## <module>#call:def_unit~21 {lead}
\##########################################################################
SPEED

## <module>#call:def_unit~22 {lead}
\##########################################################################
FORCE

## <module>#call:def_unit~24 {lead}
\#########################################################################
ENERGY

## <module>#call:def_unit~27 {lead}
\#########################################################################
PRESSURE

## <module>#call:def_unit~28 {lead~1}
\##########################################################################
POWER

## <module>#call:def_unit~28 {lead~2}
Imperial units

## <module>#call:def_unit~29 {lead}
\##########################################################################
TEMPERATURE

## <module>#del:UnitBase {lead}
\##########################################################################
CLEANUP

## <module>#import:.utils {lead~1}
\##########################################################################
DOCSTRING

## <module>#import:.utils {lead~2}
This generates a docstring for this module that describes all of the
standard units defined here.

## enable {doc}

    Enable Imperial units so they appear in results of
    `~astropy.units.UnitBase.find_equivalent_units` and
    `~astropy.units.UnitBase.compose`.

    This may be used with the ``with`` statement to enable Imperial
    units only temporarily.
    

## enable#import:.core {lead}
Local import to avoid cyclical import

## enable#import:inspect {lead}
Local import to avoid polluting namespace
