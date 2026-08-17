---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This package defines SI prefixed units that are required by the VOUnit standard
but that are rarely used in practice and liable to lead to confusion (such as
``msolMass`` for milli-solar mass). They are in a separate module from
`astropy.units.deprecated` because they need to be enabled by default for
`astropy.units` to parse compliant VOUnit strings. As a result, e.g.,
``Unit('msolMass')`` will just work, but to access the unit directly, use
``astropy.units.required_by_vounit.msolMass`` instead of the more typical idiom
possible for the non-prefixed unit, ``astropy.units.solMass``.


## _initialize_module#import:.~1 {lead}
Local imports to avoid polluting top-level namespace

## <module>#import:.utils {lead~1}
\##########################################################################
DOCSTRING

## <module>#import:.utils {lead~2}
This generates a docstring for this module that describes all of the
standard units defined here.

## _enable {doc}

    Enable the VOUnit-required extra units so they appear in results of
    `~astropy.units.UnitBase.find_equivalent_units` and
    `~astropy.units.UnitBase.compose`, and are recognized in the ``Unit('...')``
    idiom.
    

## _enable#import:.core {lead}
Local import to avoid cyclical import

## _enable#import:inspect {lead}
Local import to avoid polluting namespace

## <module>#call:_enable {lead}
Because these are VOUnit mandated units, they start enabled (which is why the
function is hidden).
