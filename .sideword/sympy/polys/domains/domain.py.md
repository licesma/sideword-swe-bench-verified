---
style: plain
---

## <module> {doc}
Implementation of :class:`Domain` class. 

## Domain.tp {doc}
Alias for :py:attr:`~.Domain.dtype`

## Domain.__call__ {doc}
Construct an element of ``self`` domain from ``args``. 

## Domain.convert_from {doc}
Convert ``element`` to ``self.dtype`` given the base domain. 

## Domain.convert {doc}
Convert ``element`` to ``self.dtype``. 

## Domain.convert#if:self.is_Numerical and getattr(element, 'is_ground', False) {lead}
TODO: implement this in from_ methods

## Domain.convert#if:isinstance(element, Basic)/else {trail}
TODO: remove this branch

## Domain.of_type {doc}
Check if ``a`` is of type ``dtype``. 

## Domain.of_type#return/arg:element {trail}
XXX: this isn't correct, e.g. PolyElement

## Domain.__contains__ {doc}
Check if ``a`` belongs to this domain. 

## Domain.__contains__#try/call:self.convert/arg:a {trail}
this might raise, too

## Domain.from_sympy {doc}
Convert a SymPy expression to an element of this domain.

        Explanation
        ===========

        See :py:meth:`~.Domain.to_sympy` for explanation and examples.

        Parameters
        ==========

        expr: Expr
            A normal SymPy expression of type :py:class:`~.Expr`.

        Returns
        =======

        a: domain element
            An element of this :py:class:`~.Domain`.

        See also
        ========

        to_sympy
        convert_from
        

## Domain.from_FF {doc}
Convert ``ModularInteger(int)`` to ``dtype``. 

## Domain.from_FF_python {doc}
Convert ``ModularInteger(int)`` to ``dtype``. 

## Domain.from_ZZ_python {doc}
Convert a Python ``int`` object to ``dtype``. 

## Domain.from_QQ_python {doc}
Convert a Python ``Fraction`` object to ``dtype``. 

## Domain.from_FF_gmpy {doc}
Convert ``ModularInteger(mpz)`` to ``dtype``. 

## Domain.from_ZZ_gmpy {doc}
Convert a GMPY ``mpz`` object to ``dtype``. 

## Domain.from_QQ_gmpy {doc}
Convert a GMPY ``mpq`` object to ``dtype``. 

## Domain.from_RealField {doc}
Convert a real element object to ``dtype``. 

## Domain.from_ComplexField {doc}
Convert a complex element to ``dtype``. 

## Domain.from_AlgebraicField {doc}
Convert an algebraic number to ``dtype``. 

## Domain.from_PolynomialRing {doc}
Convert a polynomial to ``dtype``. 

## Domain.from_FractionField {doc}
Convert a rational function to ``dtype``. 

## Domain.from_MonogenicFiniteExtension {doc}
Convert an ``ExtensionElement`` to ``dtype``. 

## Domain.from_ExpressionDomain {doc}
Convert a ``EX`` object to ``dtype``. 

## Domain.from_ExpressionRawDomain {doc}
Convert a ``EX`` object to ``dtype``. 

## Domain.from_GlobalPolynomialRing {doc}
Convert a polynomial to ``dtype``. 

## Domain.unify {doc}

        Construct a minimal domain that contains elements of ``K0`` and ``K1``.

        Known domains (from smallest to largest):

        - ``GF(p)``
        - ``ZZ``
        - ``QQ``
        - ``RR(prec, tol)``
        - ``CC(prec, tol)``
        - ``ALG(a, b, c)``
        - ``K[x, y, z]``
        - ``K(x, y, z)``
        - ``EX``

        

## Domain.unify#if:K0.is_FiniteExtension or K1.is_FiniteExtension/if:K1.is_FiniteExtension~2/if:list(ordered([K0.modulus, K1.modulus]))[1] == K0.modulus {lead}
Unifying two extensions.
Try to ensure that K0.unify(K1) == K1.unify(K0)

## Domain.unify#if:K0.is_FiniteExtension or K1.is_FiniteExtension/if:K1.is_FiniteExtension~2/else/assign:K1~1 {lead}
Drop the generator from other and unify with the base domain

## Domain.__eq__ {doc}
Returns ``True`` if two domains are equivalent. 

## Domain.__ne__ {doc}
Returns ``False`` if two domains are equivalent. 

## Domain.map {doc}
Rersively apply ``self`` to all elements of ``seq``. 

## Domain.get_ring {doc}
Returns a ring associated with ``self``. 

## Domain.get_field {doc}
Returns a field associated with ``self``. 

## Domain.get_exact {doc}
Returns an exact domain associated with ``self``. 

## Domain.__getitem__ {doc}
The mathematical way to make a polynomial ring. 

## Domain.poly_ring {doc}
Returns a polynomial ring, i.e. `K[X]`. 

## Domain.frac_field {doc}
Returns a fraction field, i.e. `K(X)`. 

## Domain.old_poly_ring {doc}
Returns a polynomial ring, i.e. `K[X]`. 

## Domain.old_frac_field {doc}
Returns a fraction field, i.e. `K(X)`. 

## Domain.algebraic_field {doc}
Returns an algebraic field, i.e. `K(\alpha, \ldots)`. 

## Domain.inject {doc}
Inject generators into this domain. 

## Domain.drop {doc}
Drop generators from this domain. 

## Domain.is_zero {doc}
Returns True if ``a`` is zero. 

## Domain.is_one {doc}
Returns True if ``a`` is one. 

## Domain.is_positive {doc}
Returns True if ``a`` is positive. 

## Domain.is_negative {doc}
Returns True if ``a`` is negative. 

## Domain.is_nonpositive {doc}
Returns True if ``a`` is non-positive. 

## Domain.is_nonnegative {doc}
Returns True if ``a`` is non-negative. 

## Domain.abs {doc}
Absolute value of ``a``, implies ``__abs__``. 

## Domain.neg {doc}
Returns ``a`` negated, implies ``__neg__``. 

## Domain.pos {doc}
Returns ``a`` positive, implies ``__pos__``. 

## Domain.add {doc}
Sum of ``a`` and ``b``, implies ``__add__``.  

## Domain.sub {doc}
Difference of ``a`` and ``b``, implies ``__sub__``.  

## Domain.mul {doc}
Product of ``a`` and ``b``, implies ``__mul__``.  

## Domain.pow {doc}
Raise ``a`` to power ``b``, implies ``__pow__``.  

## Domain.quo {doc}
Quotient of *a* and *b*. Analogue of ``a // b``.

        ``K.quo(a, b)`` is equivalent to ``K.div(a, b)[0]``. See
        :py:meth:`~.Domain.div` for more explanation.

        See also
        ========

        rem: Analogue of ``a % b``
        div: Analogue of ``divmod(a, b)``
        exquo: Analogue of ``a / b``
        

## Domain.rem {doc}
Modulo division of *a* and *b*. Analogue of ``a % b``.

        ``K.rem(a, b)`` is equivalent to ``K.div(a, b)[1]``. See
        :py:meth:`~.Domain.div` for more explanation.

        See also
        ========

        quo: Analogue of ``a // b``
        div: Analogue of ``divmod(a, b)``
        exquo: Analogue of ``a / b``
        

## Domain.invert {doc}
Returns inversion of ``a mod b``, implies something. 

## Domain.revert {doc}
Returns ``a**(-1)`` if possible. 

## Domain.numer {doc}
Returns numerator of ``a``. 

## Domain.denom {doc}
Returns denominator of ``a``. 

## Domain.half_gcdex {doc}
Half extended GCD of ``a`` and ``b``. 

## Domain.gcdex {doc}
Extended GCD of ``a`` and ``b``. 

## Domain.cofactors {doc}
Returns GCD and cofactors of ``a`` and ``b``. 

## Domain.gcd {doc}
Returns GCD of ``a`` and ``b``. 

## Domain.lcm {doc}
Returns LCM of ``a`` and ``b``. 

## Domain.log {doc}
Returns b-base logarithm of ``a``. 

## Domain.sqrt {doc}
Returns square root of ``a``. 

## Domain.evalf {doc}
Returns numerical approximation of ``a``. 

## Domain.almosteq {doc}
Check if ``a`` and ``b`` are almost equal. 

## Domain.characteristic {doc}
Return the characteristic of this domain. 
