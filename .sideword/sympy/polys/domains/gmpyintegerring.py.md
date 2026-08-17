---
style: plain
---

## <module> {doc}
Implementation of :class:`GMPYIntegerRing` class. 

## GMPYIntegerRing {doc}
Integer ring based on GMPY's ``mpz`` type.

    This will be the implementation of :ref:`ZZ` if ``gmpy`` or ``gmpy2`` is
    installed. Elements will be of type ``gmpy.mpz``.
    

## GMPYIntegerRing.__init__ {doc}
Allow instantiation of this domain. 

## GMPYIntegerRing.to_sympy {doc}
Convert ``a`` to a SymPy object. 

## GMPYIntegerRing.from_sympy {doc}
Convert SymPy's Integer to ``dtype``. 

## GMPYIntegerRing.from_FF_python {doc}
Convert ``ModularInteger(int)`` to GMPY's ``mpz``. 

## GMPYIntegerRing.from_ZZ_python {doc}
Convert Python's ``int`` to GMPY's ``mpz``. 

## GMPYIntegerRing.from_QQ {doc}
Convert Python's ``Fraction`` to GMPY's ``mpz``. 

## GMPYIntegerRing.from_QQ_python {doc}
Convert Python's ``Fraction`` to GMPY's ``mpz``. 

## GMPYIntegerRing.from_FF_gmpy {doc}
Convert ``ModularInteger(mpz)`` to GMPY's ``mpz``. 

## GMPYIntegerRing.from_ZZ_gmpy {doc}
Convert GMPY's ``mpz`` to GMPY's ``mpz``. 

## GMPYIntegerRing.from_QQ_gmpy {doc}
Convert GMPY ``mpq`` to GMPY's ``mpz``. 

## GMPYIntegerRing.from_RealField {doc}
Convert mpmath's ``mpf`` to GMPY's ``mpz``. 

## GMPYIntegerRing.gcdex {doc}
Compute extended GCD of ``a`` and ``b``. 

## GMPYIntegerRing.gcd {doc}
Compute GCD of ``a`` and ``b``. 

## GMPYIntegerRing.lcm {doc}
Compute LCM of ``a`` and ``b``. 

## GMPYIntegerRing.sqrt {doc}
Compute square root of ``a``. 

## GMPYIntegerRing.factorial {doc}
Compute factorial of ``a``. 
