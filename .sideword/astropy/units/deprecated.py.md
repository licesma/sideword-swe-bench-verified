---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## _initialize_module#import:.~1 {lead}
Local imports to avoid polluting top-level namespace

## _initialize_module#call:_add_prefixes~1 {lead}
Add only some *prefixes* as deprecated units.

## <module>#import:.utils {lead~1}
\##########################################################################
DOCSTRING

## <module>#import:.utils {lead~2}
This generates a docstring for this module that describes all of the
standard units defined here.

## enable {doc}

    Enable deprecated units so they appear in results of
    `~astropy.units.UnitBase.find_equivalent_units` and
    `~astropy.units.UnitBase.compose`.

    This may be used with the ``with`` statement to enable deprecated
    units only temporarily.
    

## enable#import:.core {lead}
Local import to avoid cyclical import

## enable#import:inspect {lead}
Local import to avoid polluting namespace
