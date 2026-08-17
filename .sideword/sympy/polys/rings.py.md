---
style: plain
---

## <module> {doc}
Sparse polynomial rings. 

## sring#assign:reps, opt {lead}
TODO: rewrite this so that it doesn't use expand() (see poly()).

## PolyRing {doc}
Multivariate distributed polynomial ring. 

## PolyRing.__new__#if:obj is None/if:ngens/assign:codegen {lead}
These expect monomials in at least one variable

## PolyRing._gens {doc}
Return a list of polynomial generators. 

## PolyRing.monomial_basis {doc}
Return the ith-basis element. 

## PolyRing._rebuild_expr._rebuild#if:generator is not None/else/assign:base, exp {lead}
XXX: Use as_base_exp() to handle Pow(x, n) and also exp(n)
XXX: E can be a generator e.g. sring([exp(2)]) -> ZZ[E]

## PolyRing.index {doc}
Compute index of ``gen`` in ``self.gens``. 

## PolyRing.index#if:gen is None/if:self.ngens/else/assign:i {trail}
indicate impossible choice

## PolyRing.drop {doc}
Remove specified generators from this ring. 

## PolyRing.to_ground#if:self.domain.is_Composite or hasattr(self.domain, 'domain') {lead}
TODO: should AlgebraicField be a Composite domain?

## PolyRing.drop_to_ground {doc}

        Remove specified generators from the ring and inject them into
        its domain.
        

## PolyRing.compose {doc}
Add the generators of ``other`` to ``self``

## PolyRing.add_gens {doc}
Add the elements of ``symbols`` as generators to ``self``

## PolyElement {doc}
Element of multivariate distributed polynomial ring. 

## PolyElement.__hash__#assign:_hash {lead}
XXX: This computes a hash of a dictionary, but currently we don't
protect dictionary from being changed so any use site modifications
will make hashing go wrong. Use this feature with caution until we
figure out how to make a safe API without compromising speed of this
low-level class.

## PolyElement.strip_zero {doc}
Eliminate monomials with zero coefficient. 

## PolyElement.almosteq {doc}
Approximate equality test for polynomials. 

## PolyElement.__pow__#assign:n {lead}
For ring series, we need negative and rational exponent support only
with monomials.

## PolyElement.__pow__#if:n < 0/elif:len(self) <= 5 {trail}
TODO: use an actual density measure

## PolyElement._term_div {lead}
TODO: use // (__floordiv__) for exquo()?

## PolyElement._term_div.term_div~1#if:b_lm == zm {trail}
apparently this is a very common case

## PolyElement._term_div.term_div~2#if:b_lm == zm {trail}
apparently this is a very common case

## PolyElement.degree {doc}

        The leading degree in ``x`` or the main variable.

        Note that the degree of 0 is negative infinity (the SymPy object -oo).

        

## PolyElement.degrees {doc}

        A tuple containing leading degrees in all variables.

        Note that the degree of 0 is negative infinity (the SymPy object -oo)

        

## PolyElement.tail_degree {doc}

        The tail degree in ``x`` or the main variable.

        Note that the degree of 0 is negative infinity (the SymPy object -oo)

        

## PolyElement.tail_degrees {doc}

        A tuple containing tail degrees in all variables.

        Note that the degree of 0 is negative infinity (the SymPy object -oo)

        

## PolyElement.const {doc}
Returns the constant coeffcient. 

## PolyElement.itercoeffs {doc}
Iterator over coefficients of a polynomial. 

## PolyElement.itermonoms {doc}
Iterator over monomials of a polynomial. 

## PolyElement.iterterms {doc}
Iterator over terms of a polynomial. 

## PolyElement.listcoeffs {doc}
Unordered list of polynomial coefficients. 

## PolyElement.listmonoms {doc}
Unordered list of polynomial monomials. 

## PolyElement.listterms {doc}
Unordered list of polynomial terms. 

## PolyElement.content {doc}
Returns GCD of polynomial's coefficients. 

## PolyElement.primitive {doc}
Returns content and a primitive polynomial. 

## PolyElement.monic {doc}
Divides all coefficients by the leading coefficient. 

## PolyElement._gcd#if:ring.domain.is_QQ/else {trail}
TODO: don't use dense representation (port PRS algorithms)

## PolyElement.cancel#assign:u {lead}
Make canonical with respect to sign or quadrant in the case of ZZ_I
or QQ_I. This ensures that the LC of the denominator is canonical by
multiplying top and bottom by a unit of the ring.

## PolyElement.pdiv {lead}
TODO: following methods should point to polynomial
representation independent algorithm implementations.
