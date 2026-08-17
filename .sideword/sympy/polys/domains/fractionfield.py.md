---
style: plain
---

## <module> {doc}
Implementation of :class:`FractionField` class. 

## FractionField {doc}
A class for representing multivariate rational function fields. 

## FractionField.dom {lead}
TODO: remove this

## FractionField.__eq__ {doc}
Returns ``True`` if two domains are equivalent. 

## FractionField.to_sympy {doc}
Convert ``a`` to a SymPy object. 

## FractionField.from_sympy {doc}
Convert SymPy's expression to ``dtype``. 

## FractionField.from_ZZ {doc}
Convert a Python ``int`` object to ``dtype``. 

## FractionField.from_ZZ_python {doc}
Convert a Python ``int`` object to ``dtype``. 

## FractionField.from_QQ {doc}
Convert a Python ``Fraction`` object to ``dtype``. 

## FractionField.from_QQ_python {doc}
Convert a Python ``Fraction`` object to ``dtype``. 

## FractionField.from_ZZ_gmpy {doc}
Convert a GMPY ``mpz`` object to ``dtype``. 

## FractionField.from_QQ_gmpy {doc}
Convert a GMPY ``mpq`` object to ``dtype``. 

## FractionField.from_GaussianRationalField {doc}
Convert a ``GaussianRational`` object to ``dtype``. 

## FractionField.from_GaussianIntegerRing {doc}
Convert a ``GaussianInteger`` object to ``dtype``. 

## FractionField.from_RealField {doc}
Convert a mpmath ``mpf`` object to ``dtype``. 

## FractionField.from_ComplexField {doc}
Convert a mpmath ``mpf`` object to ``dtype``. 

## FractionField.from_AlgebraicField {doc}
Convert an algebraic number to ``dtype``. 

## FractionField.from_PolynomialRing {doc}
Convert a polynomial to ``dtype``. 

## FractionField.from_PolynomialRing#try/except:(CoercionFailed, GeneratorsError)/try {lead}
XXX: We get here if K1=ZZ(x,y) and K0=QQ[x,y]
and the poly a in K0 has non-integer coefficients.
It seems that K1.new can handle this but K1.new doesn't work
when K0.domain is an algebraic field...

## FractionField.from_FractionField {doc}
Convert a rational function to ``dtype``. 

## FractionField.get_ring {doc}
Returns a field associated with ``self``. 

## FractionField.is_positive {doc}
Returns True if ``LC(a)`` is positive. 

## FractionField.is_negative {doc}
Returns True if ``LC(a)`` is negative. 

## FractionField.is_nonpositive {doc}
Returns True if ``LC(a)`` is non-positive. 

## FractionField.is_nonnegative {doc}
Returns True if ``LC(a)`` is non-negative. 

## FractionField.numer {doc}
Returns numerator of ``a``. 

## FractionField.denom {doc}
Returns denominator of ``a``. 

## FractionField.factorial {doc}
Returns factorial of ``a``. 
