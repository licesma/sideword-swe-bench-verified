---
style: plain
---

## <module> {doc}
Implementation of :class:`PythonIntegerRing` class. 

## PythonIntegerRing {doc}
Integer ring based on Python's ``int`` type.

    This will be used as :ref:`ZZ` if ``gmpy`` and ``gmpy2`` are not
    installed. Elements are instances of the standard Python ``int`` type.
    

## PythonIntegerRing.__init__ {doc}
Allow instantiation of this domain. 

## PythonIntegerRing.to_sympy {doc}
Convert ``a`` to a SymPy object. 

## PythonIntegerRing.from_sympy {doc}
Convert SymPy's Integer to ``dtype``. 

## PythonIntegerRing.from_FF_python {doc}
Convert ``ModularInteger(int)`` to Python's ``int``. 

## PythonIntegerRing.from_ZZ_python {doc}
Convert Python's ``int`` to Python's ``int``. 

## PythonIntegerRing.from_QQ {doc}
Convert Python's ``Fraction`` to Python's ``int``. 

## PythonIntegerRing.from_QQ_python {doc}
Convert Python's ``Fraction`` to Python's ``int``. 

## PythonIntegerRing.from_FF_gmpy {doc}
Convert ``ModularInteger(mpz)`` to Python's ``int``. 

## PythonIntegerRing.from_ZZ_gmpy {doc}
Convert GMPY's ``mpz`` to Python's ``int``. 

## PythonIntegerRing.from_QQ_gmpy {doc}
Convert GMPY's ``mpq`` to Python's ``int``. 

## PythonIntegerRing.from_RealField {doc}
Convert mpmath's ``mpf`` to Python's ``int``. 

## PythonIntegerRing.gcdex {doc}
Compute extended GCD of ``a`` and ``b``. 

## PythonIntegerRing.gcd {doc}
Compute GCD of ``a`` and ``b``. 

## PythonIntegerRing.lcm {doc}
Compute LCM of ``a`` and ``b``. 

## PythonIntegerRing.sqrt {doc}
Compute square root of ``a``. 

## PythonIntegerRing.factorial {doc}
Compute factorial of ``a``. 
