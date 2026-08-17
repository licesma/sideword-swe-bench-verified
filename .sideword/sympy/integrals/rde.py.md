---
style: plain
---

## <module> {doc}

Algorithms for solving the Risch differential equation.

Given a differential field K of characteristic 0 that is a simple
monomial extension of a base field k and f, g in K, the Risch
Differential Equation problem is to decide if there exist y in K such
that Dy + f*y == g and to find one if there are some.  If t is a
monomial over k and the coefficients of f and g are in k(t), then y is
in k(t), and the outline of the algorithm here is given as:

1. Compute the normal part n of the denominator of y.  The problem is
then reduced to finding y' in k<t>, where y == y'/n.
2. Compute the special part s of the denominator of y.   The problem is
then reduced to finding y'' in k[t], where y == y''/(n*s)
3. Bound the degree of y''.
4. Reduce the equation Dy + f*y == g to a similar equation with f, g in
k[t].
5. Find the solutions in k[t] of bounded degree of the reduced equation.

See Chapter 6 of "Symbolic Integration I: Transcendental Functions" by
Manuel Bronstein.  See also the docstring of risch.py.


## order_at {lead}
TODO: Add messages to NonElementaryIntegralException errors

## order_at {doc}

    Computes the order of a at p, with respect to t.

    Explanation
    ===========

    For a, p in k[t], the order of a at p is defined as nu_p(a) = max({n
    in Z+ such that p**n|a}), where a != 0.  If a == 0, nu_p(a) = +oo.

    To compute the order at a rational function, a/b, use the fact that
    nu_p(a/b) == nu_p(a) - nu_p(b).
    

## order_at#assign:power_list {lead}
Uses binary search for calculating the power. power_list collects the tuples
(p^k,k) where each k is some power of 2. After deciding the largest k
such that k is power of 2 and p^k|a the loop iteratively calculates
the actual power.

## order_at_oo {doc}

    Computes the order of a/d at oo (infinity), with respect to t.

    For f in k(t), the order or f at oo is defined as deg(d) - deg(a), where
    f == a/d.
    

## weak_normalizer {doc}

    Weak normalization.

    Explanation
    ===========

    Given a derivation D on k[t] and f == a/d in k(t), return q in k[t]
    such that f - Dq/q is weakly normalized with respect to t.

    f in k(t) is said to be "weakly normalized" with respect to t if
    residue_p(f) is not a positive integer for any normal irreducible p
    in k[t] such that f is in R_p (Definition 6.1.1).  If f has an
    elementary integral, this is equivalent to no logarithm of
    integral(f) whose argument depends on t has a positive integer
    coefficient, where the arguments of the logarithms not in k(t) are
    in k[t].

    Returns (q, f - Dq/q)
    

## weak_normalizer#assign:g {lead}
Compute d1, where dn == d1*d2**2*...*dn**n is a square-free
factorization of d.

## normal_denom {doc}

    Normal part of the denominator.

    Explanation
    ===========

    Given a derivation D on k[t] and f, g in k(t) with f weakly
    normalized with respect to t, either raise NonElementaryIntegralException,
    in which case the equation Dy + f*y == g has no solution in k(t), or the
    quadruplet (a, b, c, h) such that a, h in k[t], b, c in k<t>, and for any
    solution y in k(t) of Dy + f*y == g, q = y*h in k<t> satisfies
    a*Dq + b*q == c.

    This constitutes step 1 in the outline given in the rde.py docstring.
    

## normal_denom#if:c.div(en)[1]/raise:NonElementaryIntegralException {lead}
en does not divide dn*h**2

## normal_denom#return {lead}
(dn*h, dn*h*f - dn*Dh, dn*h**2*g, h)

## special_denom {doc}

    Special part of the denominator.

    Explanation
    ===========

    case is one of {'exp', 'tan', 'primitive'} for the hyperexponential,
    hypertangent, and primitive cases, respectively.  For the
    hyperexponential (resp. hypertangent) case, given a derivation D on
    k[t] and a in k[t], b, c, in k<t> with Dt/t in k (resp. Dt/(t**2 + 1) in
    k, sqrt(-1) not in k), a != 0, and gcd(a, t) == 1 (resp.
    gcd(a, t**2 + 1) == 1), return the quadruplet (A, B, C, 1/h) such that
    A, B, C, h in k[t] and for any solution q in k<t> of a*Dq + b*q == c,
    r = qh in k[t] satisfies A*Dr + B*r == C.

    For ``case == 'primitive'``, k<t> == k[t], so it returns (a, b, c, 1) in
    this case.

    This constitutes step 2 of the outline given in the rde.py docstring.
    

## special_denom#param:a {post}
TODO: finish writing this and write tests

## special_denom#if:not nb/import:.prde {lead}
Possible cancellation.

## special_denom#if:not nb/if:case == 'exp'/with:DecrementLevel(DE) {trail}
We are guaranteed to not have problems,

## special_denom#if:not nb/if:case == 'exp'/assign:dcoeff/arg:Poly(DE.t, DE.t)/arg:DE.t~1 {post}
because case != 'base'.

## special_denom#if:not nb/if:case == 'exp'/elif:case == 'tan'/with:DecrementLevel(DE) {trail}
We are guaranteed to not have problems,

## special_denom#if:not nb/if:case == 'exp'/elif:case == 'tan'/assign:dcoeff/arg:Poly(DE.t**2+1, DE.t)/arg:DE.t**2+1 {post}
because case != 'base'.

## special_denom#return {lead}
(a*p**N, (b + n*a*Dp/p)*p**N, c*p**(N - n), p**-n)

## bound_degree {doc}

    Bound on polynomial solutions.

    Explanation
    ===========

    Given a derivation D on k[t] and ``a``, ``b``, ``c`` in k[t] with ``a != 0``, return
    n in ZZ such that deg(q) <= n for any solution q in k[t] of
    a*Dq + b*q == c, when parametric=False, or deg(q) <= n for any solution
    c1, ..., cm in Const(k) and q in k[t] of a*Dq + b*q == Sum(ci*gi, (i, 1, m))
    when parametric=True.

    For ``parametric=False``, ``cQ`` is ``c``, a ``Poly``; for ``parametric=True``, ``cQ`` is Q ==
    [q1, ..., qm], a list of Polys.

    This constitutes step 3 of the outline given in the rde.py docstring.
    

## bound_degree#param:a {post}
TODO: finish writing this and write tests

## bound_degree#if:parametric {lead}
The parametric and regular cases are identical, except for this part

## bound_degree#if:case == 'base'/elif:case == 'primitive'/with:DecrementLevel(DE)/if:db == da - 1/try {lead}
if alpha == m*Dt + Dz for z in k and m in ZZ:

## bound_degree#if:case == 'base'/elif:case == 'primitive'/with:DecrementLevel(DE)/if:db == da - 1/elif:db == da/import:.prde {lead}
if alpha == Dz/z for z in k*:

## bound_degree#if:case == 'base'/elif:case == 'primitive'/with:DecrementLevel(DE)/if:db == da - 1/try/else/assign:n/arg:n {post~1}
beta = -lc(a*Dz + b*z)/(z*lc(a))
if beta == m*Dt + Dw for w in k and m in ZZ:

## bound_degree#if:case == 'base'/elif:case == 'primitive'/with:DecrementLevel(DE)/if:db == da - 1/try/else/assign:n/arg:n {post~2}
n = max(n, m)

## bound_degree#if:case == 'base'/elif:case == 'exp'/if:da == db/with:DecrementLevel(DE)/if:A is not None/assign:a, m, z {lead}
if alpha == m*Dt/t + Dz/z for z in k* and m in ZZ:

## bound_degree#if:case == 'base'/elif:case == 'exp'/if:da == db/with:DecrementLevel(DE)/assign:A/arg:alphaa {post}
n = max(n, m)

## spde {doc}

    Rothstein's Special Polynomial Differential Equation algorithm.

    Explanation
    ===========

    Given a derivation D on k[t], an integer n and ``a``,``b``,``c`` in k[t] with
    ``a != 0``, either raise NonElementaryIntegralException, in which case the
    equation a*Dq + b*q == c has no solution of degree at most ``n`` in
    k[t], or return the tuple (B, C, m, alpha, beta) such that B, C,
    alpha, beta in k[t], m in ZZ, and any solution q in k[t] of degree
    at most n of a*Dq + b*q == c must be of the form
    q == alpha*h + beta, where h in k[t], deg(h) <= m, and Dh + B*h == C.

    This constitutes step 4 of the outline given in the rde.py docstring.
    

## spde#while:True/if:c.is_zero/return/item:zero~1 {trail}
-1 is more to the point

## spde#while:True/if:not c.rem(g).is_zero {trail}
g does not divide c

## no_cancel_b_large {doc}

    Poly Risch Differential Equation - No cancellation: deg(b) large enough.

    Explanation
    ===========

    Given a derivation D on k[t], ``n`` either an integer or +oo, and ``b``,``c``
    in k[t] with ``b != 0`` and either D == d/dt or
    deg(b) > max(0, deg(D) - 1), either raise NonElementaryIntegralException, in
    which case the equation ``Dq + b*q == c`` has no solution of degree at
    most n in k[t], or a solution q in k[t] of this equation with
    ``deg(q) < n``.
    

## no_cancel_b_large#while:not c.is_zero/if:not 0 <= m <= n {trail}
n < 0 or m < 0 or m > n

## no_cancel_b_small {doc}

    Poly Risch Differential Equation - No cancellation: deg(b) small enough.

    Explanation
    ===========

    Given a derivation D on k[t], ``n`` either an integer or +oo, and ``b``,``c``
    in k[t] with deg(b) < deg(D) - 1 and either D == d/dt or
    deg(D) >= 2, either raise NonElementaryIntegralException, in which case the
    equation Dq + b*q == c has no solution of degree at most n in k[t],
    or a solution q in k[t] of this equation with deg(q) <= n, or the
    tuple (h, b0, c0) such that h in k[t], b0, c0, in k, and for any
    solution q in k[t] of degree at most n of Dq + bq == c, y == q - h
    is a solution in k of Dy + b0*y == c0.
    

## no_cancel_b_small#while:not c.is_zero/if:not 0 <= m <= n {trail}
n < 0 or m < 0 or m > n

## no_cancel_equal {lead}
TODO: better name for this function

## no_cancel_equal {doc}

    Poly Risch Differential Equation - No cancellation: deg(b) == deg(D) - 1

    Explanation
    ===========

    Given a derivation D on k[t] with deg(D) >= 2, n either an integer
    or +oo, and b, c in k[t] with deg(b) == deg(D) - 1, either raise
    NonElementaryIntegralException, in which case the equation Dq + b*q == c has
    no solution of degree at most n in k[t], or a solution q in k[t] of
    this equation with deg(q) <= n, or the tuple (h, m, C) such that h
    in k[t], m in ZZ, and C in k[t], and for any solution q in k[t] of
    degree at most n of Dq + b*q == c, y == q - h is a solution in k[t]
    of degree at most m of Dy + b*y == C.
    

## no_cancel_equal#while:not c.is_zero/if:not 0 <= m <= n {trail}
n < 0 or m < 0 or m > n

## cancel_primitive {doc}

    Poly Risch Differential Equation - Cancellation: Primitive case.

    Explanation
    ===========

    Given a derivation D on k[t], n either an integer or +oo, ``b`` in k, and
    ``c`` in k[t] with Dt in k and ``b != 0``, either raise
    NonElementaryIntegralException, in which case the equation Dq + b*q == c
    has no solution of degree at most n in k[t], or a solution q in k[t] of
    this equation with deg(q) <= n.
    

## cancel_primitive#import:.prde {lead}
Delayed imports

## cancel_primitive#with:DecrementLevel(DE)/if:A is not None/if:n == 1 {trail}
b == Dz/z

## cancel_primitive#with:DecrementLevel(DE)/if:A is not None/if:n == 1/raise:NotImplementedError {post}
if z*c == Dp for p in k[t] and deg(p) <= n:
    return p/z
else:
    raise NonElementaryIntegralException

## cancel_primitive#if:c.is_zero/return {trail}
return 0

## cancel_exp {doc}

    Poly Risch Differential Equation - Cancellation: Hyperexponential case.

    Explanation
    ===========

    Given a derivation D on k[t], n either an integer or +oo, ``b`` in k, and
    ``c`` in k[t] with Dt/t in k and ``b != 0``, either raise
    NonElementaryIntegralException, in which case the equation Dq + b*q == c
    has no solution of degree at most n in k[t], or a solution q in k[t] of
    this equation with deg(q) <= n.
    

## cancel_exp#with:DecrementLevel(DE)/if:A is not None/if:a == 1/raise:NotImplementedError {post}
if c*z*t**m == Dp for p in k<t> and q = p/(z*t**m) in k[t] and
deg(q) <= n:
    return q
else:
    raise NonElementaryIntegralException

## cancel_exp#if:c.is_zero/return {trail}
return 0

## cancel_exp#while:not c.is_zero/assign:a1 {lead}
a1 = b + m*Dt/t

## cancel_exp#while:not c.is_zero/with:DecrementLevel(DE)/assign:a1a, a1d {lead}
TODO: Write a dummy function that does this idiom

## cancel_exp#while:not c.is_zero/assign:c {trail}
deg(c) becomes smaller

## solve_poly_rde {doc}

    Solve a Polynomial Risch Differential Equation with degree bound ``n``.

    This constitutes step 4 of the outline given in the rde.py docstring.

    For parametric=False, cQ is c, a Poly; for parametric=True, cQ is Q ==
    [q1, ..., qm], a list of Polys.
    

## solve_poly_rde#if:not b.is_zero and (DE.case == 'base' or b.degree(DE.t) > max(0, DE.d.degree(DE.t) - 1)) {lead}
No cancellation

## solve_poly_rde#if:not b.is_zero and (DE.case == 'base' or b.degree(DE.t) > max(0, DE.d.degree(DE.t) - 1))/if:parametric/import:.prde {lead}
Delayed imports

## solve_poly_rde#if:not b.is_zero and (DE.case == 'base' or b.degree(DE.t) > max(0, DE.d.degree(DE.t) - 1))/elif:(b.is_zero or b.degree(DE.t) < DE.d.degree(DE.t) - 1) and (DE.case == 'base' or DE.d.degree(DE.t) >= 2)/if:isinstance(R, Poly)/else/assign:h, b0, c0 {lead}
XXX: Might k be a field? (pg. 209)

## solve_poly_rde#if:not b.is_zero and (DE.case == 'base' or b.degree(DE.t) > max(0, DE.d.degree(DE.t) - 1))/elif:(b.is_zero or b.degree(DE.t) < DE.d.degree(DE.t) - 1) and (DE.case == 'base' or DE.d.degree(DE.t) >= 2)/if:isinstance(R, Poly)/else/with:DecrementLevel(DE)/if:b0 is None {trail}
See above comment

## solve_poly_rde#if:not b.is_zero and (DE.case == 'base' or b.degree(DE.t) > max(0, DE.d.degree(DE.t) - 1))/elif:DE.d.degree(DE.t) >= 2 and b.degree(DE.t) == DE.d.degree(DE.t) - 1 and n > -b.as_poly(DE.t).LC()/DE.d.as_poly(DE.t).LC()/if:not b.as_poly(DE.t).LC().is_number {lead}
TODO: Is this check necessary, and if so, what should it do if it fails?
b comes from the first element returned from spde()

## solve_poly_rde#if:not b.is_zero and (DE.case == 'base' or b.degree(DE.t) > max(0, DE.d.degree(DE.t) - 1))/elif:DE.d.degree(DE.t) >= 2 and b.degree(DE.t) == DE.d.degree(DE.t) - 1 and n > -b.as_poly(DE.t).LC()/DE.d.as_poly(DE.t).LC()/if:isinstance(R, Poly)/else/assign:y {lead}
XXX: Or should it be rischDE()?

## solve_poly_rde#if:not b.is_zero and (DE.case == 'base' or b.degree(DE.t) > max(0, DE.d.degree(DE.t) - 1))/else/if:b.is_zero {lead}
Cancellation

## rischDE {doc}

    Solve a Risch Differential Equation: Dy + f*y == g.

    Explanation
    ===========

    See the outline in the docstring of rde.py for more information
    about the procedure used.  Either raise NonElementaryIntegralException, in
    which case there is no solution y in the given differential field,
    or return y in k(t) satisfying Dy + f*y == g, or raise
    NotImplementedError, in which case, the algorithms necessary to
    solve the given Risch Differential Equation have not yet been
    implemented.
    

## rischDE#try/assign:n {lead}
Until this is fully implemented, use oo.  Note that this will almost
certainly cause non-termination in spde() (unless A == 1), and
*might* lead to non-termination in the next step for a nonelementary
integral (I don't know for certain yet).  Fortunately, spde() is
currently written recursively, so this will just give
RuntimeError: maximum recursion depth exceeded.

## rischDE#try/except:NotImplementedError/assign:n {lead}
Useful for debugging:
import warnings
warnings.warn("rischDE: Proceeding with n = oo; may cause "
    "non-termination.")
