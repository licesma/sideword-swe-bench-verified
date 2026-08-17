---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## ConstantMeta {doc}
Metaclass for `~astropy.constants.Constant`. The primary purpose of this
    is to wrap the double-underscore methods of `~astropy.units.Quantity`
    which is the superclass of `~astropy.constants.Constant`.

    In particular this wraps the operator overloads such as `__add__` to
    prevent their use with constants such as ``e`` from being used in
    expressions without specifying a system.  The wrapper checks to see if the
    constant is listed (by name) in ``Constant._has_incompatible_units``, a set
    of those constants that are defined in different systems of units are
    physically incompatible.  It also performs this check on each `Constant` if
    it hasn't already been performed (the check is deferred until the
    `Constant` is actually used in an expression to speed up import times,
    among other reasons).
    

## ConstantMeta.__new__#assign:exclude {lead}
The wrapper applies to so many of the __ methods that it's easier to
just exclude the ones it doesn't apply to

## Constant {doc}
A physical or astronomical constant.

    These objects are quantities that are meant to represent physical
    constants.

    Parameters
    ----------
    abbrev : str
        A typical ASCII text abbreviation of the constant, generally
        the same as the Python variable used for this constant.
    name : str
        Full constant name.
    value : numbers.Real
        Constant value. Note that this should be a bare number, not a
        |Quantity|.
    unit : str
        String representation of the constant units.
    uncertainty : numbers.Real
        Absolute uncertainty in constant value. Note that this should be
        a bare number, not a |Quantity|.
    reference : str, optional
        Reference where the value is taken from.
    system : str
        System of units in which the constant is defined. This can be
        `None` when the constant's units can be directly converted
        between systems.
    

## Constant.__new__#assign:inst {lead}
By-pass Quantity initialization, since units may not yet be
initialized here, and we store the unit in string form.

## Constant.copy {doc}

        Return a copy of this `Constant` instance.  Since they are by
        definition immutable, this merely returns another reference to
        ``self``.
        

## Constant.abbrev {doc}
A typical ASCII text abbreviation of the constant, also generally
        the same as the Python variable used for this constant.
        

## Constant.name {doc}
The full name of the constant.

## Constant._unit {doc}
The unit(s) in which this constant is defined.

## Constant.uncertainty {doc}
The known absolute uncertainty in this constant's value.

## Constant.reference {doc}
The source used for the value of this constant.

## Constant.system {doc}
The system of units in which this constant is defined (typically
        `None` so long as the constant's units can be directly converted
        between systems).
        

## Constant.si {doc}
If the Constant is defined in the SI system return that instance of
        the constant, else convert to a Quantity in the appropriate SI units.
        

## Constant.cgs {doc}
If the Constant is defined in the CGS system return that instance of
        the constant, else convert to a Quantity in the appropriate CGS units.
        

## EMConstant {doc}
An electromagnetic constant.

## EMConstant.cgs {doc}
Overridden for EMConstant to raise a `TypeError`
        emphasizing that there are multiple EM extensions to CGS.
        
