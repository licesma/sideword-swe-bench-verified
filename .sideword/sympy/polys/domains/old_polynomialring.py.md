---
style: plain
---

## <module> {doc}
Implementation of :class:`PolynomialRing` class. 

## PolynomialRingBase#decorator:public {lead}
XXX why does this derive from CharacteristicZero???

## PolynomialRingBase {doc}

    Base class for generalized polynomial rings.

    This base class should be used for uniform access to generalized polynomial
    rings. Subclasses only supply information about the element storage etc.

    Do not instantiate.
    

## PolynomialRingBase.order {lead}
NOTE 'order' may not be set if inject was called through CompositeDomain

## PolynomialRingBase.__eq__ {doc}
Returns ``True`` if two domains are equivalent. 

## PolynomialRingBase.from_ZZ {doc}
Convert a Python ``int`` object to ``dtype``. 

## PolynomialRingBase.from_ZZ_python {doc}
Convert a Python ``int`` object to ``dtype``. 

## PolynomialRingBase.from_QQ {doc}
Convert a Python ``Fraction`` object to ``dtype``. 

## PolynomialRingBase.from_QQ_python {doc}
Convert a Python ``Fraction`` object to ``dtype``. 

## PolynomialRingBase.from_ZZ_gmpy {doc}
Convert a GMPY ``mpz`` object to ``dtype``. 

## PolynomialRingBase.from_QQ_gmpy {doc}
Convert a GMPY ``mpq`` object to ``dtype``. 

## PolynomialRingBase.from_RealField {doc}
Convert a mpmath ``mpf`` object to ``dtype``. 

## PolynomialRingBase.from_AlgebraicField {doc}
Convert a ``ANP`` object to ``dtype``. 

## PolynomialRingBase.from_PolynomialRing {doc}
Convert a ``PolyElement`` object to ``dtype``. 

## PolynomialRingBase.from_PolynomialRing#if:K1.gens == K0.symbols/if:K1.dom == K0.dom/return/arg:dict(a)/arg:a {trail}
set the correct ring

## PolynomialRingBase.from_GlobalPolynomialRing {doc}
Convert a ``DMP`` object to ``dtype``. 

## PolynomialRingBase.from_GlobalPolynomialRing#if:K1.gens == K0.gens/if:K1.dom == K0.dom/return/arg:a.rep {trail}
set the correct ring

## PolynomialRingBase.get_field {doc}
Returns a field associated with ``self``. 

## PolynomialRingBase.poly_ring {doc}
Returns a polynomial ring, i.e. ``K[X]``. 

## PolynomialRingBase.frac_field {doc}
Returns a fraction field, i.e. ``K(X)``. 

## PolynomialRingBase.gcdex {doc}
Extended GCD of ``a`` and ``b``. 

## PolynomialRingBase.gcd {doc}
Returns GCD of ``a`` and ``b``. 

## PolynomialRingBase.lcm {doc}
Returns LCM of ``a`` and ``b``. 

## PolynomialRingBase.factorial {doc}
Returns factorial of ``a``. 

## PolynomialRingBase._vector_to_sdm {doc}

        For internal use by the modules class.

        Convert an iterable of elements of this ring into a sparse distributed
        module element.
        

## PolynomialRingBase._sdm_to_dics {doc}
Helper for _sdm_to_vector.

## PolynomialRingBase._sdm_to_vector#return {lead}
NOTE this works for global and local rings!

## _vector_to_sdm_helper {doc}
Helper method for common code in Global and Local poly rings.

## GlobalPolynomialRing {doc}
A true polynomial ring, with objects DMP. 

## GlobalPolynomialRing.to_sympy {doc}
Convert ``a`` to a SymPy object. 

## GlobalPolynomialRing.from_sympy {doc}
Convert SymPy's expression to ``dtype``. 

## GlobalPolynomialRing.is_positive {doc}
Returns True if ``LC(a)`` is positive. 

## GlobalPolynomialRing.is_negative {doc}
Returns True if ``LC(a)`` is negative. 

## GlobalPolynomialRing.is_nonpositive {doc}
Returns True if ``LC(a)`` is non-positive. 

## GlobalPolynomialRing.is_nonnegative {doc}
Returns True if ``LC(a)`` is non-negative. 

## GeneralizedPolynomialRing {doc}
A generalized polynomial ring, with objects DMF. 

## GeneralizedPolynomialRing.new {doc}
Construct an element of ``self`` domain from ``a``. 

## GeneralizedPolynomialRing.new#if:res.denom().terms(order=self.order)[0][0] != (0,)*len(self.gens) {lead}
make sure res is actually in our ring

## GeneralizedPolynomialRing.to_sympy {doc}
Convert ``a`` to a SymPy object. 

## GeneralizedPolynomialRing.from_sympy {doc}
Convert SymPy's expression to ``dtype``. 

## GeneralizedPolynomialRing._vector_to_sdm#assign:u {lead}
NOTE this is quite inefficient...
