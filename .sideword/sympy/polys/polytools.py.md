---
style: plain
---

## <module> {doc}
User-friendly public interface to polynomial functions. 

## <module>#import:sympy.polys~2 {lead}
Required to avoid errors

## Poly.__new__ {doc}
Create a new polynomial instance out of something useful. 

## Poly.new#decorator:classmethod {lead}
Poly does not pass its args to Basic.__new__ to be stored in _args so we
have to emulate them here with an args property that derives from rep
and gens which are instance attributes. This also means we need to
define _hashable_content. The _hashable_content is rep and gens but args
uses expr instead of rep (expr is the Basic version of rep). Passing
expr in args means that Basic methods like subs should work. Using rep
otherwise means that Poly can remain more efficient than Basic by
avoiding creating a Basic instance just to be hashable.

## Poly.new {doc}
Construct :class:`Poly` instance from raw representation. 

## Poly.from_dict {doc}
Construct a polynomial from a ``dict``. 

## Poly.from_list {doc}
Construct a polynomial from a ``list``. 

## Poly.from_poly {doc}
Construct a polynomial from a polynomial. 

## Poly.from_expr {doc}
Construct a polynomial from an expression. 

## Poly._from_dict {doc}
Construct a polynomial from a ``dict``. 

## Poly._from_list {doc}
Construct a polynomial from a ``list``. 

## Poly._from_poly {doc}
Construct a polynomial from a polynomial. 

## Poly._from_expr {doc}
Construct a polynomial from an expression. 

## Poly.zero {doc}
Return zero polynomial with ``self``'s properties. 

## Poly.one {doc}
Return one polynomial with ``self``'s properties. 

## Poly.unit {doc}
Return unit polynomial with ``self``'s properties. 

## Poly.set_domain {doc}
Set the ground domain of ``f``. 

## Poly.get_domain {doc}
Get the ground domain of ``f``. 

## Poly._eval_subs {doc}
Internal implementation of :func:`subs`. 

## Poly.replace#param:f {post}
XXX this does not match Basic's signature

## Poly.match {doc}
Match expression from Poly. See Basic.match()

## Poly.ltrim#for:monom, coeff in rep.items()/if:any(monom[:j])/raise:PolynomialError {lead}
some generator is used in the portion to be trimmed

## Poly.slice {doc}
Take a continuous subsequence of terms of ``f``. 

## Poly.as_list {doc}
Switch to a ``list`` representation. 

## Poly._gen_to_level {doc}
Returns level associated with the given generator. 

## Poly.coeff#raise:NotImplementedError {lead}
the semantics of coeff_monomial and Expr.coeff are different;
if someone is working with a Poly, they should be aware of the
differences and chose the method best suited for the query.
Alternatively, a pure-polys method could be written here but
at this time the ``right`` keyword would be ignored because Poly
doesn't work with non-commutatives.

## Poly.nroots#if:f.rep.dom is ZZ {lead}
For integer and rational coefficients, convert them to integers only
(for accuracy). Otherwise just try to convert the coefficients to
mpmath.mpc and raise an exception if the conversion fails.

## Poly.nroots#try/assign:roots~1 {lead}
We need to add extra precision to guard against losing accuracy.
10 times the degree of the polynomial seems to work well.

## Poly.nroots#try/assign:roots~2 {lead}
Mpmath puts real roots first, then complex ones (as does all_roots)
so we make sure this convention holds here, too.

## Poly.nroots#try/except:NoConvergence/try/assign:roots~1 {lead}
If roots did not converge try again with more extra precision.

## Poly.same_root#assign:eps_sq {lead}
We have delta_sq = delta**2, where delta is a lower bound on the
minimum separation between any two roots of this polynomial.
Let eps = delta/3, and define eps_sq = eps**2 = delta**2/9.

## Poly.same_root#assign:m {lead}
Then 2^n > 1/eps**2.

## Poly.same_root#assign:ev {lead}
Then 2^(-m) < eps.

## Poly.same_root#assign:A, B {lead}
Then for any complex numbers a, b we will have
|a - ev(a)| < eps and |b - ev(b)| < eps.
So if |ev(a) - ev(b)|**2 < eps**2, then
|ev(a) - ev(b)| < eps, hence |a - b| < 3*eps = delta.

## PurePoly {doc}
Class for representing pure polynomials. 

## PurePoly._hashable_content {doc}
Allow SymPy to hash Poly instances. 

## poly_from_expr {doc}
Construct a polynomial from an expression. 

## _poly_from_expr {doc}
Construct a polynomial from an expression. 

## parallel_poly_from_expr {doc}
Construct polynomials from expressions. 

## _parallel_poly_from_expr {doc}
Construct polynomials from expressions. 

## _parallel_poly_from_expr#if:_polys/for:i in _polys {lead}
XXX: this is a temporary solution

## _update_args {doc}
Add a new ``(key, value)`` pair to arguments ``dict``. 

## degree#if:not gen_is_Num/if:f.is_Poly and gen not in p.gens/assign:p, _ {lead}
try recast without explicit gens

## gcd_list#try/if:len(seq) > 1 and all(elt.is_algebraic and elt.is_irrational for elt in seq) {lead}
gcd for domain Q[irrational] (purely algebraic irrational)

## gcd_list#try/if:len(seq) > 1 and all(elt.is_algebraic and elt.is_irrational for elt in seq)/if:all(frc.is_rational for frc in lst)/return {lead}
abs ensures that the gcd is always non-negative

## gcd#try/assign:a, b {lead}
gcd for domain Q[irrational] (purely algebraic irrational)

## gcd#try/if:a.is_algebraic and a.is_irrational and b.is_algebraic and b.is_irrational/if:frc.is_rational/return {lead}
abs ensures that the returned gcd is always non-negative

## lcm_list#try/if:len(seq) > 1 and all(elt.is_algebraic and elt.is_irrational for elt in seq) {lead}
lcm for domain Q[irrational] (purely algebraic irrational)

## lcm#try/assign:a, b {lead}
lcm for domain Q[irrational] (purely algebraic irrational)

## terms_gcd#assign:coeff, f {lead}
base the clearing on the form of the original expression, not
the (perhaps) Mul that we have now

## gff {doc}
Compute greatest factorial factorization of ``f``. 

## _sorted_factors {doc}
Sort a list of ``(expr, exp)`` pairs. 

## _factors_product {doc}
Multiply a list of ``(expr, exp)`` pairs. 

## _symbolic_factor_list {doc}
Helper function for :func:`_symbolic_factor`. 

## _symbolic_factor {doc}
Helper function for :func:`_factor`. 

## _generic_factor_list {doc}
Helper function for :func:`sqf_list` and :func:`factor_list`. 

## _generic_factor {doc}
Helper function for :func:`sqf` and :func:`factor`. 

## to_rational_coeffs._try_rescale {doc}

        try rescaling ``x -> alpha*x`` to convert f to a polynomial
        with rational coefficients.
        Returns ``alpha, f``; if the rescaling is successful,
        ``alpha`` is the rescaling factor, and ``f`` is the rescaled
        polynomial; else ``alpha`` is ``None``.
        

## to_rational_coeffs._try_translate {doc}

        try translating ``x -> x + alpha`` to convert f to a polynomial
        with rational coefficients.
        Returns ``alpha, f``; if the translating is successful,
        ``alpha`` is the translating factor, and ``f`` is the shifted
        polynomial; else ``alpha`` is ``None``.
        

## to_rational_coeffs._has_square_roots {doc}

        Return True if ``f`` is a sum with square roots but no other root
        

## factor._try_factor {doc}

            Factor, but avoid changing the expression when unable to.
            

## factor#if:deep/assign:partials {lead}
clean up any subexpressions that may have been expanded
while factoring out a larger expression

## refine_root#try/if:not isinstance(f, Poly) and not F.gen.is_Symbol/raise:PolynomialError {lead}
root of sin(x) + 1 is -1 but when someone
passes an Expr instead of Poly they may not expect
that the generator will be sin(x), not x

## count_roots#try/if:not isinstance(f, Poly) and not F.gen.is_Symbol/raise:PolynomialError {lead}
root of sin(x) + 1 is -1 but when someone
passes an Expr instead of Poly they may not expect
that the generator will be sin(x), not x

## real_roots#try/if:not isinstance(f, Poly) and not F.gen.is_Symbol/raise:PolynomialError {lead}
root of sin(x) + 1 is -1 but when someone
passes an Expr instead of Poly they may not expect
that the generator will be sin(x), not x

## nroots#try/if:not isinstance(f, Poly) and not F.gen.is_Symbol/raise:PolynomialError {lead}
root of sin(x) + 1 is -1 but when someone
passes an Expr instead of Poly they may not expect
that the generator will be sin(x), not x

## ground_roots#try/if:not isinstance(f, Poly) and not F.gen.is_Symbol/raise:PolynomialError {lead}
root of sin(x) + 1 is -1 but when someone
passes an Expr instead of Poly they may not expect
that the generator will be sin(x), not x

## nth_power_roots_poly#try/if:not isinstance(f, Poly) and not F.gen.is_Symbol/raise:PolynomialError {lead}
root of sin(x) + 1 is -1 but when someone
passes an Expr instead of Poly they may not expect
that the generator will be sin(x), not x

## cancel#try/except:PolynomialError/if:f.is_Add or f.is_Mul {lead}
Handling of noncommutative and/or piecewise expressions

## cancel#try/except:PolynomialError/if:f.is_Add or f.is_Mul/else/for:e in pot/if:isinstance(e, (tuple, Tuple, BooleanAtom)) {lead}
XXX: This should really skip anything that's not Expr.

## cancel#try/except:PolynomialError/if:f.is_Add or f.is_Mul/else/for:e in pot/try/call:pot.skip {trail}
this was handled successfully

## is_zero_dimensional {doc}

    Checks if the ideal generated by a Groebner basis is zero-dimensional.

    The algorithm checks if the set of monomials not divisible by the
    leading monomial of any element of ``F`` is bounded.

    References
    ==========

    David A. Cox, John B. Little, Donal O'Shea. Ideals, Varieties and
    Algorithms, 3rd edition, p. 230

    

## GroebnerBasis {doc}
Represents a reduced Groebner basis. 

## GroebnerBasis.__new__ {doc}
Compute a reduced Groebner basis for a system of polynomials. 

## GroebnerBasis.is_zero_dimensional {doc}

        Checks if the ideal generated by a Groebner basis is zero-dimensional.

        The algorithm checks if the set of monomials not divisible by the
        leading monomial of any element of ``F`` is bounded.

        References
        ==========

        David A. Cox, John B. Little, Donal O'Shea. Ideals, Varieties and
        Algorithms, 3rd edition, p. 230

        

## GroebnerBasis.is_zero_dimensional#return {lead}
If any element of the exponents vector is zero, then there's
a variable for which there's no degree bound and the ideal
generated by this Groebner basis isn't zero-dimensional.
