---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## _initialize_module#import:numpy {lead}
Local imports to avoid polluting top-level namespace

## _initialize_module#assign:prefixes~1 {lead}
The CDS format also supports power-of-2 prefixes as defined here:
http://physics.nist.gov/cuu/Units/binary.html

## _initialize_module#assign:prefixes~2 {lead}
CDS only uses the short prefixes

## _initialize_module#assign:mapping {lead}
The following units are defined in alphabetical order, directly from
here: http://vizier.u-strasbg.fr/cgi-bin/Unit

## _initialize_module#call:core.def_unit~5 {lead}
The Vizier "standard" defines this in units of "kg s-3", but
that may not make a whole lot of sense, so here we just define
it as its own new disconnected unit.

## <module>#import:.utils {lead~1}
\##########################################################################
DOCSTRING

## <module>#import:.utils {lead~2}
This generates a docstring for this module that describes all of the
standard units defined here.

## enable {doc}

    Enable CDS units so they appear in results of
    `~astropy.units.UnitBase.find_equivalent_units` and
    `~astropy.units.UnitBase.compose`.  This will disable
    all of the "default" `astropy.units` units, since there
    are some namespace clashes between the two.

    This may be used with the ``with`` statement to enable CDS
    units only temporarily.
    

## enable#import:.core {lead}
Local import to avoid cyclical import

## enable#import:inspect {lead}
Local import to avoid polluting namespace
