---
style: plain
---

## <module> {doc}
Implementation of :class:`IntegerRing` class. 

## IntegerRing {doc}
The domain ``ZZ`` representing the integers `\mathbb{Z}`.

    The :py:class:`IntegerRing` class represents the ring of integers as a
    :py:class:`~.Domain` in the domain system. :py:class:`IntegerRing` is a
    super class of :py:class:`PythonIntegerRing` and
    :py:class:`GMPYIntegerRing` one of which will be the implementation for
    :ref:`ZZ` depending on whether or not ``gmpy`` or ``gmpy2`` is installed.

    See also
    ========

    Domain
    

## IntegerRing.__init__ {doc}
Allow instantiation of this domain. 

## IntegerRing.to_sympy {doc}
Convert ``a`` to a SymPy object. 

## IntegerRing.from_sympy {doc}
Convert SymPy's Integer to ``dtype``. 

## IntegerRing.from_AlgebraicField {doc}
Convert a :py:class:`~.ANP` object to :ref:`ZZ`.

        See :py:meth:`~.Domain.convert`.
        

## IntegerRing.from_FF {doc}
Convert ``ModularInteger(int)`` to GMPY's ``mpz``. 

## IntegerRing.from_FF_python {doc}
Convert ``ModularInteger(int)`` to GMPY's ``mpz``. 

## IntegerRing.from_ZZ {doc}
Convert Python's ``int`` to GMPY's ``mpz``. 

## IntegerRing.from_ZZ_python {doc}
Convert Python's ``int`` to GMPY's ``mpz``. 

## IntegerRing.from_QQ {doc}
Convert Python's ``Fraction`` to GMPY's ``mpz``. 

## IntegerRing.from_QQ_python {doc}
Convert Python's ``Fraction`` to GMPY's ``mpz``. 

## IntegerRing.from_FF_gmpy {doc}
Convert ``ModularInteger(mpz)`` to GMPY's ``mpz``. 

## IntegerRing.from_ZZ_gmpy {doc}
Convert GMPY's ``mpz`` to GMPY's ``mpz``. 

## IntegerRing.from_QQ_gmpy {doc}
Convert GMPY ``mpq`` to GMPY's ``mpz``. 

## IntegerRing.from_RealField {doc}
Convert mpmath's ``mpf`` to GMPY's ``mpz``. 

## IntegerRing.gcdex {doc}
Compute extended GCD of ``a`` and ``b``. 

## IntegerRing.gcd {doc}
Compute GCD of ``a`` and ``b``. 

## IntegerRing.lcm {doc}
Compute LCM of ``a`` and ``b``. 

## IntegerRing.sqrt {doc}
Compute square root of ``a``. 

## IntegerRing.factorial {doc}
Compute factorial of ``a``. 
