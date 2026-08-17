---
style: plain
---

## __all__ {lead}
these are imported with 'from sympy.solvers.diophantine import *

## DiophantineEquationType {doc}

    Internal representation of a particular diophantine equation type.

    Parameters
    ==========

    equation :
        The diophantine equation that is being solved.
    free_symbols : list (optional)
        The symbols being solved for.

    Attributes
    ==========

    total_degree :
        The maximum of the degrees of all terms in the equation
    homogeneous :
        Does the equation contain a term of degree 0
    homogeneous_order :
        Does the equation contain any coefficient that is in the symbols being solved for
    dimension :
        The number of symbols being solved for
    

## DiophantineEquationType.matches {doc}

        Determine whether the given equation can be matched to the particular equation type.
        

## Linear.solve#if:1 in coeff/assign:c {lead}
negate coeff[] because input is of the form: ax + by + c ==  0
                             but is used as: ax + by     == -c

## Linear.solve#for:Ai, Bi in zip(A, B)/for:j, arg in enumerate(Add.make_args(c))/if:arg.is_Integer/assign:k, p {lead}
example: 5 -> k = 5

## Linear.solve#for:Ai, Bi in zip(A, B)/for:j, arg in enumerate(Add.make_args(c))/if:arg.is_Integer/else {trail}
arg is a Mul or Symbol

## Linear.solve#for:Ai, Bi in zip(A, B)/for:j, arg in enumerate(Add.make_args(c))/if:arg.is_Integer/else/assign:k, p {lead}
example: 3*t_1 -> k = 3
example: t_0 -> k = 1

## Linear.solve#for:Ai, Bi in zip(A, B)/for:j, arg in enumerate(Add.make_args(c))/if:p is S.One/else/if:isinstance(sol_x, Add) {lead}
convert a + b*pnew -> a*p + b*pnew

## BinaryQuadratic.solve#assign:result {lead}
(1) Simple-Hyperbolic case: A = C = 0, B != 0
In this case equation can be converted to (Bx + E)(By + D) = DE - BF
We consider two cases; DE - BF = 0 and DE - BF != 0
More details, http://www.alpertron.com.ar/METHODS.HTM#SHyperb

## BinaryQuadratic.solve#if:A == 0 and C == 0 and B != 0/elif:discr == 0 {lead}
(2) Parabolic case: B**2 - 4*A*C = 0
There are two subcases to be considered in this case.
sqrt(c)D - sqrt(a)E = 0 and sqrt(c)D - sqrt(a)E != 0
More Details, http://www.alpertron.com.ar/METHODS.HTM#Parabol

## BinaryQuadratic.solve#if:A == 0 and C == 0 and B != 0/elif:discr == 0/if:A == 0/else/if:not _c/elif:_is_int(c)/for:z0 in range(0, abs(_c))/if:divisible(sqa*g*z0**2 + D*z0 + sqa*F, _c) and divisible(e*sqc*g*z0**2 + E*z0 + e*sqc*F, _c) {lead}
Check if the coefficients of y and x obtained are integers or not

## BinaryQuadratic.solve#if:A == 0 and C == 0 and B != 0/elif:is_square(discr) {lead}
(3) Method used when B**2 - 4*A*C is a square, is described in p. 6 of the below paper
by John P. Robertson.
https://web.archive.org/web/20160323033111/http://www.jpr2718.org/ax2p.pdf

## BinaryQuadratic.solve#if:A == 0 and C == 0 and B != 0/elif:is_square(discr)/if:A != 0/else/assign:s/arg:parameters/item:t {trail}
Interchange x and y

## BinaryQuadratic.solve#if:A == 0 and C == 0 and B != 0/elif:is_square(discr)/if:A != 0/else/while:s/call:result.add/arg:s.pop()[::-1] {trail}
and solution <--------+

## BinaryQuadratic.solve#if:A == 0 and C == 0 and B != 0/else {lead}
(4) B**2 - 4*A*C > 0 and B**2 - 4*A*C not a square or B**2 - 4*A*C < 0

## BinaryQuadratic.solve#if:A == 0 and C == 0 and B != 0/else/if:D < 0/for:x0, y0 in solns_pell {post}
In this case equation can be transformed into a Pell equation

## InhomogeneousTernaryQuadratic {doc}


    Representation of an inhomogeneous ternary quadratic.

    No solver is currently implemented for this equation type.

    

## HomogeneousTernaryQuadraticNormal.solve#if:A < 0 and B < 0 {lead}
If following two conditions are satisfied then there are no solutions

## HomogeneousTernaryQuadraticNormal.solve#if:sign(a) == sign(b) {lead}
Holzer reduction

## HomogeneousTernaryQuadratic.solve#assign:result {lead}
Equations of the form B*x*y + C*z*x + E*y*z = 0 and At least two of the
coefficients A, B, C are non-zero.
There are infinitely many solutions for the equation.
Ex: (0, 0, t), (0, t, 0), (t, 0, 0)
Equation can be re-written as y*(B*x + E*z) = -C*x*z and we can find rather
unobvious solutions. Set y = -C and B*x + E*z = x*z. The latter can be solved by
using methods for binary quadratic diophantine equations. Let's select the
solution which minimizes |x| + |z|

## HomogeneousTernaryQuadratic.solve#if:coeff[x**2] == 0/if:coeff[y**2] == 0 {lead}
If the coefficient of x is zero change the variables

## HomogeneousTernaryQuadratic.solve#if:coeff[x**2] == 0/else/if:coeff[x*y] or coeff[x*z]/assign:A {lead}
Apply the transformation x --> X - (B*y + C*z)/(2*A)

## HomogeneousTernaryQuadratic.solve#if:coeff[x**2] == 0/else/if:coeff[x*y] or coeff[x*z]/elif:coeff[z*y] != 0/if:coeff[y**2] == 0/if:coeff[z**2] == 0/assign:A {lead}
Equations of the form A*x**2 + E*yz = 0.

## HomogeneousTernaryQuadratic.solve#if:coeff[x**2] == 0/else/if:coeff[x*y] or coeff[x*z]/elif:coeff[z*y] != 0/if:coeff[y**2] == 0/if:coeff[z**2] == 0/else/assign:var[0], var[2] {lead}
Ax**2 + E*y*z + F*z**2  = 0

## HomogeneousTernaryQuadratic.solve#if:coeff[x**2] == 0/else/if:coeff[x*y] or coeff[x*z]/elif:coeff[z*y] != 0/if:coeff[y**2] == 0/else/assign:var[0], var[1] {lead}
A*x**2 + D*y**2 + E*y*z + F*z**2 = 0, C may be zero

## HomogeneousTernaryQuadratic.solve#if:coeff[x**2] == 0/else/if:coeff[x*y] or coeff[x*z]/else/assign:x_0, y_0, z_0 {lead}
Ax**2 + D*y**2 + F*z**2 = 0, C may be zero

## InhomogeneousGeneralQuadratic {doc}


    Representation of an inhomogeneous general quadratic.

    No solver is currently implemented for this equation type.

    

## InhomogeneousGeneralQuadratic.matches#if:not self.homogeneous_order/else/if:any(k.is_Mul for k in self.coeff) {lead}
there may be Pow keys like x**2 or Mul keys like x*y

## InhomogeneousGeneralQuadratic.matches#if:not self.homogeneous_order/else/if:any(k.is_Mul for k in self.coeff) {trail}
cross terms

## HomogeneousGeneralQuadratic {doc}


    Representation of a homogeneous general quadratic.

    No solver is currently implemented for this equation type.

    

## HomogeneousGeneralQuadratic.matches#if:not self.homogeneous_order/else/if:any(k.is_Mul for k in self.coeff) {lead}
there may be Pow keys like x**2 or Mul keys like x*y

## HomogeneousGeneralQuadratic.matches#if:not self.homogeneous_order/else/if:any(k.is_Mul for k in self.coeff) {trail}
cross terms

## GeneralPythagorean.matches#return {lead}
all but one has the same sign
e.g. 4*x**2 + y**2 - 4*z**2

## all_diop_classes {lead}
these types are known (but not necessarily handled)
note that order is important here (in the current solver state)

## _rational_pq#return {lead}
return `(numer, denom)` for a/b; sign in numer and gcd removed

## _nint_or_floor#assign:w, r {lead}
return nearest int to p/q; in case of tie return floor(p/q)

## diophantine#assign:do_permute_signs {lead}
permute only sign

## diophantine#assign:do_permute_signs_var {lead}
permute sign and values

## diophantine#assign:permute_few_signs {lead}
permute few signs

## diophantine#try~2/assign:v, c, t {lead}
if we know that factoring should not be attempted, skip
the factoring step

## diophantine#try~2/if:permute {lead}
check for permute sign

## diophantine#try~2/if:permute/if:t in permute_signs_for/elif:t in permute_signs_check/if:len_var == 3 {lead}
if all the variables in eq have even powers
then do_permute_sign = True

## diophantine#try~2/if:permute/if:t in permute_signs_for/elif:t in permute_signs_check/if:len_var == 3/assign:xy_coeff {lead}
here var_mul is like [(x, y), (x, z), (y, z)]

## diophantine#try~2/if:permute/if:t in permute_signs_for/elif:t in permute_signs_check/if:len_var == 3/for:v1_mul_v2 in var1_mul_var2 {lead}
if coeff(y*z), coeff(y*x), coeff(x*z) is not 0 then
`xy_coeff` => True and do_permute_sign => False.
Means no permuted solution.

## diophantine#try~2/if:permute/if:t in permute_signs_for/elif:t in permute_signs_check/if:len_var == 3/for:v1 in var_mul {lead}
here var_mul is like [(x,), (y, )]

## diophantine#try~2/if:permute/if:t in permute_signs_for/elif:t in permute_signs_check/if:len_var == 3/if:not any((xy_coeff, x_coeff))/assign:do_permute_signs {lead}
means only x**2, y**2, z**2, const is present

## diophantine#try~2/if:permute/if:t in permute_signs_for/elif:t in permute_signs_check/if:len_var == 3/elif:len_var == 2/assign:xy_coeff {lead}
here var_mul is like [(x, y)]

## diophantine#try~2/if:permute/if:t in permute_signs_for/elif:t in permute_signs_check/if:len_var == 3/elif:len_var == 2/for:v1 in var_mul {lead}
here var_mul is like [(x,), (y, )]

## diophantine#try~2/if:permute/if:t in permute_signs_for/elif:t in permute_signs_check/if:len_var == 3/elif:len_var == 2/if:not any((xy_coeff, x_coeff))/assign:do_permute_signs {lead}
means only x**2, y**2 and const is present
so we can get more soln by permuting this soln.

## diophantine#try~2/if:permute/if:t in permute_signs_for/elif:t in permute_signs_check/if:len_var == 3/elif:len_var == 2/if:not any((xy_coeff, x_coeff))/elif:not x_coeff/assign:permute_few_signs {lead}
when coeff(x), coeff(y) is not present then signs of
 x, y can be permuted such that their sign are same
as sign of x*y.
e.g 1. (x_val,y_val)=> (x_val,y_val), (-x_val,-y_val)
2. (-x_vall, y_val)=> (-x_val,y_val), (x_val,-y_val)

## diophantine#try~2/if:t == 'general_sum_of_squares'/assign:terms {lead}
trying to factor such expressions will sometimes hang

## diophantine#if:() in sols {lead}
remove null merge results

## diophantine#if:not sols and eq.subs(zip(var, null)).is_zero {lead}
if there is no solution, return trivial solution

## merge_solution {doc}

    This is used to construct the full solution from the solutions of sub
    equations.

    Explanation
    ===========

    For example when solving the equation `(x - y)(x^2 + y^2 - z^2) = 0`,
    solutions for each of the equations `x - y = 0` and `x^2 + y^2 - z^2` are
    found independently. Solutions for `x - y = 0` are `(x, y) = (t, t)`. But
    we should introduce a value for z when we output the solution for the
    original equation. This function converts `(t, t)` into `(t, t, n_{1})`
    where `n_{1}` is an integer parameter.
    

## classify_diop#param:eq {post}
docstring supplied externally

## classify_diop#raise:NotImplementedError {lead}
new diop type instructions
--------------------------
if this error raises and the equation *can* be classified,
 * it should be identified in the if-block above
 * the type should be added to the diop_known
if a solver can be written for it,
 * a dedicated handler should be written (e.g. diop_linear)
 * it should be passed to that handler in diop_solve

## divisible {doc}

    Returns `True` if ``a`` is divisible by ``b`` and `False` otherwise.
    

## is_solution_quad {doc}

    Check whether `(u, v)` is solution to the quadratic binary diophantine
    equation with the variable list ``var`` and coefficient dictionary
    ``coeff``.

    Not intended for use by normal users.
    

## diop_DN#if:D < 0/else {trail}
D > 0

## diop_DN#if:D < 0/else/if:_exact/elif:1 < N**2 < D/return {lead}
It is much faster to call `_special_diop_DN`.

## diop_DN#if:D < 0/else/if:_exact/else/if:N == 0/else/for:f in fs/if:abs(m) != 2/assign:zs {trail}
omit dupl 0

## _special_diop_DN#assign:sqrt_D {lead}
The following assertion was removed for efficiency, with the understanding
    that this method is not called directly. The parent method, `diop_DN`
    is responsible for performing the appropriate checks.

assert (1 < N**2 < D) and (not integer_nthroot(D, 2)[1])

## diop_bf_DN#if:abs(N) == 1/else {trail}
N = 0

## _transformation_to_DN#if:b/assign:coeff {lead}
eq_1 = A*B*X**2 + B*(c*T - A*C**2)*Y**2 + d*T*X + (B*e*T - d*T*C)*Y + f*T*B

## _transformation_to_DN#if:b/else/if:d/assign:coeff {lead}
eq_2 = A*X**2 + c*T*Y**2 + e*T*Y + f*T - A*C**2

## _transformation_to_DN#if:b/else/if:d/else/if:e/assign:coeff {lead}
eq_3 = a*T*X**2 + A*Y**2 + f*T - A*C**2

## _transformation_to_DN#if:b/else/if:d/else/if:e/else/return {lead}
TODO: pre-simplification: Not necessary but may simplify
the equation.

## check_param {doc}

    If there is a number modulo ``a`` such that ``x`` and ``y`` are both
    integers, then return a parametric representation for ``x`` and ``y``
    else return (None, None).

    Here ``x`` and ``y`` are functions of ``t``.
    

## check_param#assign:eq {lead}
clear_coefficients(mx + b, R)[1] -> (R - b)/m

## transformation_to_normal {doc}

    Returns the transformation Matrix that converts a general ternary
    quadratic equation ``eq`` (`ax^2 + by^2 + cz^2 + dxy + eyz + fxz`)
    to a form without cross terms: `ax^2 + by^2 + cz^2 = 0`. This is
    not used in solving ternary quadratics; it is only implemented for
    the sake of completeness.
    

## _transformation_to_normal#assign:_var/arg:var {trail}
copy

## _transformation_to_normal#if:not any(coeff[i**2] for i in var)/assign:a {lead}
https://math.stackexchange.com/questions/448051/transform-quadratic-ternary-form-to-normal-form/448065#448065

## _transformation_to_normal#if:not any(coeff[i**2] for i in var)/if:not a {trail}
b can't be 0 or else there aren't 3 vars

## _transformation_to_normal#if:coeff[x**2] == 0/if:coeff[y**2] == 0 {lead}
If the coefficient of x is zero change the variables

## _transformation_to_normal#if:coeff[x*y] != 0 or coeff[x*z] != 0 {lead}
Apply the transformation x --> X - (B*Y + C*Z)/(2*A)

## _transformation_to_normal#if:coeff[x*y] != 0 or coeff[x*z] != 0/elif:coeff[y*z] != 0/if:coeff[y**2] == 0/if:coeff[z**2] == 0/return {lead}
Equations of the form A*x**2 + E*yz = 0.
Apply transformation y -> Y + Z ans z -> Y - Z

## _transformation_to_normal#if:coeff[x*y] != 0 or coeff[x*z] != 0/elif:coeff[y*z] != 0/if:coeff[y**2] == 0/if:coeff[z**2] == 0/else/assign:_var[0], _var[2] {lead}
Ax**2 + E*y*z + F*z**2  = 0

## _transformation_to_normal#if:coeff[x*y] != 0 or coeff[x*z] != 0/elif:coeff[y*z] != 0/if:coeff[y**2] == 0/else/assign:_var[0], _var[1] {lead}
A*x**2 + D*y**2 + E*y*z + F*z**2 = 0, F may be zero

## _parametrize_ternary_quadratic#assert:1 not in coeff {lead}
called for a*x**2 + b*y**2 + c*z**2 + d*x*y + e*y*z + f*x*z = 0

## _parametrize_ternary_quadratic#assign:v/arg:_var {trail}
copy

## _parametrize_ternary_quadratic#if:solution.count(0) >= 2/return {lead}
if there are 2 zeros the equation reduces
to k*X**2 == 0 where X is x, y, or z so X must
be zero, too. So there is only the trivial
solution.

## reconstruct {doc}

    Reconstruct the `z` value of an equivalent solution of `ax^2 + by^2 + cz^2`
    from the `z` value of a solution of the square-free normal form of the
    equation, `a'*x^2 + b'*y^2 + c'*z^2`, where `a'`, `b'` and `c'` are square
    free and `gcd(a', b', c') == 1`.
    

## ldescent#if:B == -1 {trail}
and A == -1

## gaussian_reduce {doc}

    Returns a reduced solution `(x, z)` to the congruence
    `X^2 - aZ^2 \equiv 0 \ (mod \ b)` so that `x^2 + |a|z^2` is minimal.

    Details
    =======

    Here ``w`` is a solution of the congruence `x^2 \equiv a \ (mod \ b)`

    References
    ==========

    .. [1] Gaussian lattice Reduction [online]. Available:
           http://home.ie.cuhk.edu.hk/~wkshum/wordpress/?p=404
    .. [2] Efficient Solution of Rational Conices, J. E. Cremona and D. Rusin,
           Mathematics of Computation, Volume 00, Number 0.
    

## dot {doc}

    Returns a special dot product of the vectors `u = (u_{1}, u_{2})` and
    `v = (v_{1}, v_{2})` which is defined in order to reduce solution of
    the congruence equation `X^2 - aZ^2 \equiv 0 \ (mod \ b)`.
    

## norm {doc}

    Returns the norm of the vector `u = (u_{1}, u_{2})` under the dot product
    defined by `u \cdot v = (wu_{1} + bu_{2})(w*v_{1} + bv_{2}) + |a|*u_{1}*v_{1}`
    where `u = (u_{1}, u_{2})` and `v = (v_{1}, v_{2})`.
    

## holzer {doc}

    Simplify the solution `(x, y, z)` of the equation
    `ax^2 + by^2 = cz^2` with `a, b, c > 0` and `z^2 \geq \mid ab \mid` to
    a new reduced solution `(x', y', z')` such that `z'^2 \leq \mid ab \mid`.

    The algorithm is an interpretation of Mordell's reduction as described
    on page 8 of Cremona and Rusin's paper [1]_ and the work of Mordell in
    reference [2]_.

    References
    ==========

    .. [1] Efficient Solution of Rational Conices, J. E. Cremona and D. Rusin,
           Mathematics of Computation, Volume 00, Number 0.
    .. [2] Diophantine Equations, L. J. Mordell, page 48.

    

## holzer#while:True/if:t1 + t2 != t3 {lead}
check that it's a solution

## holzer#while:True/if:max(t1, t2, t3) <= small/break {lead}
Holzer condition

## holzer#while:True/if:_even(c)/else/assign:w {trail}
floor

## partition {lead}
\# Functions below this comment can be more suitably grouped under
\# an Additive number theory module rather than the Diophantine
\# equation module.

## prime_as_sum_of_two_squares#return/item:int(a % b)/arg:a % b {trail}
convert from long

## power_representation#if:p == 2/if:feasible is not True {trail}
it's prime and k == 2

## power_representation#if:k == 2 and p > 2/if:be and be[1] % p == 0/return {trail}
Fermat: a**n + b**n = c**n has no solution for n > 2

## pow_rep_recursive#if:n_i <= 0 or k <= 0 {lead}
Invalid arguments

## pow_rep_recursive#if:n_remaining < k {lead}
No solutions may exist

## pow_rep_recursive#if:k == 0 and n_remaining == 0/elif:k == 1/assign:next_term, exact {lead}
next_term^p must equal to n_remaining

## pow_rep_recursive#if:k == 0 and n_remaining == 0/else/if:n_i >= 1 and k > 0 {lead}
TODO: Fall back to diop_DN when k = 2

## _can_do_sum_of_squares {doc}
Return True if n can be written as the sum of k squares,
    False if it cannot, or 1 if ``k == 2`` and ``n`` is prime (in which
    case it *can* be written as a sum of two squares). A False
    is returned only if it cannot be written as ``k``-squares, even
    if 0s are allowed.
    

## _can_do_sum_of_squares#if:k == 2/if:isprime(n)/if:n % 4 == 1/return {trail}
signal that it was prime

## _can_do_sum_of_squares#if:k == 2/if:isprime(n)/else/for:p, m in f.items()/if:(p % 4 == 3) and m % 2 {lead}
we can proceed iff no prime factor in the form 4*k + 3
has an odd multiplicity

## _can_do_sum_of_squares#return {lead}
every number can be written as a sum of 4 squares; for k > 4 partitions
can be 0
