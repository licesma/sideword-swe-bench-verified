---
style: plain
---

## <module> {doc}
Finite extensions of ring domains.

## ExtensionElement {doc}

    Element of a finite extension.

    A class of univariate polynomials modulo the ``modulus``
    of the extension ``ext``. It is represented by the
    unique polynomial ``rep`` of lowest degree. Both
    ``rep`` and the representation ``mod`` of ``modulus``
    are of class DMP.

    

## ExtensionElement._divcheck {doc}
Raise if division is not implemented for this divisor

## ExtensionElement._divcheck#if:not f/else/assign:msg {lead}
Some cases like (2*x + 2)/2 over ZZ will fail here. It is
unclear how to implement division in general if the ground
domain is not a field so for now it was decided to restrict the
implementation to division by invertible constants.

## ExtensionElement.inverse {doc}
Multiplicative inverse.

        Raises
        ======

        NotInvertible
            If the element is a zero divisor.

        

## ExtensionElement.__mod__#return {lead}
Division where defined is always exact so there is no remainder

## MonogenicFiniteExtension.__init__#assign:mod {lead}
Using auto=True (default) potentially changes the ground domain to a
field whereas auto=False raises if division is not exact.  We'll let
the caller decide whether or not they want to put the ground domain
over a field. In most uses mod is already monic.

## MonogenicFiniteExtension.mod {trail}
DMP representation

## MonogenicFiniteExtension.is_Field {lead}
XXX: It might be necessary to check mod.is_irreducible here
