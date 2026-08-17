---
style: plain
---

## <module> {doc}
Implementation of :class:`GMPYRationalField` class. 

## GMPYRationalField {doc}
Rational field based on GMPY's ``mpq`` type.

    This will be the implementation of :ref:`QQ` if ``gmpy`` or ``gmpy2`` is
    installed. Elements will be of type ``gmpy.mpq``.
    

## GMPYRationalField.get_ring {doc}
Returns ring associated with ``self``. 

## GMPYRationalField.to_sympy {doc}
Convert ``a`` to a SymPy object. 

## GMPYRationalField.from_sympy {doc}
Convert SymPy's Integer to ``dtype``. 

## GMPYRationalField.from_ZZ_python {doc}
Convert a Python ``int`` object to ``dtype``. 

## GMPYRationalField.from_QQ_python {doc}
Convert a Python ``Fraction`` object to ``dtype``. 

## GMPYRationalField.from_ZZ_gmpy {doc}
Convert a GMPY ``mpz`` object to ``dtype``. 

## GMPYRationalField.from_QQ_gmpy {doc}
Convert a GMPY ``mpq`` object to ``dtype``. 

## GMPYRationalField.from_GaussianRationalField {doc}
Convert a ``GaussianElement`` object to ``dtype``. 

## GMPYRationalField.from_RealField {doc}
Convert a mpmath ``mpf`` object to ``dtype``. 

## GMPYRationalField.exquo {doc}
Exact quotient of ``a`` and ``b``, implies ``__truediv__``.  

## GMPYRationalField.quo {doc}
Quotient of ``a`` and ``b``, implies ``__truediv__``. 

## GMPYRationalField.rem {doc}
Remainder of ``a`` and ``b``, implies nothing.  

## GMPYRationalField.div {doc}
Division of ``a`` and ``b``, implies ``__truediv__``. 

## GMPYRationalField.numer {doc}
Returns numerator of ``a``. 

## GMPYRationalField.denom {doc}
Returns denominator of ``a``. 

## GMPYRationalField.factorial {doc}
Returns factorial of ``a``. 
