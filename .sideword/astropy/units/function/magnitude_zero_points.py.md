---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module>#del:UnitBase {lead}
\##########################################################################
CLEANUP

## <module>#import:..utils {lead~1}
\##########################################################################
DOCSTRING

## <module>#import:..utils {lead~2}
This generates a docstring for this module that describes all of the
standard units defined here.

## enable {doc}

    Enable magnitude zero point units so they appear in results of
    `~astropy.units.UnitBase.find_equivalent_units` and
    `~astropy.units.UnitBase.compose`.

    This may be used with the ``with`` statement to enable these
    units only temporarily.
    

## enable#import:..core {lead}
Local import to avoid cyclical import

## enable#import:inspect {lead}
Local import to avoid polluting namespace
