---
style: plain
---

## <module> {doc}
Implementation of :class:`ExpressionDomain` class. 

## ExpressionDomain {doc}
A class for arbitrary expressions. 

## ExpressionDomain.Expression {doc}
An arbitrary expression. 

## ExpressionDomain.to_sympy {doc}
Convert ``a`` to a SymPy object. 

## ExpressionDomain.from_sympy {doc}
Convert SymPy's expression to ``dtype``. 

## ExpressionDomain.from_ZZ {doc}
Convert a Python ``int`` object to ``dtype``. 

## ExpressionDomain.from_ZZ_python {doc}
Convert a Python ``int`` object to ``dtype``. 

## ExpressionDomain.from_QQ {doc}
Convert a Python ``Fraction`` object to ``dtype``. 

## ExpressionDomain.from_QQ_python {doc}
Convert a Python ``Fraction`` object to ``dtype``. 

## ExpressionDomain.from_ZZ_gmpy {doc}
Convert a GMPY ``mpz`` object to ``dtype``. 

## ExpressionDomain.from_QQ_gmpy {doc}
Convert a GMPY ``mpq`` object to ``dtype``. 

## ExpressionDomain.from_GaussianIntegerRing {doc}
Convert a ``GaussianRational`` object to ``dtype``. 

## ExpressionDomain.from_GaussianRationalField {doc}
Convert a ``GaussianRational`` object to ``dtype``. 

## ExpressionDomain.from_RealField {doc}
Convert a mpmath ``mpf`` object to ``dtype``. 

## ExpressionDomain.from_PolynomialRing {doc}
Convert a ``DMP`` object to ``dtype``. 

## ExpressionDomain.from_FractionField {doc}
Convert a ``DMF`` object to ``dtype``. 

## ExpressionDomain.from_ExpressionDomain {doc}
Convert a ``EX`` object to ``dtype``. 

## ExpressionDomain.get_ring {doc}
Returns a ring associated with ``self``. 

## ExpressionDomain.get_ring#return {trail}
XXX: EX is not a ring but we don't have much choice here.

## ExpressionDomain.get_field {doc}
Returns a field associated with ``self``. 

## ExpressionDomain.is_positive {doc}
Returns True if ``a`` is positive. 

## ExpressionDomain.is_negative {doc}
Returns True if ``a`` is negative. 

## ExpressionDomain.is_nonpositive {doc}
Returns True if ``a`` is non-positive. 

## ExpressionDomain.is_nonnegative {doc}
Returns True if ``a`` is non-negative. 

## ExpressionDomain.numer {doc}
Returns numerator of ``a``. 

## ExpressionDomain.denom {doc}
Returns denominator of ``a``. 
