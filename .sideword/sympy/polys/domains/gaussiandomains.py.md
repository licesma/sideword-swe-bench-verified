---
style: plain
---

## <module> {doc}
Domains of Gaussian type.

## GaussianElement {doc}
Base class for elements of Gaussian type domains.

## GaussianElement.new {doc}
Create a new GaussianElement of the same domain.

## GaussianElement.parent {doc}
The domain that this is an element of (ZZ_I or QQ_I)

## GaussianElement.quadrant {doc}
Return quadrant index 0-3.

        0 is included in quadrant 0.
        

## GaussianInteger.__truediv__ {doc}
Return a Gaussian rational.

## GaussianInteger.__divmod__#assign:a, b {lead}
multiply self and other by x - I*y
self/other == (a + I*b)/c

## GaussianInteger.__divmod__#assign:qx {lead}
find integers qx and qy such that
|a - qx*c| <= c/2 and |b - qy*c| <= c/2

## GaussianInteger.__divmod__#assign:qx {trail}
-c <= 2*a - qx*2*c < c

## GaussianInteger.__divmod__#assign:q/arg:qx {post}
|self/other - q| < 1 since
|a/c - qx|**2 + |b/c - qy|**2 <= 1/4 + 1/4 < 1

## GaussianInteger.__divmod__#return/item:q {trail}
|r| < |other|

## GaussianRational.__truediv__ {doc}
Return a Gaussian rational.

## GaussianDomain {doc}
Base class for Gaussian domains.

## GaussianDomain.to_sympy {doc}
Convert ``a`` to a SymPy object. 

## GaussianDomain.from_sympy {doc}
Convert a SymPy object to ``self.dtype``.

## GaussianDomain.from_sympy#assign:x/arg:r {trail}
may raise CoercionFailed

## GaussianDomain.inject {doc}
Inject generators into this domain. 

## GaussianDomain.is_negative {lead}
Override the negative etc handlers because this isn't an ordered domain.

## GaussianDomain.is_negative {doc}
Returns ``False`` for any ``GaussianElement``. 

## GaussianDomain.is_positive {doc}
Returns ``False`` for any ``GaussianElement``. 

## GaussianDomain.is_nonnegative {doc}
Returns ``False`` for any ``GaussianElement``. 

## GaussianDomain.is_nonpositive {doc}
Returns ``False`` for any ``GaussianElement``. 

## GaussianDomain.from_ZZ_gmpy {doc}
Convert a GMPY mpz to ``self.dtype``.

## GaussianDomain.from_ZZ_python {doc}
Convert a ZZ_python element to ``self.dtype``.

## GaussianDomain.from_QQ_gmpy {doc}
Convert a GMPY mpq to ``self.dtype``.

## GaussianDomain.from_QQ_python {doc}
Convert a QQ_python element to ``self.dtype``.

## GaussianDomain.from_AlgebraicField {doc}
Convert an element from ZZ<I> or QQ<I> to ``self.dtype``.

## GaussianIntegerRing {doc}
Ring of Gaussian integers.

## GaussianIntegerRing.units#item:one {trail}
powers of i

## GaussianIntegerRing.__init__ {trail}
override Domain.__init__

## GaussianIntegerRing.__init__ {doc}
For constructing ZZ_I.

## GaussianIntegerRing.get_ring {doc}
Returns a ring associated with ``self``. 

## GaussianIntegerRing.get_field {doc}
Returns a field associated with ``self``. 

## GaussianIntegerRing.normalize {doc}
Return first quadrant element associated with ``d``.

        Also multiply the other arguments by the same power of i.
        

## GaussianIntegerRing.normalize#assign:unit {trail}
- for inverse power

## GaussianIntegerRing.gcd {doc}
Greatest common divisor of a and b over ZZ_I.

## GaussianIntegerRing.lcm {doc}
Least common multiple of a and b over ZZ_I.

## GaussianIntegerRing.from_GaussianIntegerRing {doc}
Convert a ZZ_I element to ZZ_I.

## GaussianIntegerRing.from_GaussianRationalField {doc}
Convert a QQ_I element to ZZ_I.

## GaussianRationalField {doc}
Field of Gaussian rational numbers.

## GaussianRationalField.__init__ {trail}
override Domain.__init__

## GaussianRationalField.__init__ {doc}
For constructing QQ_I.

## GaussianRationalField.get_ring {doc}
Returns a ring associated with ``self``. 

## GaussianRationalField.get_field {doc}
Returns a field associated with ``self``. 

## GaussianRationalField.as_AlgebraicField {doc}
Get equivalent domain as an ``AlgebraicField``. 

## GaussianRationalField.numer {doc}
Get the numerator of ``a``.

## GaussianRationalField.denom {doc}
Get the denominator of ``a``.

## GaussianRationalField.from_GaussianIntegerRing {doc}
Convert a ZZ_I element to QQ_I.

## GaussianRationalField.from_GaussianRationalField {doc}
Convert a QQ_I element to QQ_I.
