---
style: plain
---

## <module> {doc}
Implementation of :class:`RationalField` class. 

## RationalField {doc}
Abstract base class for the domain :ref:`QQ`.

    The :py:class:`RationalField` class represents the field of rational
    numbers $\mathbb{Q}$ as a :py:class:`~.Domain` in the domain system.
    :py:class:`RationalField` is a superclass of
    :py:class:`PythonRationalField` and :py:class:`GMPYRationalField` one of
    which will be the implementation for :ref:`QQ` depending on whether either
    of ``gmpy`` or ``gmpy2`` is installed or not.

    See also
    ========

    Domain
    

## RationalField.get_ring {doc}
Returns ring associated with ``self``. 

## RationalField.to_sympy {doc}
Convert ``a`` to a SymPy object. 

## RationalField.from_sympy {doc}
Convert SymPy's Integer to ``dtype``. 

## RationalField.from_AlgebraicField {doc}
Convert a :py:class:`~.ANP` object to :ref:`QQ`.

        See :py:meth:`~.Domain.convert`
        

## RationalField.from_ZZ {doc}
Convert a Python ``int`` object to ``dtype``. 

## RationalField.from_ZZ_python {doc}
Convert a Python ``int`` object to ``dtype``. 

## RationalField.from_QQ {doc}
Convert a Python ``Fraction`` object to ``dtype``. 

## RationalField.from_QQ_python {doc}
Convert a Python ``Fraction`` object to ``dtype``. 

## RationalField.from_ZZ_gmpy {doc}
Convert a GMPY ``mpz`` object to ``dtype``. 

## RationalField.from_QQ_gmpy {doc}
Convert a GMPY ``mpq`` object to ``dtype``. 

## RationalField.from_GaussianRationalField {doc}
Convert a ``GaussianElement`` object to ``dtype``. 

## RationalField.from_RealField {doc}
Convert a mpmath ``mpf`` object to ``dtype``. 

## RationalField.exquo {doc}
Exact quotient of ``a`` and ``b``, implies ``__truediv__``.  

## RationalField.quo {doc}
Quotient of ``a`` and ``b``, implies ``__truediv__``. 

## RationalField.rem {doc}
Remainder of ``a`` and ``b``, implies nothing.  

## RationalField.div {doc}
Division of ``a`` and ``b``, implies ``__truediv__``. 

## RationalField.numer {doc}
Returns numerator of ``a``. 

## RationalField.denom {doc}
Returns denominator of ``a``. 
