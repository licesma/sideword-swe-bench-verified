---
style: plain
---

## <module> {doc}
OO layer for several polynomial representations. 

## GenericPoly {doc}
Base class for low-level polynomial representations. 

## GenericPoly.ground_to_ring {doc}
Make the ground domain a ring. 

## GenericPoly.ground_to_field {doc}
Make the ground domain a field. 

## GenericPoly.ground_to_exact {doc}
Make the ground domain exact. 

## DMP {doc}
Dense Multivariate Polynomials over `K`. 

## DMP.__init__#if:lev is not None/if:type(rep) is dict {lead}
Not possible to check with isinstance

## DMP.unify {doc}
Unify representations of two multivariate polynomials. 

## DMP.per {doc}
Create a DMP out of the given representation. 

## DMP.from_list {doc}
Create an instance of ``cls`` given a list of native coefficients. 

## DMP.from_sympy_list {doc}
Create an instance of ``cls`` given a list of SymPy coefficients. 

## DMP.to_dict {doc}
Convert ``f`` to a dict representation with native coefficients. 

## DMP.to_sympy_dict {doc}
Convert ``f`` to a dict representation with SymPy coefficients. 

## DMP.to_list {doc}
Convert ``f`` to a list representation with native coefficients. 

## DMP.to_sympy_list {doc}
Convert ``f`` to a list representation with SymPy coefficients. 

## DMP.to_tuple {doc}

        Convert ``f`` to a tuple representation with native coefficients.

        This is needed for hashing.
        

## DMP.from_dict {doc}
Construct and instance of ``cls`` from a ``dict`` representation. 

## DMP.to_ring {doc}
Make the ground domain a ring. 

## DMP.to_field {doc}
Make the ground domain a field. 

## DMP.to_exact {doc}
Make the ground domain exact. 

## DMP.convert {doc}
Convert the ground domain of ``f``. 

## DMP.slice {doc}
Take a continuous subsequence of terms of ``f``. 

## DMP.coeffs {doc}
Returns all non-zero coefficients from ``f`` in lex order. 

## DMP.monoms {doc}
Returns all non-zero monomials from ``f`` in lex order. 

## DMP.terms {doc}
Returns all non-zero terms from ``f`` in lex order. 

## DMP.all_coeffs {doc}
Returns all coefficients from ``f``. 

## DMP.all_monoms {doc}
Returns all monomials from ``f``. 

## DMP.all_terms {doc}
Returns all terms from a ``f``. 

## DMP.lift {doc}
Convert algebraic coefficients to rationals. 

## DMP.deflate {doc}
Reduce degree of `f` by mapping `x_i^m` to `y_i`. 

## DMP.inject {doc}
Inject ground domain generators into ``f``. 

## DMP.eject {doc}
Eject selected generators into the ground domain. 

## DMP.terms_gcd {doc}
Remove GCD of terms from the polynomial ``f``. 

## DMP.add_ground {doc}
Add an element of the ground domain to ``f``. 

## DMP.sub_ground {doc}
Subtract an element of the ground domain from ``f``. 

## DMP.mul_ground {doc}
Multiply ``f`` by a an element of the ground domain. 

## DMP.quo_ground {doc}
Quotient of ``f`` by a an element of the ground domain. 

## DMP.exquo_ground {doc}
Exact quotient of ``f`` by a an element of the ground domain. 

## DMP.abs {doc}
Make all coefficients in ``f`` positive. 

## DMP.neg {doc}
Negate all coefficients in ``f``. 

## DMP.add {doc}
Add two multivariate polynomials ``f`` and ``g``. 

## DMP.sub {doc}
Subtract two multivariate polynomials ``f`` and ``g``. 

## DMP.mul {doc}
Multiply two multivariate polynomials ``f`` and ``g``. 

## DMP.sqr {doc}
Square a multivariate polynomial ``f``. 

## DMP.pow {doc}
Raise ``f`` to a non-negative power ``n``. 

## DMP.pdiv {doc}
Polynomial pseudo-division of ``f`` and ``g``. 

## DMP.prem {doc}
Polynomial pseudo-remainder of ``f`` and ``g``. 

## DMP.pquo {doc}
Polynomial pseudo-quotient of ``f`` and ``g``. 

## DMP.pexquo {doc}
Polynomial exact pseudo-quotient of ``f`` and ``g``. 

## DMP.div {doc}
Polynomial division with remainder of ``f`` and ``g``. 

## DMP.rem {doc}
Computes polynomial remainder of ``f`` and ``g``. 

## DMP.quo {doc}
Computes polynomial quotient of ``f`` and ``g``. 

## DMP.exquo {doc}
Computes polynomial exact quotient of ``f`` and ``g``. 

## DMP.degree {doc}
Returns the leading degree of ``f`` in ``x_j``. 

## DMP.degree_list {doc}
Returns a list of degrees of ``f``. 

## DMP.total_degree {doc}
Returns the total degree of ``f``. 

## DMP.homogenize {doc}
Return homogeneous polynomial of ``f``

## DMP.homogeneous_order {doc}
Returns the homogeneous order of ``f``. 

## DMP.LC {doc}
Returns the leading coefficient of ``f``. 

## DMP.TC {doc}
Returns the trailing coefficient of ``f``. 

## DMP.nth {doc}
Returns the ``n``-th coefficient of ``f``. 

## DMP.max_norm {doc}
Returns maximum norm of ``f``. 

## DMP.l1_norm {doc}
Returns l1 norm of ``f``. 

## DMP.l2_norm_squared {doc}
Return squared l2 norm of ``f``. 

## DMP.clear_denoms {doc}
Clear denominators, but keep the ground domain. 

## DMP.integrate {doc}
Computes the ``m``-th order indefinite integral of ``f`` in ``x_j``. 

## DMP.diff {doc}
Computes the ``m``-th order derivative of ``f`` in ``x_j``. 

## DMP.eval {doc}
Evaluates ``f`` at the given point ``a`` in ``x_j``. 

## DMP.half_gcdex {doc}
Half extended Euclidean algorithm, if univariate. 

## DMP.gcdex {doc}
Extended Euclidean algorithm, if univariate. 

## DMP.invert {doc}
Invert ``f`` modulo ``g``, if possible. 

## DMP.revert {doc}
Compute ``f**(-1)`` mod ``x**n``. 

## DMP.subresultants {doc}
Computes subresultant PRS sequence of ``f`` and ``g``. 

## DMP.resultant {doc}
Computes resultant of ``f`` and ``g`` via PRS. 

## DMP.discriminant {doc}
Computes discriminant of ``f``. 

## DMP.cofactors {doc}
Returns GCD of ``f`` and ``g`` and their cofactors. 

## DMP.gcd {doc}
Returns polynomial GCD of ``f`` and ``g``. 

## DMP.lcm {doc}
Returns polynomial LCM of ``f`` and ``g``. 

## DMP.cancel {doc}
Cancel common factors in a rational function ``f/g``. 

## DMP.trunc {doc}
Reduce ``f`` modulo a constant ``p``. 

## DMP.monic {doc}
Divides all coefficients by ``LC(f)``. 

## DMP.content {doc}
Returns GCD of polynomial coefficients. 

## DMP.primitive {doc}
Returns content and a primitive form of ``f``. 

## DMP.compose {doc}
Computes functional composition of ``f`` and ``g``. 

## DMP.decompose {doc}
Computes functional decomposition of ``f``. 

## DMP.shift {doc}
Efficiently compute Taylor shift ``f(x + a)``. 

## DMP.transform {doc}
Evaluate functional transformation ``q**n * f(p/q)``.

## DMP.sturm {doc}
Computes the Sturm sequence of ``f``. 

## DMP.cauchy_upper_bound {doc}
Computes the Cauchy upper bound on the roots of ``f``. 

## DMP.cauchy_lower_bound {doc}
Computes the Cauchy lower bound on the nonzero roots of ``f``. 

## DMP.mignotte_sep_bound_squared {doc}
Computes the squared Mignotte bound on root separations of ``f``. 

## DMP.gff_list {doc}
Computes greatest factorial factorization of ``f``. 

## DMP.norm {doc}
Computes ``Norm(f)``.

## DMP.sqf_norm {doc}
Computes square-free norm of ``f``. 

## DMP.sqf_part {doc}
Computes square-free part of ``f``. 

## DMP.sqf_list {doc}
Returns a list of square-free factors of ``f``. 

## DMP.sqf_list_include {doc}
Returns a list of square-free factors of ``f``. 

## DMP.factor_list {doc}
Returns a list of irreducible factors of ``f``. 

## DMP.factor_list_include {doc}
Returns a list of irreducible factors of ``f``. 

## DMP.intervals {doc}
Compute isolating intervals for roots of ``f``. 

## DMP.refine_root {doc}

        Refine an isolating interval to the given precision.

        ``eps`` should be a rational number.

        

## DMP.count_real_roots {doc}
Return the number of real roots of ``f`` in ``[inf, sup]``. 

## DMP.count_complex_roots {doc}
Return the number of complex roots of ``f`` in ``[inf, sup]``. 

## DMP.is_zero {doc}
Returns ``True`` if ``f`` is a zero polynomial. 

## DMP.is_one {doc}
Returns ``True`` if ``f`` is a unit polynomial. 

## DMP.is_ground {doc}
Returns ``True`` if ``f`` is an element of the ground domain. 

## DMP.is_sqf {doc}
Returns ``True`` if ``f`` is a square-free polynomial. 

## DMP.is_monic {doc}
Returns ``True`` if the leading coefficient of ``f`` is one. 

## DMP.is_primitive {doc}
Returns ``True`` if the GCD of the coefficients of ``f`` is one. 

## DMP.is_linear {doc}
Returns ``True`` if ``f`` is linear in all its variables. 

## DMP.is_quadratic {doc}
Returns ``True`` if ``f`` is quadratic in all its variables. 

## DMP.is_monomial {doc}
Returns ``True`` if ``f`` is zero or has only one term. 

## DMP.is_homogeneous {doc}
Returns ``True`` if ``f`` is a homogeneous polynomial. 

## DMP.is_irreducible {doc}
Returns ``True`` if ``f`` has no factors over its domain. 

## DMP.is_cyclotomic {doc}
Returns ``True`` if ``f`` is a cyclotomic polynomial. 

## DMF {doc}
Dense Multivariate Fractions over `K`. 

## DMF.poly_unify {doc}
Unify a multivariate fraction and a polynomial. 

## DMF.frac_unify {doc}
Unify representations of two multivariate fractions. 

## DMF.per {doc}
Create a DMF out of the given representation. 

## DMF.half_per {doc}
Create a DMP out of the given representation. 

## DMF.numer {doc}
Returns the numerator of ``f``. 

## DMF.denom {doc}
Returns the denominator of ``f``. 

## DMF.cancel {doc}
Remove common factors from ``f.num`` and ``f.den``. 

## DMF.neg {doc}
Negate all coefficients in ``f``. 

## DMF.add {doc}
Add two multivariate fractions ``f`` and ``g``. 

## DMF.sub {doc}
Subtract two multivariate fractions ``f`` and ``g``. 

## DMF.mul {doc}
Multiply two multivariate fractions ``f`` and ``g``. 

## DMF.pow {doc}
Raise ``f`` to a non-negative power ``n``. 

## DMF.quo {doc}
Computes quotient of fractions ``f`` and ``g``. 

## DMF.invert {doc}
Computes inverse of a fraction ``f``. 

## DMF.is_zero {doc}
Returns ``True`` if ``f`` is a zero fraction. 

## DMF.is_one {doc}
Returns ``True`` if ``f`` is a unit fraction. 

## ANP {doc}
Dense Algebraic Number Polynomials over a field. 

## ANP.__init__#if:type(rep) is dict {lead}
Not possible to check with isinstance

## ANP.unify {doc}
Unify representations of two algebraic numbers. 

## ANP.to_dict {doc}
Convert ``f`` to a dict representation with native coefficients. 

## ANP.to_sympy_dict {doc}
Convert ``f`` to a dict representation with SymPy coefficients. 

## ANP.to_list {doc}
Convert ``f`` to a list representation with native coefficients. 

## ANP.to_sympy_list {doc}
Convert ``f`` to a list representation with SymPy coefficients. 

## ANP.to_tuple {doc}

        Convert ``f`` to a tuple representation with native coefficients.

        This is needed for hashing.
        

## ANP.pow {doc}
Raise ``f`` to a non-negative power ``n``. 

## ANP.LC {doc}
Returns the leading coefficient of ``f``. 

## ANP.TC {doc}
Returns the trailing coefficient of ``f``. 

## ANP.is_zero {doc}
Returns ``True`` if ``f`` is a zero algebraic number. 

## ANP.is_one {doc}
Returns ``True`` if ``f`` is a unit algebraic number. 

## ANP.is_ground {doc}
Returns ``True`` if ``f`` is an element of the ground domain. 
