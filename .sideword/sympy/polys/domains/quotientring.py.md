---
style: plain
---

## <module> {doc}
Implementation of :class:`QuotientRing` class.

## QuotientRingElement#decorator:public {lead}
TODO
- successive quotients (when quotient ideals are implemented)
- poly rings over quotients?
- division by non-units in integral domains?

## QuotientRingElement {doc}

    Class representing elements of (commutative) quotient rings.

    Attributes:

    - ring - containing ring
    - data - element of ring.ring (i.e. base ring) representing self
    

## QuotientRing.new {doc}
Construct an element of ``self`` domain from ``a``. 

## QuotientRing.new#return {lead}
TODO optionally disable reduction?

## QuotientRing.__eq__ {doc}
Returns ``True`` if two domains are equivalent. 

## QuotientRing.from_ZZ {doc}
Convert a Python ``int`` object to ``dtype``. 

## QuotientRing.poly_ring {doc}
Returns a polynomial ring, i.e. ``K[X]``. 

## QuotientRing.frac_field {doc}
Returns a fraction field, i.e. ``K(X)``. 

## QuotientRing.revert {doc}

        Compute a**(-1), if possible.
        

## QuotientRing.revert#try/except:ValueError {trail}
1 not in I
