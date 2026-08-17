---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This package defines miscellaneous units. They are also
available in the `astropy.units` namespace.


## <module>#call:set_enabled_units {lead}
To ensure si units of the constants can be interpreted.

## <module>#call:def_unit~1 {lead}
\##########################################################################
AREAS

## <module>#call:def_unit~2 {lead}
\##########################################################################
ANGULAR MEASUREMENTS

## <module>#call:def_unit~4 {lead}
\#########################################################################
PRESSURE

## <module>#call:def_unit~5 {lead}
The torr is almost the same as mmHg but not quite.
See https://en.wikipedia.org/wiki/Torr
Define the unit here despite it not being an astrophysical unit.
It may be moved if more similar units are created later.

## <module>#call:def_unit~6 {lead}
\##########################################################################
MASS

## <module>#call:def_unit~8 {lead}
Unified atomic mass unit

## <module>#call:def_unit~9 {lead}
\##########################################################################
COMPUTER

## <module>#del:UnitBase {lead}
\##########################################################################
CLEANUP

## <module>#if:__doc__ is not None {lead}
\##########################################################################
DOCSTRING

## <module>#if:__doc__ is not None/import:.utils {lead}
This generates a docstring for this module that describes all of the
standard units defined here.
