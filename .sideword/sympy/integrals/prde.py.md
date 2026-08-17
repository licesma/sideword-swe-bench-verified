---
style: plain
---

## <module> {doc}

Algorithms for solving Parametric Risch Differential Equations.

The methods used for solving Parametric Risch Differential Equations parallel
those for solving Risch Differential Equations.  See the outline in the
docstring of rde.py for more information.

The Parametric Risch Differential Equation problem is, given f, g1, ..., gm in
K(t), to determine if there exist y in K(t) and c1, ..., cm in Const(K) such
that Dy + f*y == Sum(ci*gi, (i, 1, m)), and to find such y and ci if they exist.

For the algorithms here G is a list of tuples of factions of the terms on the
right hand side of the equation (i.e., gi in k(t)), and Q is a list of terms on
the right hand side of the equation (i.e., qi in k[t]).  See the docstring of
each function for more information.


## prde_normal_denom {doc}

    Parametric Risch Differential Equation - Normal part of the denominator.

    Explanation
    ===========

    Given a derivation D on k[t] and f, g1, ..., gm in k(t) with f weakly
    normalized with respect to t, return the tuple (a, b, G, h) such that
    a, h in k[t], b in k<t>, G = [g1, ..., gm] in k(t)^m, and for any solution
    c1, ..., cm in Const(k) and y in k(t) of Dy + f*y == Sum(ci*gi, (i, 1, m)),
    q == y*h in k<t> satisfies a*Dq + b*q == Sum(ci*Gi, (i, 1, m)).
    

## real_imag {doc}

    Helper function, to get the real and imaginary part of a rational function
    evaluated at sqrt(-1) without actually evaluating it at sqrt(-1).

    Explanation
    ===========

    Separates the even and odd power terms by checking the degree of terms wrt
    mod 4. Returns a tuple (ba[0], ba[1], bd) where ba[0] is real part
    of the numerator ba[1] is the imaginary part and bd is the denominator
    of the rational function.
    

## prde_special_denom {doc}

    Parametric Risch Differential Equation - Special part of the denominator.

    Explanation
    ===========

    Case is one of {'exp', 'tan', 'primitive'} for the hyperexponential,
    hypertangent, and primitive cases, respectively.  For the hyperexponential
    (resp. hypertangent) case, given a derivation D on k[t] and a in k[t],
    b in k<t>, and g1, ..., gm in k(t) with Dt/t in k (resp. Dt/(t**2 + 1) in
    k, sqrt(-1) not in k), a != 0, and gcd(a, t) == 1 (resp.
    gcd(a, t**2 + 1) == 1), return the tuple (A, B, GG, h) such that A, B, h in
    k[t], GG = [gg1, ..., ggm] in k(t)^m, and for any solution c1, ..., cm in
    Const(k) and q in k<t> of a*Dq + b*q == Sum(ci*gi, (i, 1, m)), r == q*h in
    k[t] satisfies A*Dr + B*r == Sum(ci*ggi, (i, 1, m)).

    For case == 'primitive', k<t> == k[t], so it returns (a, b, G, 1) in this
    case.
    

## prde_special_denom#if:case == 'auto' {lead}
TODO: Merge this with the very similar special_denom() in rde.py

## prde_special_denom#if:not nb/if:case == 'exp' {lead}
Possible cancellation.

## prde_special_denom#if:not nb/if:case == 'exp'/with:DecrementLevel(DE) {trail}
We are guaranteed to not have problems,

## prde_special_denom#if:not nb/if:case == 'exp'/assign:dcoeff/arg:Poly(DE.t, DE.t)/arg:DE.t~1 {post}
because case != 'base'.

## prde_special_denom#if:not nb/if:case == 'exp'/elif:case == 'tan'/with:DecrementLevel(DE) {trail}
We are guaranteed to not have problems,

## prde_special_denom#if:not nb/if:case == 'exp'/elif:case == 'tan'/assign:dcoeff/arg:Poly(DE.t**2 + 1, DE.t)/arg:DE.t**2 + 1 {post}
because case != 'base'.

## prde_special_denom#if:not nb/if:case == 'exp'/elif:case == 'tan'/with:DecrementLevel(DE)/if:recognize_log_derivative(Poly(2, DE.t)*betaa, betad, DE)/if:A is not None and B is not None/if:Q == 1 {lead}
TODO: Add test

## prde_special_denom#assign:pn {trail}
This is 1/h

## prde_special_denom#return {lead}
(a*p**N, (b + n*a*Dp/p)*p**N, g1*p**(N - n), ..., gm*p**(N - n), p**-n)

## prde_linear_constraints {doc}

    Parametric Risch Differential Equation - Generate linear constraints on the constants.

    Explanation
    ===========

    Given a derivation D on k[t], a, b, in k[t] with gcd(a, b) == 1, and
    G = [g1, ..., gm] in k(t)^m, return Q = [q1, ..., qm] in k[t]^m and a
    matrix M with entries in k(t) such that for any solution c1, ..., cm in
    Const(k) and p in k[t] of a*Dp + b*p == Sum(ci*gi, (i, 1, m)),
    (c1, ..., cm) is a solution of Mx == 0, and p and the ci satisfy
    a*Dp + b*p == Sum(ci*qi, (i, 1, m)).

    Because M has entries in k(t), and because Matrix does not play well with
    Poly, M will be a Matrix of Basic expressions.
    

## prde_linear_constraints#if:not all(ri.is_zero for _, ri in Q)/else/assign:M/arg:0 {trail}
No constraints, return the empty matrix.

## poly_linear_constraints {doc}

    Given p = [p1, ..., pm] in k[t]^m and d in k[t], return
    q = [q1, ..., qm] in k[t]^m and a matrix M with entries in k such
    that Sum(ci*pi, (i, 1, m)), for c1, ..., cm in k, is divisible
    by d if and only if (c1, ..., cm) is a solution of Mx = 0, in
    which case the quotient is Sum(ci*qi, (i, 1, m)).
    

## poly_linear_constraints#if:not all(ri.is_zero for ri in r)/else/assign:M/arg:0 {trail}
No constraints.

## constant_system {doc}

    Generate a system for the constant solutions.

    Explanation
    ===========

    Given a differential field (K, D) with constant field C = Const(K), a Matrix
    A, and a vector (Matrix) u with coefficients in K, returns the tuple
    (B, v, s), where B is a Matrix with coefficients in C and v is a vector
    (Matrix) such that either v has coefficients in C, in which case s is True
    and the solutions in C of Ax == u are exactly all the solutions of Bx == v,
    or v has a non-constant coefficient, in which case s is False Ax == u has no
    constant solution.

    This algorithm is used both in solving parametric problems and in
    determining if an element a of K is a derivative of an element of K or the
    logarithmic derivative of a K-radical using the structure theorem approach.

    Because Poly does not play well with Matrix yet, this algorithm assumes that
    all matrix entries are Basic expressions.
    

## constant_system#assign:Au, _ {post}
Warning: This will NOT return correct results if cancel() cannot reduce
an identically zero expression to 0.  The danger is that we might
incorrectly prove that an integral is nonelementary (such as
risch_integrate(exp((sin(x)**2 + cos(x)**2 - 1)*x**2), x).
But this is a limitation in computer algebra in general, and implicit
in the correctness of the Risch Algorithm is the computability of the
constant field (actually, this same correctness problem exists in any
algorithm that uses rref()).

We therefore limit ourselves to constant fields that are computable
via the cancel() function, in order to prevent a speed bottleneck from
calling some more complex simplification function (rational function
coefficients will fall into this class).  Furthermore, (I believe) this
problem will only crop up if the integral explicitly contains an
expression in the constant field that is identically zero, but cannot
be reduced to such by cancel().  Therefore, a careful user can avoid this
problem entirely by being careful with the sorts of expressions that
appear in his integrand in the variables other than the integration
variable (the structure theorems should be able to completely decide these
problems in the integration variable).

## constant_system#for:j, i in itertools.product(range(A.cols), range(A.rows))/if:A[i, j].expr.has(*DE.T)/assign:Ri {lead}
This assumes that const(F(t0, ..., tn) == const(K) == F

## constant_system#for:j, i in itertools.product(range(A.cols), range(A.rows))/if:A[i, j].expr.has(*DE.T)/assign:DAij {lead}
Rm+1; m = A.rows

## prde_spde {doc}

    Special Polynomial Differential Equation algorithm: Parametric Version.

    Explanation
    ===========

    Given a derivation D on k[t], an integer n, and a, b, q1, ..., qm in k[t]
    with deg(a) > 0 and gcd(a, b) == 1, return (A, B, Q, R, n1), with
    Qq = [q1, ..., qm] and R = [r1, ..., rm], such that for any solution
    c1, ..., cm in Const(k) and q in k[t] of degree at most n of
    a*Dq + b*q == Sum(ci*gi, (i, 1, m)), p = (q - Sum(ci*ri, (i, 1, m)))/a has
    degree at most n1 and satisfies A*Dp + B*p == Sum(ci*qi, (i, 1, m))
    

## prde_no_cancel_b_large {doc}

    Parametric Poly Risch Differential Equation - No cancellation: deg(b) large enough.

    Explanation
    ===========

    Given a derivation D on k[t], n in ZZ, and b, q1, ..., qm in k[t] with
    b != 0 and either D == d/dt or deg(b) > max(0, deg(D) - 1), returns
    h1, ..., hr in k[t] and a matrix A with coefficients in Const(k) such that
    if c1, ..., cm in Const(k) and q in k[t] satisfy deg(q) <= n and
    Dq + b*q == Sum(ci*qi, (i, 1, m)), then q = Sum(dj*hj, (j, 1, r)), where
    d1, ..., dr in Const(k) and A*Matrix([[c1, ..., cm, d1, ..., dr]]).T == 0.
    

## prde_no_cancel_b_large#for:N, i in itertools.product(range(n, -1, -1), range(m)) {trail}
[n, ..., 0]

## prde_no_cancel_b_small {doc}

    Parametric Poly Risch Differential Equation - No cancellation: deg(b) small enough.

    Explanation
    ===========

    Given a derivation D on k[t], n in ZZ, and b, q1, ..., qm in k[t] with
    deg(b) < deg(D) - 1 and either D == d/dt or deg(D) >= 2, returns
    h1, ..., hr in k[t] and a matrix A with coefficients in Const(k) such that
    if c1, ..., cm in Const(k) and q in k[t] satisfy deg(q) <= n and
    Dq + b*q == Sum(ci*qi, (i, 1, m)) then q = Sum(dj*hj, (j, 1, r)) where
    d1, ..., dr in Const(k) and A*Matrix([[c1, ..., cm, d1, ..., dr]]).T == 0.
    

## prde_no_cancel_b_small#for:N, i in itertools.product(range(n, 0, -1), range(m)) {trail}
[n, ..., 1]

## prde_no_cancel_b_small#assign:t {lead}
else: b is in k, deg(qi) < deg(Dt)

## prde_no_cancel_b_small#if:DE.case != 'base'/with:DecrementLevel(DE)/assign:t0 {trail}
k = k0(t0)

## prde_no_cancel_b_small#if:DE.case != 'base'/with:DecrementLevel(DE)/assign:f, B/arg:ba {post}
f = [f1, ..., fr] in k^r and B is a matrix with
m + r columns and entries in Const(k) = Const(k0)
such that Dy0 + b*y0 = Sum(ci*qi, (i, 1, m)) has
a solution y0 in k with c1, ..., cm in Const(k)
if and only y0 = Sum(dj*fj, (j, 1, r)) where
d1, ..., dr ar in Const(k) and
B*Matrix([c1, ..., cm, d1, ..., dr]) == 0.

## prde_no_cancel_b_small#if:DE.case != 'base'/assign:f {lead}
Transform fractions (fa, fd) in f into constant
polynomials fa/fd in k[t].
(Is there a better way?)

## prde_no_cancel_b_small#if:DE.case != 'base'/assign:B/arg:B.to_Matrix() {post}
Base case. Dy == 0 for all y in k and b == 0.
Dy + b*y = Sum(ci*qi) is solvable if and only if
Sum(ci*qi) == 0 in which case the solutions are
y = d1*f1 for f1 = 1 and any d1 in Const(k) = k.

## prde_no_cancel_b_small#if:DE.case != 'base'/else/assign:f/item:Poly(1, t, field=True)/arg:1 {trail}
r = 1

## prde_no_cancel_b_small#if:DE.case != 'base'/else/assign:B/arg:[[qi.TC() for qi in Q] + [S.Zero]]/item:[qi.TC() for qi in Q] + [S.Zero] {post}
The condition for solvability is
B*Matrix([c1, ..., cm, d1]) == 0
There are no constraints on d1.

## prde_no_cancel_b_small#assign:d {lead}
Coefficients of t^j (j > 0) in Sum(ci*qi) must be zero.

## prde_no_cancel_b_small#if:d > 0/else/assign:A {lead}
No constraints on the hj.

## prde_no_cancel_b_small#assign:r {lead~1}
Solutions of the original equation are
   y = Sum(dj*fj, (j, 1, r) + Sum(ei*hi, (i, 1, m)),
where  ei == ci  (i = 1, ..., m),  when
A*Matrix([c1, ..., cm]) == 0 and
B*Matrix([c1, ..., cm, d1, ..., dr]) == 0

## prde_no_cancel_b_small#assign:r {lead~2}
Build combined constraint matrix with m + r + m columns.

## prde_cancel_liouvillian {doc}

    Pg, 237.
    

## prde_cancel_liouvillian#if:DE.case == 'primitive' {lead}
Why use DecrementLevel? Below line answers that:
Assuming that we can solve such problems over 'k' (not k[t])

## prde_cancel_liouvillian#for:i in range(n, -1, -1)/if:DE.case == 'exp' {trail}
this re-checking can be avoided

## prde_cancel_liouvillian#for:i in range(n, -1, -1)/for:j in range(ri) {lead}
from eq. on top of p.238 (unnumbered)

## prde_cancel_liouvillian#for:i in range(n, -1, -1)/for:j in range(ri)/assign:Fi[j] {lead}
building up Sum(djn*(D(fjn*t^n) - b*fjnt^n))

## prde_cancel_liouvillian#for:i in range(n, -1, -1)/assign:Q {lead}
in the next loop instead of Q it has
to be Q + Fi taking its place

## param_poly_rischDE {doc}
Polynomial solutions of a parametric Risch differential equation.

    Explanation
    ===========

    Given a derivation D in k[t], a, b in k[t] relatively prime, and q
    = [q1, ..., qm] in k[t]^m, return h = [h1, ..., hr] in k[t]^r and
    a matrix A with m + r columns and entries in Const(k) such that
    a*Dp + b*p = Sum(ci*qi, (i, 1, m)) has a solution p of degree <= n
    in k[t] with c1, ..., cm in Const(k) if and only if p = Sum(dj*hj,
    (j, 1, r)) where d1, ..., dr are in Const(k) and (c1, ..., cm,
    d1, ..., dr) is a solution of Ax == 0.
    

## param_poly_rischDE#if:n < 0/if:all(qi.is_zero for qi in q) {lead}
Only the trivial zero solution is possible.
Find relations between the qi.

## param_poly_rischDE#if:n < 0/if:all(qi.is_zero for qi in q)/return/item:zeros(1, m, DE.t)/arg:1 {trail}
No constraints.

## param_poly_rischDE#if:a.is_ground/assign:a {lead}
Normalization: a = 1.

## param_poly_rischDE#if:a.is_ground/if:not b.is_zero and (DE.case == 'base' or b.degree() > max(0, DE.d.degree() - 1))/else/if:DE.case in ('primitive', 'exp') {lead}
Liouvillian cases

## param_poly_rischDE#assign:alpha, beta {lead~1}
else: deg(a) > 0

## param_poly_rischDE#assign:alpha, beta {lead~2}
Iterate SPDE as long as possible cumulating coefficient
and terms for the recovery of original solutions.

## param_poly_rischDE#while:n >= 0 {trail}
and a, b relatively prime

## param_poly_rischDE#while:n >= 0/assign:d {lead}
Solutions p of a*Dp + b*p = Sum(ci*qi) correspond to
solutions alpha*p + Sum(ci*betai) of the initial equation.

## param_poly_rischDE#assign:qq, M {lead}
a*Dp + b*p = Sum(ci*qi) may have a polynomial solution
only if the sum is divisible by d.

## param_poly_rischDE#assign:qq, M/arg:q {post}
qq = [qq1, ..., qqm] where qqi = qi.quo(d).
M is a matrix with m columns an entries in k.
Sum(fi*qi, (i, 1, m)), where f1, ..., fm are elements of k, is
divisible by d if and only if M*Matrix([f1, ..., fm]) == 0,
in which case the quotient is Sum(fi*qqi).

## param_poly_rischDE#assign:A, _/arg:zeros(M.rows, 1, DE.t)/arg:M.rows {post}
A is a matrix with m columns and entries in Const(k).
Sum(ci*qqi) is Sum(ci*qi).quo(d), and the remainder is zero
for c1, ..., cm in Const(k) if and only if
A*Matrix([c1, ...,cm]) == 0.

## param_poly_rischDE#assign:V {post}
V = [v1, ..., vu] where each vj is a column matrix with
entries aj1, ..., ajm in Const(k).
Sum(aji*qi) is divisible by d with exact quotient Sum(aji*qqi).
Sum(ci*qi) is divisible by d if and only if ci = Sum(dj*aji)
(i = 1, ..., m) for some d1, ..., du in Const(k).
In that case, solutions of
    a*Dp + b*p = Sum(ci*qi) = Sum(dj*Sum(aji*qi))
are the same as those of
    (a/d)*Dp + (b/d)*p = Sum(dj*rj)
where rj = Sum(aji*qqi).

## param_poly_rischDE#if:not V {trail}
No non-trivial solution.

## param_poly_rischDE#if:not V/return/item:eye(m, DE.t)/arg:m {trail}
Could return A, but this has

## param_poly_rischDE#if:not V/return/item:eye(m, DE.t)/arg:m {post}
the minimum number of rows.

## param_poly_rischDE#assign:Mqq/arg:[qq]/item:qq {trail}
A single row.

## param_poly_rischDE#assign:r {trail}
[r1, ..., ru]

## param_poly_rischDE#assign:Mbeta {lead}
Solutions of (a/d)*Dp + (b/d)*p = Sum(dj*rj) correspond to
solutions alpha*p + Sum(Sum(dj*aji)*betai) of the initial
equation. These are equal to alpha*p + Sum(dj*fj) where
fj = Sum(aji*betai).

## param_poly_rischDE#assign:f {trail}
[f1, ..., fu]

## param_poly_rischDE#assign:g, B {lead}

Solve the reduced equation recursively.


## param_poly_rischDE#assign:h {lead~1}
g = [g1, ..., gv] in k[t]^v and and B is a matrix with u + v
columns and entries in Const(k) such that
(a/d)*Dp + (b/d)*p = Sum(dj*rj) has a solution p of degree <= n
in k[t] if and only if p = Sum(ek*gk) where e1, ..., ev are in
Const(k) and B*Matrix([d1, ..., du, e1, ..., ev]) == 0.
The solutions of the original equation are then
Sum(dj*fj, (j, 1, u)) + alpha*Sum(ek*gk, (k, 1, v)).

## param_poly_rischDE#assign:h {lead~2}
Collect solution components.

## param_poly_rischDE#assign:A~1 {lead}
Build combined relation matrix.

## param_rischDE {doc}

    Solve a Parametric Risch Differential Equation: Dy + f*y == Sum(ci*Gi, (i, 1, m)).

    Explanation
    ===========

    Given a derivation D in k(t), f in k(t), and G
    = [G1, ..., Gm] in k(t)^m, return h = [h1, ..., hr] in k(t)^r and
    a matrix A with m + r columns and entries in Const(k) such that
    Dy + f*y = Sum(ci*Gi, (i, 1, m)) has a solution y
    in k(t) with c1, ..., cm in Const(k) if and only if y = Sum(dj*hj,
    (j, 1, r)) where d1, ..., dr are in Const(k) and (c1, ..., cm,
    d1, ..., dr) is a solution of Ax == 0.

    Elements of k(t) are tuples (a, d) with a and d in k[t].
    

## param_rischDE#assign:gamma~1 {lead}
Solutions of the weakly normalized equation Dz + f*z = q*Sum(ci*Gi)
correspond to solutions y = z/q of the original equation.

## param_rischDE#assign:gamma~2 {lead}
Solutions q in k<t> of  a*Dq + b*q = Sum(ci*Gi) correspond
to solutions z = q/hn of the weakly normalized equation.

## param_rischDE#assign:gamma~3 {lead}
Solutions p in k[t] of  A*Dp + B*p = Sum(ci*Gi) correspond
to solutions q = p/hs of the previous equation.

## param_rischDE#assign:q, M {lead}
a*Dp + b*p = Sum(ci*gi)  may have a polynomial solution
only if the sum is in k[t].

## param_rischDE#assign:M, _ {lead}
q = [q1, ..., qm] where qi in k[t] is the polynomial component
of the partial fraction expansion of gi.
M is a matrix with m columns and entries in k.
Sum(fi*gi, (i, 1, m)), where f1, ..., fm are elements of k,
is a polynomial if and only if M*Matrix([f1, ..., fm]) == 0,
in which case the sum is equal to Sum(fi*qi).

## param_rischDE#assign:M, _/arg:zeros(M.rows, 1, DE.t)/arg:M.rows {post}
M is a matrix with m columns and entries in Const(k).
Sum(ci*gi) is in k[t] for c1, ..., cm in Const(k)
if and only if M*Matrix([c1, ..., cm]) == 0,
in which case the sum is Sum(ci*qi).

## param_rischDE#assign:V {lead}
\# Reduce number of constants at this point

## param_rischDE#assign:V {post}
V = [v1, ..., vu] where each vj is a column matrix with
entries aj1, ..., ajm in Const(k).
Sum(aji*gi) is in k[t] and equal to Sum(aji*qi) (j = 1, ..., u).
Sum(ci*gi) is in k[t] if and only is ci = Sum(dj*aji)
(i = 1, ..., m) for some d1, ..., du in Const(k).
In that case,
    Sum(ci*gi) = Sum(ci*qi) = Sum(dj*Sum(aji*qi)) = Sum(dj*rj)
where rj = Sum(aji*qi) (j = 1, ..., u) in k[t].

## param_rischDE#if:not V {trail}
No non-trivial solution

## param_rischDE#assign:Mq/arg:[q]/item:q {trail}
A single row.

## param_rischDE#assign:r {trail}
[r1, ..., ru]

## param_rischDE#try {lead}
Solutions of a*Dp + b*p = Sum(dj*rj) correspond to solutions
y = p/gamma of the initial equation with ci = Sum(dj*aji).

## param_rischDE#try/assign:n {lead}
We try n=5. At least for prde_spde, it will always
terminate no matter what n is.

## param_rischDE#try/except:NotImplementedError/assign:n {lead}
A temporary bound is set. Eventually, it will be removed.
the currently added test case takes large time
even with n=5, and much longer with large n's.

## param_rischDE#assign:A~1 {lead~1}
h = [h1, ..., hv] in k[t]^v and and B is a matrix with u + v
columns and entries in Const(k) such that
a*Dp + b*p = Sum(dj*rj) has a solution p of degree <= n
in k[t] if and only if p = Sum(ek*hk) where e1, ..., ev are in
Const(k) and B*Matrix([d1, ..., du, e1, ..., ev]) == 0.
The solutions of the original equation for ci = Sum(dj*aji)
(i = 1, ..., m) are then y = Sum(ek*hk, (k, 1, v))/gamma.

## param_rischDE#assign:A~1 {lead~2}
\# Build combined relation matrix with m + u + v columns.

## param_rischDE#assign:W {lead}
\# Eliminate d1, ..., du.

## param_rischDE#assign:v {lead}
W = [w1, ..., wt] where each wl is a column matrix with
entries blk (k = 1, ..., m + u + v) in Const(k).
The vectors (bl1, ..., blm) generate the space of those
constant families (c1, ..., cm) for which a solution of
the equation Dy + f*y == Sum(ci*Gi) exists. They generate
the space and form a basis except possibly when Dy + f*y == 0
is solvable in k(t}. The corresponding solutions are
y = Sum(blk'*hk, (k, 1, v))/gamma, where k' = k + m + u.

## param_rischDE#assign:elements {trail}
excise dj's.

## param_rischDE#assign:M {lead}
Need to set the shape in case W is empty

## param_rischDE#assign:C {lead}
N = [n1, ..., ns] where the ni in Const(k)^(m + v) are column
vectors generating the space of linear relations between
c1, ..., cm, e1, ..., ev.

## param_rischDE#assign:C/arg:[ni[:] for ni in N] {trail}
rows n1, ..., ns.

## limited_integrate_reduce {doc}

    Simpler version of step 1 & 2 for the limited integration problem.

    Explanation
    ===========

    Given a derivation D on k(t) and f, g1, ..., gn in k(t), return
    (a, b, h, N, g, V) such that a, b, h in k[t], N is a non-negative integer,
    g in k(t), V == [v1, ..., vm] in k(t)^m, and for any solution v in k(t),
    c1, ..., cm in C of f == Dv + Sum(ci*wi, (i, 1, m)), p = v*h is in k<t>, and
    p and the ci satisfy a*Dp + b*p == g + Sum(ci*vi, (i, 1, m)).  Furthermore,
    if S1irr == Sirr, then p is in k[t], and if t is nonlinear or Liouvillian
    over k, then deg(p) <= N.

    So that the special part is always computed, this function calls the more
    general prde_special_denom() automatically if it cannot determine that
    S1irr == Sirr.  Furthermore, it will automatically call bound_degree() when
    t is linear and non-Liouvillian, which for the transcendental case, implies
    that Dt == a*t + b with for some a, b in k*.
    

## limited_integrate_reduce#assign:c/arg:lambda i, j: i.lcm(j) {trail}
lcm(dn, en1, ..., enm)

## limited_integrate_reduce#if:DE.case in ('base', 'primitive', 'exp', 'tan') {lead}
These are the cases where we know that S1irr = Sirr, but there could be
others, and this algorithm will need to be extended to handle them.

## limited_integrate_reduce#if:DE.case in ('base', 'primitive', 'exp', 'tan')/assign:hs/arg:lambda i, j: i.lcm(j) {trail}
lcm(ds, es1, ..., esm)

## limited_integrate_reduce#if:DE.case in ('base', 'primitive', 'exp', 'tan')/assign:N {lead}
So far, all the above are also nonlinear or Liouvillian, but if this
changes, then this will need to be updated to call bound_degree()
as per the docstring of this function (DE.case == 'other_linear').

## limited_integrate_reduce#if:DE.case in ('base', 'primitive', 'exp', 'tan')/else/raise:NotImplementedError {lead}
TODO: implement this

## limited_integrate {doc}

    Solves the limited integration problem:  f = Dv + Sum(ci*wi, (i, 1, n))
    

## limited_integrate#assign:Fa {lead}
interpreting limited integration problem as a
parametric Risch DE problem

## limited_integrate#if:not V/else/assign:c0 {lead}
we can take any vector from V, we take V[0]

## limited_integrate#if:not V/else/assign:v {lead}
v = [-1, c1, ..., cm, d1, ..., dr]

## parametric_log_deriv_heu {doc}

    Parametric logarithmic derivative heuristic.

    Explanation
    ===========

    Given a derivation D on k[t], f in k(t), and a hyperexponential monomial
    theta over k(t), raises either NotImplementedError, in which case the
    heuristic failed, or returns None, in which case it has proven that no
    solution exists, or returns a solution (n, m, v) of the equation
    n*f == Dv/v + m*Dtheta/theta, with v in k(t)* and n, m in ZZ with n != 0.

    If this heuristic fails, the structure theorem approach will need to be
    used.

    The argument w == Dtheta/theta
    

## parametric_log_deriv_heu#assign:c1 {lead}
TODO: finish writing this and write tests

## parametric_log_deriv_heu#if:q.degree(DE.t) > B/if:not s or not s[c1].is_Rational/return {lead}
deg(q) > B, no solution for c.

## parametric_log_deriv_heu#if:q.degree(DE.t) > B/if:Qv is None/return {lead}
(N*f - M*w) is not the logarithmic derivative of a k(t)-radical.

## parametric_log_deriv_heu#if:not z.has(DE.t)/return {lead}
TODO: We treat this as 'no solution', until the structure
theorem version of parametric_log_deriv is implemented.

## parametric_log_deriv_heu#assign:u1, r1/arg:z {trail}
(l*f).div(z)

## parametric_log_deriv_heu#assign:u2, r2/arg:z {trail}
(l*w).div(z)

## parametric_log_deriv_heu#if:not s or not s[c1].is_Rational/return {lead}
deg(q) <= B, no solution for c.

## parametric_log_deriv_heu#if:Qv is None/return {lead}
(N*f - M*w) is not the logarithmic derivative of a k(t)-radical.

## parametric_log_deriv#assign:A {lead~1}
TODO: Write the full algorithm using the structure theorems.

## parametric_log_deriv#assign:A {lead~2}
   try:

## parametric_log_deriv#return {lead}
   except NotImplementedError:

## parametric_log_deriv#assign:A/arg:fa {post}
Heuristic failed, we have to use the full method.
TODO: This could be implemented more efficiently.
It isn't too worrisome, because the heuristic handles most difficult
cases.

## is_deriv_k {doc}

    Checks if Df/f is the derivative of an element of k(t).

    Explanation
    ===========

    a in k(t) is the derivative of an element of k(t) if there exists b in k(t)
    such that a = Db.  Either returns (ans, u), such that Df/f == Du, or None,
    which means that Df/f is not the derivative of an element of k(t).  ans is
    a list of tuples such that Add(*[i*j for i, j in ans]) == u.  This is useful
    for seeing exactly which elements of k(t) produce u.

    This function uses the structure theorem approach, which says that for any
    f in K, Df/f is the derivative of a element of K if and only if there are ri
    in QQ such that::

            ---               ---       Dt
            \    r  * Dt   +  \    r  *   i      Df
            /     i     i     /     i   ---   =  --.
            ---               ---        t        f
         i in L            i in E         i
               K/C(x)            K/C(x)


    Where C = Const(K), L_K/C(x) = { i in {1, ..., n} such that t_i is
    transcendental over C(x)(t_1, ..., t_i-1) and Dt_i = Da_i/a_i, for some a_i
    in C(x)(t_1, ..., t_i-1)* } (i.e., the set of all indices of logarithmic
    monomials of K over C(x)), and E_K/C(x) = { i in {1, ..., n} such that t_i
    is transcendental over C(x)(t_1, ..., t_i-1) and Dt_i/t_i = Da_i, for some
    a_i in C(x)(t_1, ..., t_i-1) } (i.e., the set of all indices of
    hyperexponential monomials of K over C(x)).  If K is an elementary extension
    over C(x), then the cardinality of L_K/C(x) U E_K/C(x) is exactly the
    transcendence degree of K over C(x).  Furthermore, because Const_D(K) ==
    Const_D(C(x)) == C, deg(Dt_i) == 1 when t_i is in E_K/C(x) and
    deg(Dt_i) == 0 when t_i is in L_K/C(x), implying in particular that E_K/C(x)
    and L_K/C(x) are disjoint.

    The sets L_K/C(x) and E_K/C(x) must, by their nature, be computed
    recursively using this same function.  Therefore, it is required to pass
    them as indices to D (or T).  E_args are the arguments of the
    hyperexponentials indexed by E_K (i.e., if i is in E_K, then T[i] ==
    exp(E_args[i])).  This is needed to compute the final answer u such that
    Df/f == Du.

    log(f) will be the same as u up to a additive constant.  This is because
    they will both behave the same as monomials. For example, both log(x) and
    log(2*x) == log(x) + log(2) satisfy Dt == 1/x, because log(2) is constant.
    Therefore, the term const is returned.  const is such that
    log(const) + f == u.  This is calculated by dividing the arguments of one
    logarithm from the other.  Therefore, it is necessary to pass the arguments
    of the logarithmic terms in L_args.

    To handle the case where we are given Df/f, not f, use is_deriv_k_in_field().

    See also
    ========
    is_log_deriv_k_t_radical_in_field, is_log_deriv_k_t_radical

    

## is_deriv_k#assign:dfa, dfd~1 {lead}
Compute Df/f

## is_deriv_k#if:len(DE.exts) != len(DE.D) {lead}
Our assumption here is that each monomial is recursively transcendental

## is_deriv_k#if:len(DE.exts) != len(DE.D)/raise:NotImplementedError {lead}
TODO: What should really be done in this case?

## is_deriv_k#assign:dum {lead}
The expression dfa/dfd might not be polynomial in any of its symbols so we
use a Dummy as the generator for PolyMatrix.

## is_deriv_k#assign:u {trail}
Poly to Expr

## is_deriv_k#if:not A or not all(derivation(i, DE, basic=True).is_zero for i in u)/return {lead~1}
If the elements of u are not all constant
Note: See comment in constant_system

## is_deriv_k#if:not A or not all(derivation(i, DE, basic=True).is_zero for i in u)/return {lead~2}
Also note: derivation(basic=True) calls cancel()

## is_deriv_k#if:not A or not all(derivation(i, DE, basic=True).is_zero for i in u)/else/if:not all(i.is_Rational for i in u)/else/for:i, j in zip(argterms, u)/assign:i, d {lead}
We need to get around things like sqrt(x**2) != x
and also sqrt(x**2 + 2*x + 1) != x + 1
Issue 10798: i need not be a polynomial

## is_log_deriv_k_t_radical {doc}

    Checks if Df is the logarithmic derivative of a k(t)-radical.

    Explanation
    ===========

    b in k(t) can be written as the logarithmic derivative of a k(t) radical if
    there exist n in ZZ and u in k(t) with n, u != 0 such that n*b == Du/u.
    Either returns (ans, u, n, const) or None, which means that Df cannot be
    written as the logarithmic derivative of a k(t)-radical.  ans is a list of
    tuples such that Mul(*[i**j for i, j in ans]) == u.  This is useful for
    seeing exactly what elements of k(t) produce u.

    This function uses the structure theorem approach, which says that for any
    f in K, Df is the logarithmic derivative of a K-radical if and only if there
    are ri in QQ such that::

            ---               ---       Dt
            \    r  * Dt   +  \    r  *   i
            /     i     i     /     i   ---   =  Df.
            ---               ---        t
         i in L            i in E         i
               K/C(x)            K/C(x)


    Where C = Const(K), L_K/C(x) = { i in {1, ..., n} such that t_i is
    transcendental over C(x)(t_1, ..., t_i-1) and Dt_i = Da_i/a_i, for some a_i
    in C(x)(t_1, ..., t_i-1)* } (i.e., the set of all indices of logarithmic
    monomials of K over C(x)), and E_K/C(x) = { i in {1, ..., n} such that t_i
    is transcendental over C(x)(t_1, ..., t_i-1) and Dt_i/t_i = Da_i, for some
    a_i in C(x)(t_1, ..., t_i-1) } (i.e., the set of all indices of
    hyperexponential monomials of K over C(x)).  If K is an elementary extension
    over C(x), then the cardinality of L_K/C(x) U E_K/C(x) is exactly the
    transcendence degree of K over C(x).  Furthermore, because Const_D(K) ==
    Const_D(C(x)) == C, deg(Dt_i) == 1 when t_i is in E_K/C(x) and
    deg(Dt_i) == 0 when t_i is in L_K/C(x), implying in particular that E_K/C(x)
    and L_K/C(x) are disjoint.

    The sets L_K/C(x) and E_K/C(x) must, by their nature, be computed
    recursively using this same function.  Therefore, it is required to pass
    them as indices to D (or T).  L_args are the arguments of the logarithms
    indexed by L_K (i.e., if i is in L_K, then T[i] == log(L_args[i])).  This is
    needed to compute the final answer u such that n*f == Du/u.

    exp(f) will be the same as u up to a multiplicative constant.  This is
    because they will both behave the same as monomials.  For example, both
    exp(x) and exp(x + 1) == E*exp(x) satisfy Dt == t. Therefore, the term const
    is returned.  const is such that exp(const)*f == u.  This is calculated by
    subtracting the arguments of one exponential from the other.  Therefore, it
    is necessary to pass the arguments of the exponential terms in E_args.

    To handle the case where we are given Df, not f, use
    is_log_deriv_k_t_radical_in_field().

    See also
    ========

    is_log_deriv_k_t_radical_in_field, is_deriv_k

    

## is_log_deriv_k_t_radical#if:len(DE.exts) != len(DE.D) {lead}
Our assumption here is that each monomial is recursively transcendental

## is_log_deriv_k_t_radical#if:len(DE.exts) != len(DE.D)/raise:NotImplementedError {lead}
TODO: What should really be done in this case?

## is_log_deriv_k_t_radical#assign:dum {lead}
The expression dfa/dfd might not be polynomial in any of its symbols so we
use a Dummy as the generator for PolyMatrix.

## is_log_deriv_k_t_radical#assign:u {trail}
Poly to Expr

## is_log_deriv_k_t_radical#if:not A or not all(derivation(i, DE, basic=True).is_zero for i in u)/return {lead~1}
If the elements of u are not all constant
Note: See comment in constant_system

## is_log_deriv_k_t_radical#if:not A or not all(derivation(i, DE, basic=True).is_zero for i in u)/return {lead~2}
Also note: derivation(basic=True) calls cancel()

## is_log_deriv_k_t_radical#if:not A or not all(derivation(i, DE, basic=True).is_zero for i in u)/else/if:not all(i.is_Rational for i in u)/raise:NotImplementedError {lead}
TODO: But maybe we can tell if they're not rational, like
log(2)/log(3). Also, there should be an option to continue
anyway, even if the result might potentially be wrong.

## is_log_deriv_k_t_radical#if:not A or not all(derivation(i, DE, basic=True).is_zero for i in u)/else/if:not all(i.is_Rational for i in u)/else/assign:argterms {lead}
exp(f) will be the same as result up to a multiplicative
constant.  We now find the log of that constant.

## is_log_deriv_k_t_radical_in_field {doc}

    Checks if f can be written as the logarithmic derivative of a k(t)-radical.

    Explanation
    ===========

    It differs from is_log_deriv_k_t_radical(fa, fd, DE, Df=False)
    for any given fa, fd, DE in that it finds the solution in the
    given field not in some (possibly unspecified extension) and
    "in_field" with the function name is used to indicate that.

    f in k(t) can be written as the logarithmic derivative of a k(t) radical if
    there exist n in ZZ and u in k(t) with n, u != 0 such that n*f == Du/u.
    Either returns (n, u) or None, which means that f cannot be written as the
    logarithmic derivative of a k(t)-radical.

    case is one of {'primitive', 'exp', 'tan', 'auto'} for the primitive,
    hyperexponential, and hypertangent cases, respectively.  If case is 'auto',
    it will attempt to determine the type of the derivation automatically.

    See also
    ========
    is_log_deriv_k_t_radical, is_deriv_k

    

## is_log_deriv_k_t_radical_in_field#assign:n, s {lead}
f must be simple

## is_log_deriv_k_t_radical_in_field#if:not b/return {lead}
I will have to verify, but I believe that the answer should be
None in this case. This should never happen for the
functions given when solving the parametric logarithmic
derivative problem when integration elementary functions (see
Bronstein's book, page 255), so most likely this indicates a bug.

## is_log_deriv_k_t_radical_in_field#if:not all(len(j) == i.degree() and all(k.is_Rational for k in j) for i, j in roots)/return {lead}
If f is the logarithmic derivative of a k(t)-radical, then all the
roots of the resultant must be rational numbers.

## is_log_deriv_k_t_radical_in_field#assign:respolys, residues {lead}
[(a, i), ...], where i*log(a) is a term in the log-part of the integral
of f

## is_log_deriv_k_t_radical_in_field#assign:residueterms~1 {lead}
Note: this might be empty, but everything below should work find in that
case (it should be the same as if it were [[1, 1]])

## is_log_deriv_k_t_radical_in_field#assign:p~1 {lead}
TODO: finish writing this and write tests

## is_log_deriv_k_t_radical_in_field#if:p is None/return {lead}
f - Dg will be in k[t] if f is the logarithmic derivative of a k(t)-radical

## is_log_deriv_k_t_radical_in_field#if:case == 'exp'/elif:case == 'base'/if:not fd.is_sqf or fa.degree() >= fd.degree() {lead}
TODO: we can use more efficient residue reduction from ratint()

## is_log_deriv_k_t_radical_in_field#if:case == 'exp'/elif:case == 'base'/if:not fd.is_sqf or fa.degree() >= fd.degree()/return {lead}
f is the logarithmic derivative in the base case if and only if
f = fa/fd, fd is square-free, deg(fa) < deg(fd), and
gcd(fa, fd) == 1.  The last condition is handled by cancel() above.

## is_log_deriv_k_t_radical_in_field#if:case == 'exp'/elif:case == 'base'/assign:n {lead}
Note: if residueterms = [], returns (1, 1)
f had better be 0 in that case.

## is_log_deriv_k_t_radical_in_field#if:case == 'exp'/elif:case in ('other_linear', 'other_nonlinear')/raise:ValueError {lead}
XXX: If these are supported by the structure theorems, change to NotImplementedError.

## is_log_deriv_k_t_radical_in_field#if:common_denom != n*m {trail}
Verify exact division
