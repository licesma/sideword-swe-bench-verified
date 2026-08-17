---
style: plain
---

## <module> {doc}
Implementation of :class:`PythonRationalField` class. 

## PythonRationalField {doc}
Rational field based on :ref:`MPQ`.

    This will be used as :ref:`QQ` if ``gmpy`` and ``gmpy2`` are not
    installed. Elements are instances of :ref:`MPQ`.
    

## PythonRationalField.get_ring {doc}
Returns ring associated with ``self``. 

## PythonRationalField.to_sympy {doc}
Convert `a` to a SymPy object. 

## PythonRationalField.from_sympy {doc}
Convert SymPy's Rational to `dtype`. 

## PythonRationalField.from_ZZ_python {doc}
Convert a Python `int` object to `dtype`. 

## PythonRationalField.from_QQ_python {doc}
Convert a Python `Fraction` object to `dtype`. 

## PythonRationalField.from_ZZ_gmpy {doc}
Convert a GMPY `mpz` object to `dtype`. 

## PythonRationalField.from_QQ_gmpy {doc}
Convert a GMPY `mpq` object to `dtype`. 

## PythonRationalField.from_RealField {doc}
Convert a mpmath `mpf` object to `dtype`. 

## PythonRationalField.numer {doc}
Returns numerator of `a`. 

## PythonRationalField.denom {doc}
Returns denominator of `a`. 
