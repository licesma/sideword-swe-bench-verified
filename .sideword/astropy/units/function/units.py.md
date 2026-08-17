---
style: plain
---

## <module>#import:astropy.units.core {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This package defines units that can also be used as functions of other units.
If called, their arguments are used to initialize the corresponding function
unit (e.g., ``u.mag(u.ct/u.s)``).  Note that the prefixed versions cannot be
called, as it would be unclear what, e.g., ``u.mmag(u.ct/u.s)`` would mean.


## dex {lead~1}
\##########################################################################
Logarithmic units

## dex {lead~2}
These calls are what core.def_unit would do, but we need to use the callable
unit versions.  The actual function unit classes get added in logarithmic.

## <module>#del:RegularFunctionUnit {lead}
\##########################################################################
CLEANUP

## <module>#if:__doc__ is not None {lead}
\##########################################################################
DOCSTRING

## <module>#if:__doc__ is not None/import:astropy.units.utils {lead}
This generates a docstring for this module that describes all of the
standard units defined here.
