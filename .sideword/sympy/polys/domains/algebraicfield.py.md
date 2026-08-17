---
style: plain
---

## <module> {doc}
Implementation of :class:`AlgebraicField` class. 

## AlgebraicField.__init__ {doc}

        Parameters
        ==========

        dom : :py:class:`~.Domain`
            The base field over which this is an extension field.
            Currently only :ref:`QQ` is accepted.

        *ext : One or more :py:class:`~.Expr`
            Generators of the extension. These should be expressions that are
            algebraic over `\mathbb{Q}`.

        alias : str, :py:class:`~.Symbol`, None, optional (default=None)
            If provided, this will be used as the alias symbol for the
            primitive element of the :py:class:`~.AlgebraicField`.
            If ``None``, while ``ext`` consists of exactly one
            :py:class:`~.AlgebraicNumber`, its alias (if any) will be used.
        

## AlgebraicField.__eq__ {doc}
Returns ``True`` if two domains are equivalent. 

## AlgebraicField.algebraic_field {doc}
Returns an algebraic field, i.e. `\mathbb{Q}(\alpha, \ldots)`. 

## AlgebraicField.to_alg_num {doc}
Convert ``a`` of ``dtype`` to an :py:class:`~.AlgebraicNumber`. 

## AlgebraicField.to_sympy {doc}
Convert ``a`` of ``dtype`` to a SymPy object. 

## AlgebraicField.to_sympy#if:not hasattr(self, '_converter') {lead}
Precompute a converter to be reused:

## AlgebraicField.from_sympy {doc}
Convert SymPy's expression to ``dtype``. 

## AlgebraicField.from_ZZ {doc}
Convert a Python ``int`` object to ``dtype``. 

## AlgebraicField.from_ZZ_python {doc}
Convert a Python ``int`` object to ``dtype``. 

## AlgebraicField.from_QQ {doc}
Convert a Python ``Fraction`` object to ``dtype``. 

## AlgebraicField.from_QQ_python {doc}
Convert a Python ``Fraction`` object to ``dtype``. 

## AlgebraicField.from_ZZ_gmpy {doc}
Convert a GMPY ``mpz`` object to ``dtype``. 

## AlgebraicField.from_QQ_gmpy {doc}
Convert a GMPY ``mpq`` object to ``dtype``. 

## AlgebraicField.from_RealField {doc}
Convert a mpmath ``mpf`` object to ``dtype``. 

## AlgebraicField.get_ring {doc}
Returns a ring associated with ``self``. 

## AlgebraicField.is_positive {doc}
Returns True if ``a`` is positive. 

## AlgebraicField.is_negative {doc}
Returns True if ``a`` is negative. 

## AlgebraicField.is_nonpositive {doc}
Returns True if ``a`` is non-positive. 

## AlgebraicField.is_nonnegative {doc}
Returns True if ``a`` is non-negative. 

## AlgebraicField.numer {doc}
Returns numerator of ``a``. 

## AlgebraicField.denom {doc}
Returns denominator of ``a``. 

## AlgebraicField.from_AlgebraicField {doc}
Convert AlgebraicField element 'a' to another AlgebraicField 

## AlgebraicField.from_GaussianIntegerRing {doc}
Convert a GaussianInteger element 'a' to ``dtype``. 

## AlgebraicField.from_GaussianRationalField {doc}
Convert a GaussianRational element 'a' to ``dtype``. 

## AlgebraicField.maximal_order {doc}

        Compute the maximal order, or ring of integers, of the field.

        Returns
        =======

        :py:class:`~sympy.polys.numberfields.modules.Submodule`.

        See Also
        ========

        integral_basis()

        

## AlgebraicField.discriminant {doc}
Get the discriminant of the field.

## AlgebraicField.primes_above {doc}
Compute the prime ideals lying above a given rational prime *p*.

## _make_converter {doc}
Construct the converter to convert back to Expr

## _make_converter#param:K {post}
Precompute the effect of converting to SymPy and expanding expressions
like (sqrt(2) + sqrt(3))**2. Asking Expr to do the expansion on every
conversion from K to Expr is slow. Here we compute the expansions for
each power of the generator and collect together the resulting algebraic
terms and the rational coefficients into a matrix.

## _make_converter#assign:powers {lead}
We'll let Expr compute the expansions. We won't make any presumptions
about what this results in except that it is QQ-linear in some terms
that we will call algebraics. The final result will be expressed in
terms of those.

## _make_converter#assign:terms {lead}
Collect the rational coefficients and algebraic Expr that can
map the ANP coefficients into an expanded SymPy expression

## _make_converter.converter {lead}
Create a function to do the conversion efficiently:

## _make_converter.converter {doc}
Convert a to Expr using converter
