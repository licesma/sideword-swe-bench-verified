---
style: plain
---

## <module> {doc}

Integrate functions by rewriting them as Meijer G-functions.

There are three user-visible functions that can be used by other parts of the
sympy library to solve various integration problems:

- meijerint_indefinite
- meijerint_definite
- meijerint_inversion

They can be used to compute, respectively, indefinite integrals, definite
integrals over intervals of the real line, and inverse laplace-type integrals
(from c-I*oo to c+I*oo). See the respective docstrings for details.

The main references for this are:

[L] Luke, Y. L. (1969), The Special Functions and Their Approximations,
    Volume 1

[R] Kelly B. Roach.  Meijer G Function Representations.
    In: Proceedings of the 1997 International Symposium on Symbolic and
    Algebraic Computation, pages 205-211, New York, 1997. ACM.

[P] A. P. Prudnikov, Yu. A. Brychkov and O. I. Marichev (1990).
    Integrals and Series: More Special Functions, Vol. 3,.
    Gordon and Breach Science Publisher


## z {lead}
keep this at top for easy reference

## _has#assign:res {lead}
return True if res has f; in the case of Piecewise
only return True if *all* pieces have f

## _create_lookup_table {doc}
 Add formulae for the function -> meijerg lookup table. 

## _create_lookup_table.IsNonPositiveInteger {lead}
[P], Section 8.

## _create_lookup_table#call:add~1 {lead}
Section 8.4.2
TODO this needs more polar_lift (c/f entry for exp)

## _create_lookup_table.A1 {lead}
12

## _create_lookup_table.tmpadd~1#call:add {lead}
XXX the a**2 is bad for matching

## _create_lookup_table.tmpadd~2 {lead}
13

## _create_lookup_table#call:tmpadd~8/arg:S.Half {post}
(those after look obscure)

## _create_lookup_table#call:add~8 {lead}
Section 8.4.3

## _create_lookup_table#call:add~9 {lead}
TODO can do sin^n, sinh^n by expansion ... where?
8.4.4 (hyperbolic functions)

## _create_lookup_table#call:add~11 {lead}
Section 8.4.5
TODO can do t + a. but can also do by expansion... (XXX not really)

## _create_lookup_table#call:add~13 {lead}
Section 8.4.6 (sinc function)

## _create_lookup_table.make_log1 {lead}
Section 8.5.5

## _create_lookup_table#call:addi~1 {lead}
TODO these only hold for positive p, and can be made more general
     but who uses log(x)*Heaviside(a-x) anyway ...
TODO also it would be nice to derive them recursively ...

## _create_lookup_table#call:addi~5 {post}
TODO log(x)/(x+a) and log(x)/(x-1) can also be done. should they
     be derivable?
TODO further formulae in this section seem obscure

## _create_lookup_table#call:addi~6 {lead~1}
Sections 8.4.9-10
TODO

## _create_lookup_table#call:addi~6 {lead~2}
Section 8.4.11

## _create_lookup_table#call:add~14 {lead}
Section 8.4.12

## _create_lookup_table#call:add~16 {lead}
Section 8.4.13

## _create_lookup_table#call:add~18 {lead}
generalized exponential integral

## _create_lookup_table#call:add~19 {lead}
Section 8.4.14

## _create_lookup_table#call:add~20 {lead}
TODO exp(-x)*erf(I*x) does not work

## _create_lookup_table#call:add~21 {lead}
This formula for erfi(z) yields a wrong(?) minus sign
add(erfi(t), [1], [], [S.Half], [0], -t**2, I/sqrt(pi))

## _create_lookup_table#call:add~22 {lead}
Fresnel Integrals

## _create_lookup_table#call:add~24 {lead}
\#### bessel-type functions #####
Section 8.4.19

## _create_lookup_table#call:add~25 {lead~1}
all of the following are derivable
add(sin(t)*besselj(a, t), [Rational(1, 4), Rational(3, 4)], [], [(1+a)/2],
   [-a/2, a/2, (1-a)/2], t**2, 1/sqrt(2))
add(cos(t)*besselj(a, t), [Rational(1, 4), Rational(3, 4)], [], [a/2],
   [-a/2, (1+a)/2, (1-a)/2], t**2, 1/sqrt(2))
add(besselj(a, t)**2, [S.Half], [], [a], [-a, 0], t**2, 1/sqrt(pi))
add(besselj(a, t)*besselj(b, t), [0, S.Half], [], [(a + b)/2],
   [-(a+b)/2, (a - b)/2, (b - a)/2], t**2, 1/sqrt(pi))

## _create_lookup_table#call:add~25 {lead~2}
Section 8.4.20

## _create_lookup_table#call:add~26 {lead~1}
TODO all of the following should be derivable
add(sin(t)*bessely(a, t), [Rational(1, 4), Rational(3, 4)], [(1 - a - 1)/2],
   [(1 + a)/2, (1 - a)/2], [(1 - a - 1)/2, (1 - 1 - a)/2, (1 - 1 + a)/2],
   t**2, 1/sqrt(2))
add(cos(t)*bessely(a, t), [Rational(1, 4), Rational(3, 4)], [(0 - a - 1)/2],
   [(0 + a)/2, (0 - a)/2], [(0 - a - 1)/2, (1 - 0 - a)/2, (1 - 0 + a)/2],
   t**2, 1/sqrt(2))
add(besselj(a, t)*bessely(b, t), [0, S.Half], [(a - b - 1)/2],
   [(a + b)/2, (a - b)/2], [(a - b - 1)/2, -(a + b)/2, (b - a)/2],
   t**2, 1/sqrt(pi))
addi(bessely(a, t)**2,
    [(2/sqrt(pi), meijerg([], [S.Half, S.Half - a], [0, a, -a],
                          [S.Half - a], t**2)),
     (1/sqrt(pi), meijerg([S.Half], [], [a], [-a, 0], t**2))],
    True)
addi(bessely(a, t)*bessely(b, t),
    [(2/sqrt(pi), meijerg([], [0, S.Half, (1 - a - b)/2],
                          [(a + b)/2, (a - b)/2, (b - a)/2, -(a + b)/2],
                          [(1 - a - b)/2], t**2)),
     (1/sqrt(pi), meijerg([0, S.Half], [], [(a + b)/2],
                          [-(a + b)/2, (a - b)/2, (b - a)/2], t**2))],
    True)

## _create_lookup_table#call:add~26 {lead~2}
Section 8.4.21 ?
Section 8.4.22

## _create_lookup_table#call:add~26/arg:besseli(a, t)/arg:a {post}
TODO many more formulas. should all be derivable

## _create_lookup_table#call:add~27 {lead}
Section 8.4.23

## _create_lookup_table#call:add~27/arg:besselk(a, t)/arg:a {post}
TODO many more formulas. should all be derivable

## _create_lookup_table#call:add~28 {lead}
Complete elliptic integrals K(z) and E(z)

## <module>#import:sympy.utilities.timeutils {lead}
\###################################################################
First some helper functions.
\###################################################################

## _mytype {doc}
 Create a hashable entity describing the type of f. 

## _CoeffExpValueError {doc}

    Exception raised by _get_coeff_exp, for internal use only.
    

## _functions {doc}
 Find the types of functions in expr, to estimate the complexity. 

## _mul_args {doc}

    Return a list ``L`` such that ``Mul(*L) == f``.

    If ``f`` is not a ``Mul`` or ``Pow``, ``L=[f]``.
    If ``f=g**n`` for an integer ``n``, ``L=[g]*n``.
    If ``f`` is a ``Mul``, ``L`` comes from applying ``_mul_args`` to all factors of ``f``.
    

## _inflate_g {doc}
 Return C, h such that h is a G function of argument z**n and
        g = C*h. 

## _inflate_g.inflate {lead}
TODO should this be a method of meijerg?
See: [L, page 150, equation (5)]

## _inflate_g.inflate {doc}
 (a1, .., ak) -> (a1/n, (a1+1)/n, ..., (ak + n-1)/n) 

## _flip_g {doc}
 Turn the G function into one of inverse argument
        (i.e. G(1/x) -> G'(x)) 

## _flip_g.tr {lead}
See [L], section 5.2

## _inflate_fox_h {doc}

    Let d denote the integrand in the definition of the G function ``g``.
    Consider the function H which is defined in the same way, but with
    integrand d/Gamma(a*s) (contour conventions as usual).

    If ``a`` is rational, the function H can be written as C*G, for a constant C
    and a G-function G.

    This function returns C, G.
    

## _inflate_fox_h#assign:D, g {lead}
We use the substitution s->qs, i.e. inflate g by q. We are left with an
extra factor of Gamma(p*s), for which we use Gauss' multiplication
theorem.

## _dummy {doc}

    Return a dummy. This will return the same dummy if the same token+name is
    requested more than once, and it is not already in expr.
    This is for being cache-friendly.
    

## _dummy_ {doc}

    Return a dummy associated to name and token. Same effect as declaring
    it globally.
    

## _is_analytic {doc}
 Check if f(x), when expressed using G functions on the positive reals,
        will in fact agree with the G functions almost everywhere 

## _condsimp#assign:rules {lead}
transforms tests use 0, 4, 5 and 11-14
meijer tests use 0, 2, 11, 14
joint_rv uses 6, 7

## _condsimp#assign:rules/item:(Or(p < q, Eq(p, q)), p <= q)/item:Or(p < q, Eq(p, q))/arg:Eq(p, q)/arg:p {trail}
0

## _condsimp#assign:rules/item:(And(Abs(arg(p)) <= pi, Abs(arg(p) - 2*pi) <= pi), Eq(arg(p) - pi, 0)) {lead}
The next two obviously are instances of a general pattern, but it is
easier to spell out the few cases we care about.

## _condsimp#assign:rules/item:(And(Abs(arg(p)) <= pi, Abs(arg(p) - 2*pi) <= pi), Eq(arg(p) - pi, 0))/item:Eq(arg(p) - pi, 0)/arg:arg(p) - pi {trail}
1

## _condsimp#assign:rules/item:(And(Abs(2*arg(p) + pi) <= pi, Abs(2*arg(p) - pi) <= pi), Eq(arg(p), 0))/item:Eq(arg(p), 0)/arg:arg(p)/arg:p {trail}
2

## _condsimp#assign:rules/item:(And(Abs(2*arg(p) + pi) < pi, Abs(2*arg(p) - pi) <= pi), S.false)/item:S.false {trail}
3

## _condsimp#assign:rules/item:(And(Abs(arg(p) - pi/2) <= pi/2, Abs(arg(p) + pi/2) <= pi/2), Eq(arg(p), 0))/item:Eq(arg(p), 0)/arg:arg(p)/arg:p {trail}
4

## _condsimp#assign:rules/item:(And(Abs(arg(p) - pi/2) <= pi/2, Abs(arg(p) + pi/2) < pi/2), S.false)/item:S.false {trail}
5

## _condsimp#assign:rules/item:(And(Abs(arg(p**2/2 + 1)) < pi, Ne(Abs(arg(p**2/2 + 1)), pi)), S.true)/item:S.true {trail}
6

## _condsimp#assign:rules/item:(Or(Abs(arg(p**2/2 + 1)) < pi, Ne(1/(p**2/2 + 1), 0)), S.true)/item:S.true {trail}
7

## _condsimp#assign:rules/item:(And(Abs(unbranched_argument(p)) <= pi, Abs(unbranched_argument(exp_polar(-2*pi*S.ImaginaryUnit)*p)) <= pi), Eq(unbranched_argument(exp_polar(-S.ImaginaryUnit*pi)*p), 0))/item:Eq(unbranched_argument(exp_polar(-S.ImaginaryUnit*pi)*p), 0)/arg:unbranched_argument(exp_polar(-S.ImaginaryUnit*pi)*p)/arg:exp_polar(-S.ImaginaryUnit*pi)*p {trail}
8

## _condsimp#assign:rules/item:(And(Abs(unbranched_argument(p)) <= pi/2, Abs(unbranched_argument(exp_polar(-pi*S.ImaginaryUnit)*p)) <= pi/2), Eq(unbranched_argument(exp_polar(-S.ImaginaryUnit*pi/2)*p), 0))/item:Eq(unbranched_argument(exp_polar(-S.ImaginaryUnit*pi/2)*p), 0)/arg:unbranched_argument(exp_polar(-S.ImaginaryUnit*pi/2)*p)/arg:exp_polar(-S.ImaginaryUnit*pi/2)*p {trail}
9

## _condsimp#assign:rules/item:(Or(p <= q, And(p < q, r)), p <= q)/item:Or(p <= q, And(p < q, r))/arg:And(p < q, r)/arg:p < q {trail}
10

## _condsimp#assign:rules/item:(Ne(p**2, 1) & (p**2 > 1), p**2 > 1)/item:Ne(p**2, 1) & (p**2 > 1) {trail}
11

## _condsimp#assign:rules/item:(Ne(1/p, 1) & (cos(Abs(arg(p)))*Abs(p) > 1), Abs(p) > 1)/item:Ne(1/p, 1) & (cos(Abs(arg(p)))*Abs(p) > 1) {trail}
12

## _condsimp#assign:rules/item:(Ne(p, 2) & (cos(Abs(arg(p)))*Abs(p) > 2), Abs(p) > 2)/item:Ne(p, 2) & (cos(Abs(arg(p)))*Abs(p) > 2) {trail}
13

## _condsimp#assign:rules/item:((Abs(arg(p)) < pi/2) & (cos(Abs(arg(p)))*sqrt(Abs(p**2)) > 1), p**2 > 1)/item:(Abs(arg(p)) < pi/2) & (cos(Abs(arg(p)))*sqrt(Abs(p**2)) > 1) {trail}
14

## _condsimp.rel_touchup {lead}
final tweak

## _condsimp.rel_touchup#assign:LHS {lead}
handle Eq(*, 0)

## _eval_cond {doc}
 Re-evaluate the conditions. 

## _my_principal_branch {lead}
\###################################################################
Now the "backbone" functions to do actual integration.
\###################################################################

## _my_principal_branch {doc}
 Bring expr nearer to its principal branch by removing superfluous
        factors.
        This function does *not* guarantee to yield the principal branch,
        to avoid introducing opaque principal_branch() objects,
        unless full_pb=True. 

## _rewrite_saxena_1 {doc}

    Rewrite the integral fac*po*g dx, from zero to infinity, as
    integral fac*G, where G has argument a*x. Note po=x**s.
    Return fac, G.
    

## _rewrite_saxena_1#assign:C {lead}
We substitute t = x**b.

## _rewrite_saxena_1#assign:C {post}
Absorb a factor of (at)**((1 + s)/b - 1).

## _check_antecedents_1 {doc}

    Return a condition under which the mellin transform of g exists.
    Any power of x has already been absorbed into the G function,
    so this is just $\int_0^\infty g\, dx$.

    See [L, section 5.6.1]. (Note that s=1.)

    If ``helper`` is True, only check if the MT exists at infinity, i.e. if
    $\int_1^\infty g\, dx$ exists.
    

## _check_antecedents_1#assign:delta {lead}
NOTE if you update these conditions, please update the documentation as well

## _check_antecedents_1#assign:case1 {lead}
case 1

## _check_antecedents_1#assign:extra~2 {lead}
case 2

## _check_antecedents_1#assign:extra~3 {lead}
case 3

## _check_antecedents_1#assign:case_extra~1 {lead~1}
TODO altered cases 4-7

## _check_antecedents_1#assign:case_extra~1 {lead~2}
extra case from wofram functions site:
(reproduced verbatim from Prudnikov, section 2.24.2)
http://functions.wolfram.com/HypergeometricFunctions/MeijerG/21/02/01/

## _check_antecedents_1#return {lead}
TODO This leaves only one case from the three listed by Prudnikov.
     Investigate if these indeed cover everything; if so, remove the rest.

## _int0oo_1#assign:eta, _ {lead}
See [L, section 5.6.1]. Note that s=1.

## _int0oo_1#for:b in g.bm {lead}
XXX TODO we should reduce order first

## _rewrite_saxena#assign:exp {lead}
arbitrarily tack on the x**s part to g1
TODO should we try both?

## _check_antecedents {doc}
 Return a condition under which the integral theorem applies. 

## _check_antecedents#param:g1 {post}
 Yes, this is madness.
XXX TODO this is a testing *nightmare*
NOTE if you update these conditions, please update the documentation as well

## _check_antecedents#assign:sigma, _ {lead}
The following conditions are found in
[P], Section 2.24.1

They are also reproduced (verbatim!) at
http://functions.wolfram.com/HypergeometricFunctions/MeijerG/21/02/03/

Note: k=l=r=alpha=1

## _check_antecedents#assign:z0 {lead}
The following condition is *not* implemented as stated on the wolfram
function site. In the book of Prudnikov there is an additional part
(the And involving re()). However, I only have this book in russian, and
I don't read any russian. The following condition is what other people
have told me it means.
Worryingly, it is different from the condition implemented in REDUCE.
The REDUCE implementation:
  https://reduce-algebra.svn.sourceforge.net/svnroot/reduce-algebra/trunk/packages/defint/definta.red
  (search for tst14)
The Wolfram alpha version:
  http://functions.wolfram.com/HypergeometricFunctions/MeijerG/21/02/03/03/0014/

## _check_antecedents._cond {doc}
Returns True if abs(arg(1-z)) < pi, avoiding arg(0).

            Explanation
            ===========

            If ``z`` is 1 then arg is NaN. This raises a
            TypeError on `NaN < pi`. Previously this gave `False` so
            this behavior has been hardcoded here but someone should
            check if this NaN is more serious! This NaN is triggered by
            test_meijerint() in test_meijerint.py:
            `meijerint_definite(exp(x), x, 0, I)`
            

## _check_antecedents#if:zos == 1/zso/else/assign:c14~2 {lead}
Since r=k=l=1, in our case there is c14_alt which is the same as calling
us with (g1, g2) = (g2, g1). The conditions below enumerate all cases
(i.e. we don't have to try arguments reversed by hand), and indeed try
all symmetric cases. (i.e. whenever there is a condition involving c14,
there is also a dual condition which is exactly what we would get when g1,
g2 were interchanged, *but c14 was unaltered*).
Hence the following seems correct:

## _check_antecedents#try/if:_eval_cond(lambda_c > 0) != False {lead}
the TypeError might be raised here, e.g. if lambda_c is NaN

## _check_antecedents#assign:conds~1 {lead}
We will return Or(*conds)

## _check_antecedents#assign:conds~2/item:And(m*n*s*t != 0, bstar.is_positive is True, cstar.is_positive is True, c1, c2, c3, c10, c12)/arg:c12 {trail}
1

## _check_antecedents#assign:conds~3/item:And(Eq(u, v), Eq(bstar, 0), cstar.is_positive is True, sigma.is_positive is True, re(rho) < 1, c1, c2, c3, c12)/arg:c1 {trail}
2

## _check_antecedents#assign:conds~4/item:And(Eq(p, q), Eq(cstar, 0), bstar.is_positive is True, omega.is_positive is True, re(mu) < 1, c1, c2, c3, c10)/arg:c1 {trail}
3

## _check_antecedents#assign:conds~5/item:And(Eq(p, q), Eq(u, v), Eq(bstar, 0), Eq(cstar, 0), sigma.is_positive is True, omega.is_positive is True, re(mu) < 1, re(rho) < 1, Ne(sigma, omega), c1, c2, c3)/arg:Ne(sigma, omega)/arg:sigma {trail}
4

## _check_antecedents#assign:conds~6/item:And(Eq(p, q), Eq(u, v), Eq(bstar, 0), Eq(cstar, 0), sigma.is_positive is True, omega.is_positive is True, re(mu + rho) < 1, Ne(omega, sigma), c1, c2, c3)/arg:Ne(omega, sigma)/arg:omega {trail}
5

## _check_antecedents#assign:conds~7/item:And(p > q, s.is_positive is True, bstar.is_positive is True, cstar >= 0, c1, c2, c3, c5, c10, c13)/arg:c1 {trail}
6

## _check_antecedents#assign:conds~8/item:And(p < q, t.is_positive is True, bstar.is_positive is True, cstar >= 0, c1, c2, c3, c4, c10, c13)/arg:c1 {trail}
7

## _check_antecedents#assign:conds~9/item:And(u > v, m.is_positive is True, cstar.is_positive is True, bstar >= 0, c1, c2, c3, c7, c11, c12)/arg:c1 {trail}
8

## _check_antecedents#assign:conds~10/item:And(u < v, n.is_positive is True, cstar.is_positive is True, bstar >= 0, c1, c2, c3, c6, c11, c12)/arg:c1 {trail}
9

## _check_antecedents#assign:conds~11/item:And(p > q, Eq(u, v), Eq(bstar, 0), cstar >= 0, sigma.is_positive is True, re(rho) < 1, c1, c2, c3, c5, c13)/arg:re(rho) < 1 {trail}
10

## _check_antecedents#assign:conds~12/item:And(p < q, Eq(u, v), Eq(bstar, 0), cstar >= 0, sigma.is_positive is True, re(rho) < 1, c1, c2, c3, c4, c13)/arg:re(rho) < 1 {trail}
11

## _check_antecedents#assign:conds~13/item:And(Eq(p, q), u > v, bstar >= 0, Eq(cstar, 0), omega.is_positive is True, re(mu) < 1, c1, c2, c3, c7, c11)/arg:re(mu) < 1 {trail}
12

## _check_antecedents#assign:conds~14/item:And(Eq(p, q), u < v, bstar >= 0, Eq(cstar, 0), omega.is_positive is True, re(mu) < 1, c1, c2, c3, c6, c11)/arg:re(mu) < 1 {trail}
13

## _check_antecedents#assign:conds~15/item:And(p < q, u > v, bstar >= 0, cstar >= 0, c1, c2, c3, c4, c7, c11, c13)/arg:c1 {trail}
14

## _check_antecedents#assign:conds~16/item:And(p > q, u < v, bstar >= 0, cstar >= 0, c1, c2, c3, c5, c6, c11, c13)/arg:c1 {trail}
15

## _check_antecedents#assign:conds~17/item:And(p > q, u > v, bstar >= 0, cstar >= 0, c1, c2, c3, c5, c7, c8, c11, c13, c14)/arg:c1 {trail}
16

## _check_antecedents#assign:conds~18/item:And(p < q, u < v, bstar >= 0, cstar >= 0, c1, c2, c3, c4, c6, c9, c11, c13, c14)/arg:c1 {trail}
17

## _check_antecedents#assign:conds~19/item:And(Eq(t, 0), s.is_positive is True, bstar.is_positive is True, phi.is_positive is True, c1, c2, c10)/arg:Eq(t, 0)/arg:t {trail}
18

## _check_antecedents#assign:conds~20/item:And(Eq(s, 0), t.is_positive is True, bstar.is_positive is True, phi.is_negative is True, c1, c3, c10)/arg:Eq(s, 0)/arg:s {trail}
19

## _check_antecedents#assign:conds~21/item:And(Eq(n, 0), m.is_positive is True, cstar.is_positive is True, phi.is_negative is True, c1, c2, c12)/arg:Eq(n, 0)/arg:n {trail}
20

## _check_antecedents#assign:conds~22/item:And(Eq(m, 0), n.is_positive is True, cstar.is_positive is True, phi.is_positive is True, c1, c3, c12)/arg:Eq(m, 0)/arg:m {trail}
21

## _check_antecedents#assign:conds~23/item:And(Eq(s*t, 0), bstar.is_positive is True, cstar.is_positive is True, c1, c2, c3, c10, c12)/arg:c1 {trail}
22

## _check_antecedents#assign:conds~24/item:And(Eq(m*n, 0), bstar.is_positive is True, cstar.is_positive is True, c1, c2, c3, c10, c12)/arg:c1 {trail}
23

## _check_antecedents#assign:mt1_exists {lead}
The following case is from [Luke1969]. As far as I can tell, it is *not*
covered by Prudnikov's.
Let G1 and G2 be the two G-functions. Suppose the integral exists from
0 to a > 0 (this is easy the easy part), that G1 is exponential decay at
infinity, and that the mellin transform of G2 exists.
Then the integral exists.

## _check_antecedents#assign:r {lead}
Let's short-circuit if this worked ...
the rest is corner-cases and terrible to read.

## _check_antecedents#assign:conds~29/item:And(m + n > p, Eq(t, 0), Eq(phi, 0), s.is_positive is True, bstar.is_positive is True, cstar.is_negative is True, Abs(unbranched_argument(omega)) < (m + n - p + 1)*pi, c1, c2, c10, c14, c15)/arg:c1 {trail}
24

## _check_antecedents#assign:conds~30/item:And(m + n > q, Eq(s, 0), Eq(phi, 0), t.is_positive is True, bstar.is_positive is True, cstar.is_negative is True, Abs(unbranched_argument(omega)) < (m + n - q + 1)*pi, c1, c3, c10, c14, c15)/arg:c1 {trail}
25

## _check_antecedents#assign:conds~31/item:And(Eq(p, q - 1), Eq(t, 0), Eq(phi, 0), s.is_positive is True, bstar.is_positive is True, cstar >= 0, cstar*pi < Abs(unbranched_argument(omega)), c1, c2, c10, c14, c15)/arg:c1 {trail}
26

## _check_antecedents#assign:conds~32/item:And(Eq(p, q + 1), Eq(s, 0), Eq(phi, 0), t.is_positive is True, bstar.is_positive is True, cstar >= 0, cstar*pi < Abs(unbranched_argument(omega)), c1, c3, c10, c14, c15)/arg:c1 {trail}
27

## _check_antecedents#assign:conds~33/item:And(p < q - 1, Eq(t, 0), Eq(phi, 0), s.is_positive is True, bstar.is_positive is True, cstar >= 0, cstar*pi < Abs(unbranched_argument(omega)), Abs(unbranched_argument(omega)) < (m + n - p + 1)*pi, c1, c2, c10, c14, c15)/arg:c1 {trail}
28

## _check_antecedents#assign:conds~34/item:And( p > q + 1, Eq(s, 0), Eq(phi, 0), t.is_positive is True, bstar.is_positive is True, cstar >= 0, cstar*pi < Abs(unbranched_argument(omega)), Abs(unbranched_argument(omega)) < (m + n - q + 1)*pi, c1, c3, c10, c14, c15)/arg:c1 {trail}
29

## _check_antecedents#assign:conds~35/item:And(Eq(n, 0), Eq(phi, 0), s + t > 0, m.is_positive is True, cstar.is_positive is True, bstar.is_negative is True, Abs(unbranched_argument(sigma)) < (s + t - u + 1)*pi, c1, c2, c12, c14, c15)/arg:c1 {trail}
30

## _check_antecedents#assign:conds~36/item:And(Eq(m, 0), Eq(phi, 0), s + t > v, n.is_positive is True, cstar.is_positive is True, bstar.is_negative is True, Abs(unbranched_argument(sigma)) < (s + t - v + 1)*pi, c1, c3, c12, c14, c15)/arg:c1 {trail}
31

## _check_antecedents#assign:conds~37/item:And(Eq(n, 0), Eq(phi, 0), Eq(u, v - 1), m.is_positive is True, cstar.is_positive is True, bstar >= 0, bstar*pi < Abs(unbranched_argument(sigma)), Abs(unbranched_argument(sigma)) < (bstar + 1)*pi, c1, c2, c12, c14, c15)/arg:c1 {trail}
32

## _check_antecedents#assign:conds~38/item:And(Eq(m, 0), Eq(phi, 0), Eq(u, v + 1), n.is_positive is True, cstar.is_positive is True, bstar >= 0, bstar*pi < Abs(unbranched_argument(sigma)), Abs(unbranched_argument(sigma)) < (bstar + 1)*pi, c1, c3, c12, c14, c15)/arg:c1 {trail}
33

## _check_antecedents#assign:conds~39/item:And( Eq(n, 0), Eq(phi, 0), u < v - 1, m.is_positive is True, cstar.is_positive is True, bstar >= 0, bstar*pi < Abs(unbranched_argument(sigma)), Abs(unbranched_argument(sigma)) < (s + t - u + 1)*pi, c1, c2, c12, c14, c15)/arg:c1 {trail}
34

## _check_antecedents#assign:conds~40/item:And( Eq(m, 0), Eq(phi, 0), u > v + 1, n.is_positive is True, cstar.is_positive is True, bstar >= 0, bstar*pi < Abs(unbranched_argument(sigma)), Abs(unbranched_argument(sigma)) < (s + t - v + 1)*pi, c1, c3, c12, c14, c15)/arg:c1 {trail}
35

## _check_antecedents#return/arg:*conds {post}
NOTE An alternative, but as far as I can tell weaker, set of conditions
     can be found in [L, section 5.6.2].

## _int0oo#assign:eta, _ {lead}
See: [L, section 5.6.2, equation (1)]

## _rewrite_inversion {doc}
 Absorb ``po`` == x**s into g. 

## _check_antecedents_inversion {doc}
 Check antecedents for the laplace inversion integral. 

## _check_antecedents_inversion#if:e < 0/return {lead}
We want to assume that argument gets large as |x| -> oo

## _check_antecedents_inversion.statement {doc}
 Provide a convergence statement for z**a * exp(b*z**c),
             c/f sphinx docs. 

## _check_antecedents_inversion#assign:m, n, p, q {lead}
Notations from [L], section 5.7-10

## _check_antecedents_inversion#if:not (g.delta >= e/2 or (p >= 1 and p >= q)) {lead}
First check if the computation is valid.

## _check_antecedents_inversion#for:a, b in itertools.product(g.an, g.bm) {lead~1}
Now check if the inversion integral exists.

## _check_antecedents_inversion#for:a, b in itertools.product(g.an, g.bm) {lead~2}
Test "condition A"

## _check_antecedents_inversion#if:p >= q {lead}
There are two cases. If p >= q, we can directly use a slater expansion
like [L], 5.2 (11). Note in particular that the asymptotics of such an
expansion even hold when some of the parameters differ by integers, i.e.
the formula itself would not be valid! (b/c G functions are cts. in their
parameters)
When p < q, we need to use the theorems of [L], 5.10.

## _check_antecedents_inversion#assign:conds~1 {lead}
[L], section 5.10

## _check_antecedents_inversion#assign:conds~2 {lead}
Theorem 1 -- p < q from test above

## _check_antecedents_inversion#assign:conds~3 {lead}
Theorem 2, statements (2) and (3)

## _check_antecedents_inversion#assign:conds~4 {lead}
Theorem 2, statement (5)  -- p < q from test above

## _check_antecedents_inversion#assign:conds~5 {lead}
Theorem 3, statements (6) and (7)

## _check_antecedents_inversion#assign:conds~6 {lead}
Theorem 4, statements (10) and (11)  -- p < q from test above

## _check_antecedents_inversion#assign:conds~7 {lead}
Trivial case

## _check_antecedents_inversion#return {lead}
TODO
Theorem 5 is quite general
Theorem 6 contains special cases for q=p+1

## _int_inversion {doc}

    Compute the laplace inversion integral, assuming the formula applies.
    

## _lookup_table {lead}
\###################################################################
Finally, the real meat.
\###################################################################

## _rewrite_single {doc}

    Try to rewrite f as a sum of single G functions of the form
    C*x**s*G(a*x**b), where b is a rational number and C is independent of x.
    We guarantee that result.argument.as_coeff_mul(x) returns (a, (x**b,))
    or (a, ()).
    Returns a list of tuples (C, s, G) and a condition cond.
    Returns None on failure.
    

## _rewrite_single#if:t in _lookup_table/for:formula, terms, cond, hint in l/if:subs/for:fac, g in terms/if:Tuple(*(r1 + (g,))).has(S.Infinity, S.ComplexInfinity, S.NegativeInfinity) {lead}
NOTE these substitutions can in principle introduce oo,
     zoo and other absurdities. It shouldn't matter,
     but better be safe.

## _rewrite_single#if:not recursive {lead}
try recursive mellin transform

## _rewrite_single.my_imt {doc}
 Calling simplify() all the time is slow and not helpful, since
            most of the time it only factors things in a way that has to be
            un-done anyway. But sometimes it can remove apparent poles. 

## _rewrite_single.my_imt#try {lead}
XXX should this be in inverse_mellin_transform?

## _rewrite_single#assign:s/arg:'s' {post}
to avoid infinite recursion, we have to force the two g functions case

## _rewrite_single#if:g is None/assign:a {lead}
We try to find an expression by analytic continuation.
(also if the dummy is already in the expression, there is no point in
 putting in another one)

## _rewrite1 {doc}

    Try to rewrite ``f`` using a (sum of) single G functions with argument a*x**b.
    Return fac, po, g such that f = fac*po*g, fac is independent of ``x``.
    and po = x**s.
    Here g is a result from _rewrite_single.
    Return None on failure.
    

## _rewrite2 {doc}

    Try to rewrite ``f`` as a product of two G functions of arguments a*x**b.
    Return fac, po, g1, g2 such that f = fac*po*g1*g2, where fac is
    independent of x and po is x**s.
    Here g1 and g2 are results of _rewrite_single.
    Returns None on failure.
    

## _meijerint_indefinite_1 {doc}
 Helper that does not attempt any substitution. 

## _meijerint_indefinite_1#if:gs is None/return {lead}
Note: the code that calls us will do expand() and try again

## _meijerint_indefinite_1#for:C, s, g in gl/assign:fac_ {lead}
we do a substitution t=a*x**b, get integrand fac*t**rho*g

## _meijerint_indefinite_1#for:C, s, g in gl/assign:t {lead}
we now use t**rho*G(params, t) = G(params + rho, t)
[L, page 150, equation (4)]
and integral G(params, t) dt = G(1, params+1, 0, t)
  (or a similar expression with 1 and 0 exchanged ... pick the one
   which yields a well-defined function)
[R, section 5]
(Note that this dummy will immediately go away again, so we
 can safely pass S.One for ``expr``.)

## _meijerint_indefinite_1#for:C, s, g in gl/if:b.is_extended_nonnegative and not f.subs(x, 0).has(S.NaN, S.ComplexInfinity) {lead}
The antiderivative is most often expected to be defined
in the neighborhood of  x = 0.

## _meijerint_indefinite_1#for:C, s, g in gl/if:b.is_extended_nonnegative and not f.subs(x, 0).has(S.NaN, S.ComplexInfinity)/assign:place {trail}
Assume we can expand at zero

## _meijerint_indefinite_1#for:C, s, g in gl/assign:res {lead}
now substitute back
Note: we really do want the powers of x to combine.

## meijerint_definite#call:_debug {lead}
This consists of three steps:
1) Change the integration limits to 0, oo
2) Rewrite in terms of G functions
3) Evaluate the integral

There are usually several ways of doing this, and we want to try all.
This function does (1), calls _meijerint_definite_2 for step (2).

## meijerint_definite#assign:d {lead}
Let's use a dummy in case any of the boundaries has x.

## meijerint_definite#if:a is S.NegativeInfinity and b is not S.Infinity/elif:a is S.NegativeInfinity/call:_debug~1 {lead}
Integrating -oo to oo. We need to find a place to split the integral.

## meijerint_definite#if:a is S.NegativeInfinity and b is not S.Infinity/elif:(a, b) == (S.Zero, S.Infinity)/assign:res {lead}
This is a common case - try it directly first.

## _guess_expansion {doc}
 Try to guess sensible rewritings for integrand f(x). 

## _meijerint_definite_2 {doc}

    Try to integrate f dx from zero to infinity.

    The body of this function computes various 'simplifications'
    f1, f2, ... of f (e.g. by calling expand_mul(), trigexpand()
    - see _guess_expansion) and calls _meijerint_definite_3 with each of
    these in succession.
    If _meijerint_definite_3 succeeds with any of the simplified functions,
    returns this result.
    

## _meijerint_definite_2#param:f {post}
This function does preparation for (2), calls
_meijerint_definite_3 for (2) and (3) combined.

## _meijerint_definite_2#assign:dummy {lead}
use a positive dummy - we integrate from 0 to oo
XXX if a nonnegative symbol is used there will be test failures

## _meijerint_definite_3 {doc}

    Try to integrate f dx from zero to infinity.

    This function calls _meijerint_definite_4 to try to compute the
    integral. If this fails, it tries using linearity.
    

## _meijerint_definite_4 {doc}

    Try to integrate f dx from zero to infinity.

    Explanation
    ===========

    This function tries to apply the integration theorems found in literature,
    i.e. it tries to rewrite f as either one or a product of two G-functions.

    The parameter ``only_double`` is used internally in the recursive algorithm
    to disable trying to rewrite f as a single G-function.
    

## _meijerint_definite_4#call:_debug {lead}
This function does (2) and (3)

## _meijerint_definite_4#if:not only_double {lead}
Try single G function.

## _meijerint_definite_4#assign:gs {lead}
Try two G functions.

## meijerint_inversion#assign:t/arg:'t' {trail}
We don't want sqrt(t**2) = abs(t) etc

## meijerint_inversion#assign:shift {lead}
Exponentials correspond to shifts; we filter them out and then
shift the result later.  If we are given an Add this will not
work, but the calling code will take care of that.

## meijerint_inversion#if:x not in f.free_symbols/return {lead}
cond is True or Eq
