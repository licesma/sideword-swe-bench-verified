---
style: plain
---

## <module> {doc}

This module implements Holonomic Functions and
various operations on them.


## DifferentialOperatorAlgebra.base {lead}
the base polynomial ring for the algebra

## DifferentialOperatorAlgebra.derivative_operator {lead}
the operator representing differentiation i.e. `Dx`

## DifferentialOperator.__init__ {doc}

        Parameters
        ==========

        list_of_poly:
            List of polynomials belonging to the base ring of the algebra.
        parent:
            Parent algebra of the operator.
        

## DifferentialOperator.parent {lead}
the parent ring for this operator
must be an DifferentialOperatorAlgebra object

## DifferentialOperator.__init__#for:i, j in enumerate(list_of_poly) {lead}
sequence of polynomials in x for each power of Dx
the list should not have trailing zeroes
represents the operator
convert the expressions into ring elements using from_sympy

## DifferentialOperator.order {lead}
highest power of `Dx`

## DifferentialOperator.__mul__ {doc}

        Multiplies two DifferentialOperator and returns another
        DifferentialOperator instance using the commutation rule
        Dx*a = a*Dx + a'
        

## DifferentialOperator.__mul__._mul_dmp_diffop {lead}
multiplies a polynomial `b` with a list of polynomials

## DifferentialOperator.__mul__._mul_Dxi_b {lead}
compute Dx^i * b

## DifferentialOperator.__mul__#for:i in range(1, len(listofself))/assign:listofother {lead}
find Dx^i * b in ith iteration

## DifferentialOperator.__mul__#for:i in range(1, len(listofself))/assign:sol {lead}
solution = solution + listofself[i] * (Dx^i * b)

## DifferentialOperator.__pow__#if:self.listofpoly == self.parent.derivative_operator.listofpoly {lead}
if self is `Dx`

## DifferentialOperator.__pow__#if:self.listofpoly == self.parent.derivative_operator.listofpoly/else {lead}
the general case

## DifferentialOperator.is_singular {doc}

        Checks if the differential equation is singular at x0.
        

## HolonomicFunction.__init__ {doc}


        Parameters
        ==========

        annihilator:
            Annihilator of the Holonomic Function, represented by a
            `DifferentialOperator` object.
        x:
            Variable of the function.
        x0:
            The point at which initial conditions are stored.
            Generally an integer.
        y0:
            The initial condition. The proper format for the initial condition
            is described in class docstring. To make the function unique,
            length of the vector `y0` should be equal to or greater than the
            order of differential equation.
        

## HolonomicFunction.y0 {lead}
initial condition

## HolonomicFunction.x0 {lead}
the point for initial conditions, default is zero.

## HolonomicFunction.annihilator {lead}
differential operator L such that L.f = 0

## HolonomicFunction.unify {doc}

        Unifies the base polynomial ring of a given two Holonomic
        Functions.
        

## HolonomicFunction.is_singularics {doc}

        Returns True if the function have singular initial condition
        in the dictionary format.

        Returns False if the function have ordinary initial condition
        in the list format.

        Returns None for all other cases.
        

## HolonomicFunction._have_init_cond {doc}

        Checks if the function have initial condition.
        

## HolonomicFunction._singularics_to_ord {doc}

        Converts a singular initial condition to ordinary if possible.
        

## HolonomicFunction.__add__#if:self.annihilator.parent.base != other.annihilator.parent.base {lead}
if the ground domains are different

## HolonomicFunction.__add__#for:i in range(dim - deg1) {lead}
constructing annihilators up to order dim

## HolonomicFunction.__add__#assign:r~1 {lead}
constructing the matrix of the ansatz

## HolonomicFunction.__add__#assign:r~2 {lead}
solving the linear system using gauss jordan solver

## HolonomicFunction.__add__#while:sol.is_zero_matrix {lead}
if a solution is not obtained then increasing the order by 1 in each
iteration

## HolonomicFunction.__add__#while:sol.is_zero_matrix/assign:r~2 {lead}
solving the linear system using gauss jordan solver

## HolonomicFunction.__add__#assign:sol~2 {lead}
taking only the coefficients needed to multiply with `self`
can be also be done the other way by taking R.H.S and multiplying with
`other`

## HolonomicFunction.__add__#assign:sol~3 {lead}
annihilator of the solution

## HolonomicFunction.__add__#if:self.is_singularics() == False and other.is_singularics() == False {lead}
both the functions have ordinary initial conditions

## HolonomicFunction.__add__#if:self.is_singularics() == False and other.is_singularics() == False/if:self.x0 == other.x0 {lead}
directly add the corresponding value

## HolonomicFunction.__add__#if:self.is_singularics() == False and other.is_singularics() == False/if:self.x0 == other.x0/assign:y1 {lead}
try to extended the initial conditions
using the annihilator

## HolonomicFunction.__add__#if:self.is_singularics() == False and other.is_singularics() == False/if:self.x0 == other.x0/else/assign:selfat0 {lead}
change the intiial conditions to a same point

## HolonomicFunction.__add__#assign:y1 {lead}
if the functions have singular_ics

## HolonomicFunction.__add__#if:self.is_singularics() == False and other.is_singularics() == True/assign:_y0 {lead}
convert the ordinary initial condition to singular.

## HolonomicFunction.__add__#assign:y0 {lead}
computing singular initial condition for the result
taking union of the series terms of both functions

## HolonomicFunction.__add__#for:i in y1/if:i in y2 {lead}
add corresponding initial terms if the power
on `x` is same

## HolonomicFunction.integrate#assign:D {lead}
to get the annihilator, just multiply by Dx from right

## HolonomicFunction.integrate#if:self.is_singularics() == True {lead}
if the function have initial conditions of the series format

## HolonomicFunction.integrate#if:self.is_singularics() == True/assign:y0 {lead}
computing singular initial condition for the function
produced after integration.

## HolonomicFunction.integrate#if:self.is_singularics() == True/for:i in self.y0/for:j, cj in enumerate(c)/if:cj == 0/elif:i + j + 1 == 0 {lead}
if power on `x` is -1, the integration becomes log(x)
TODO: Implement this case

## HolonomicFunction.integrate#if:not self._have_init_cond() {lead}
if no initial conditions are available for the function

## HolonomicFunction.integrate#if:hasattr(limits, "__iter__") {lead}
definite integral
initial conditions for the answer will be stored at point `a`,
where `a` is the lower limit of the integrand

## HolonomicFunction.integrate#if:x0 != a {lead}
use evalf to get the values at `a`

## HolonomicFunction.integrate#if:b == self.x {lead}
if the upper limit is `x`, the answer will be a function

## HolonomicFunction.integrate#if:b == self.x/elif:S(b).is_Number {lead}
if the upper limits is a Number, a numerical value will be returned

## HolonomicFunction.diff#if:ann.listofpoly[0] == ann.parent.base.zero and ann.order == 1 {lead}
if the function is constant.

## HolonomicFunction.diff#if:ann.listofpoly[0] == ann.parent.base.zero and ann.order == 1/elif:ann.listofpoly[0] == ann.parent.base.zero {lead}
if the coefficient of y in the differential equation is zero.
a shifting is done to compute the answer in this case.

## HolonomicFunction.diff#if:ann.listofpoly[0] == ann.parent.base.zero and ann.order == 1/elif:ann.listofpoly[0] == ann.parent.base.zero/if:self._have_init_cond()/if:self.is_singularics() == False {lead}
if ordinary initial condition

## HolonomicFunction.diff#if:ann.listofpoly[0] == ann.parent.base.zero and ann.order == 1/elif:ann.listofpoly[0] == ann.parent.base.zero/if:self._have_init_cond()/return {lead}
TODO: support for singular initial condition

## HolonomicFunction.diff#assign:R {lead}
the general algorithm

## HolonomicFunction.diff#assign:rhs {lead}
-y = a1*y'/a0 + a2*y''/a0 ... + an*y^n/a0

## HolonomicFunction.diff#assign:sol~1 {lead}
differentiate both lhs and rhs

## HolonomicFunction.diff#assign:sol~2 {lead}
add the term y' in lhs to rhs

## HolonomicFunction.__mul__#assign:self_red {lead}
will be used to reduce the degree

## HolonomicFunction.__mul__#assign:coeff_mul {lead}
coeff_mull[i][j] is the coefficient of Dx^i(f).Dx^j(g)

## HolonomicFunction.__mul__#assign:lin_sys_elements {lead}
making the ansatz

## HolonomicFunction.__mul__#while:sol.is_zero_matrix {lead}
until a non trivial solution is found

## HolonomicFunction.__mul__#while:sol.is_zero_matrix/for:i in range(a - 1, -1, -1) {lead}
updating the coefficients Dx^i(f).Dx^j(g) for next degree

## HolonomicFunction.__mul__#while:sol.is_zero_matrix/for:i in range(a + 1) {lead}
reduce the terms to lower power using annihilators of f, g

## HolonomicFunction.__mul__#while:sol.is_zero_matrix/for:j in range(b) {lead}
not d2 + 1, as that is already covered in previous loop

## HolonomicFunction.__mul__#if:self.is_singularics() == False and other.is_singularics() == False/if:self.x0 == other.x0 {lead}
if both the conditions are at same point

## HolonomicFunction.__mul__#if:self.is_singularics() == False and other.is_singularics() == False/if:self.x0 == other.x0/assign:y0_self {lead}
try to find more initial conditions

## HolonomicFunction.__mul__#if:self.is_singularics() == False and other.is_singularics() == False/if:self.x0 == other.x0/assign:y0 {lead}
h(x0) = f(x0) * g(x0)

## HolonomicFunction.__mul__#if:self.is_singularics() == False and other.is_singularics() == False/if:self.x0 == other.x0/for:i in range(1, min(len(y0_self), len(y0_other))) {lead}
coefficient of Dx^j(f)*Dx^i(g) in Dx^i(fg)

## HolonomicFunction.__mul__#if:self.is_singularics() == False and other.is_singularics() == False/if:self.x0 == other.x0/else {lead}
if the points are different, consider one

## HolonomicFunction.__mul__#assign:y1 {lead}
if the functions have singular_ics

## HolonomicFunction.__mul__#for:i in y1 {lead}
multiply every possible pair of the series terms

## HolonomicFunction.degree {doc}

        Returns the highest power of `x` in the annihilator.
        

## HolonomicFunction.composition#assign:coeffs {trail}
coeffs[i] == coeff of (D^i f)(a) in D^k (f(a))

## HolonomicFunction.composition#while:True/call:system.append {lead}
check for linear relations

## HolonomicFunction.composition#if:args {lead}
if initial conditions are given for the resulting function

## HolonomicFunction.to_sequence#if:self.annihilator.is_singular(self.x0) {lead}
check whether a power series exists if the point is singular

## HolonomicFunction.to_sequence#for:i, j in enumerate(self.annihilator.listofpoly) {lead}
substituting each term of the form `x^k Dx^j` in the
annihilator, according to the formula below:
x^k Dx^j = Sum(rf(n + 1 - k, j) * a(n + j - k) * x^n, (n, k, oo))
for explanation see [2].

## HolonomicFunction.to_sequence#assign:smallest_n {lead}
the recurrence relation holds for all values of
n greater than smallest_n, i.e. n >= smallest_n

## HolonomicFunction.to_sequence#for:j in range(lower, upper + 1) {lead}
an appropriate shift of the recurrence

## HolonomicFunction.to_sequence#assign:sol~2 {lead}
the recurrence relation

## HolonomicFunction.to_sequence#assign:order~1 {lead}
computing the initial conditions for recurrence

## HolonomicFunction.to_sequence#for:i, j in enumerate(y0) {lead}
u(n) = y^n(0)/factorial(n)

## HolonomicFunction.to_sequence#if:len(u0) < order {lead}
if sufficient conditions can't be computed then
try to use the series method i.e.
equate the coefficients of x^k in the equation formed by
substituting the series in differential equation, to zero.

## HolonomicFunction.to_sequence#if:len(u0) < order/assign:soleqs {lead}
solve the system of equations formed

## HolonomicFunction._frobenius#assign:indicialroots {lead}
compute the roots of indicial equation

## HolonomicFunction._frobenius#call:compl.sort~1 {lead}
sort the roots for a fixed ordering of solution

## HolonomicFunction._frobenius#assign:grp {lead}
grouping the roots, roots differ by an integer are put in the same group.

## HolonomicFunction._frobenius#assign:independent {lead}
True if none of the roots differ by an integer i.e.
each element in group have only one member

## HolonomicFunction._frobenius#if:self.is_singularics() == True {lead}
if initial conditions are provided
then use them.

## HolonomicFunction._frobenius#for:p in rootstoconsider/assign:sol~2 {lead}
the recurrence relation

## HolonomicFunction._frobenius#for:p in rootstoconsider/assign:order~1 {lead}
computing the initial conditions for recurrence

## HolonomicFunction._frobenius#for:p in rootstoconsider/if:self.is_singularics() == True/elif:self.is_singularics() == False and p >= 0 and int(p) == p and len(rootstoconsider) == 1/if:len(y0) > int(p) {lead}
u(n) = y^n(0)/factorial(n)

## HolonomicFunction._frobenius#for:p in rootstoconsider/if:len(u0) < order/assign:soleqs {lead}
solve the system of equations formed

## HolonomicFunction.series#if:l + 1 >= n/else/for:i in range(l + 1 - k, n - k) {lead}
use the initial conditions to find the next term

## HolonomicFunction._indicial {doc}

        Computes roots of the Indicial equation.
        

## HolonomicFunction.evalf#if:not hasattr(points, "__iter__") {lead}
if a point `b` is given instead of a mesh

## HolonomicFunction.change_x {doc}

        Changes only the variable of Holonomic Function, for internal
        purposes. For composition use HolonomicFunction.composition()
        

## HolonomicFunction.shift_x {doc}

        Substitute `x + a` for `x`.
        

## HolonomicFunction.to_hyper#assign:m {lead}
order of the recurrence relation

## HolonomicFunction.to_hyper#if:m == 0 {lead}
when no recurrence exists, and the power series have finite terms

## HolonomicFunction.to_hyper#assign:is_hyper {lead}
check if the recurrence represents a hypergeometric series

## HolonomicFunction.to_hyper#if:isinstance(a.rep[0], (PolyElement, FracElement)) {lead}
the constant multiple of argument of hypergeometric function

## HolonomicFunction.to_hyper#if:as_list~1 {lead}
iterate through the initial conditions to find
the hypergeometric representation of the given
function.
The answer will be a linear combination
of different hypergeometric series which satisfies
the recurrence.

## HolonomicFunction.to_hyper#for:i in range(smallest_n + m)/if:i < smallest_n {lead}
if the recurrence relation doesn't hold for `n = i`,
then a Hypergeometric representation doesn't exist.
add the algebraic term a * x**i to the solution,
where a is u0[i]

## HolonomicFunction.to_hyper#for:i in range(smallest_n + m)/if:S(u0[i]) == 0 {lead}
if the coefficient u0[i] is zero, then the
independent hypergeomtric series starting with
x**i is not a part of the answer.

## HolonomicFunction.to_hyper#for:i in range(smallest_n + m)/for:k in ordered(arg1.keys()) {lead}
substitute m * n + i for n

## HolonomicFunction.to_hyper#for:i in range(smallest_n + m)/if:1 in bq {lead}
convention of (k + 1) in the denominator

## HolonomicFunction.to_meijerg#assign:rep {lead}
convert to hypergeometric first

## from_hyper#assign:xDx {lead}
generalized hypergeometric differential equation

## from_hyper#for:ai in a {trail}
XXX gives sympify error if Mul is used with list of all factors

## from_hyper#assign:r2 {lead}
r2 = Mul(*([Dx] + [xDx_1 + bi for bi in b]))  # XXX gives sympify error

## from_hyper._find_conditions#for:i in range(order)/if:val.is_finite is False or isinstance(val, NaN) {lead}
return None if it is Infinite or NaN

## from_hyper#if:not isinstance(simp, hyper) {lead}
if the function is known symbolically

## from_hyper#if:not isinstance(simp, hyper)/while:not y0/assign:x0 {lead}
if values don't exist at 0, then try to find initial
conditions at 1. If it doesn't exist at 1 too then
try 2 and so on.

## from_hyper#if:isinstance(simp, hyper)/assign:y0 {lead}
use evalf if the function can't be simplified

## from_meijerg#assign:xDx {lead}
compute the differential equation satisfied by the
Meijer G-function.

## from_meijerg#for:ai in a {trail}
XXX gives sympify error if args given in list

## from_meijerg#assign:r2 {lead}
r2 = Mul(*[xDx - bi for bi in b])  # gives sympify error

## from_meijerg#if:not isinstance(simp, meijerg) {lead}
computing initial conditions

## expr_to_holonomic#assign:solpoly {lead}
try to convert if the function is polynomial or rational

## expr_to_holonomic#global:_lookup_table {lead}
create the lookup table

## expr_to_holonomic#if:func.is_Function {lead}
use the table directly to convert to Holonomic

## expr_to_holonomic#assign:args {lead}
iterate through the expression recursively

## _normalize {lead}
\# Some helper functions ##

## _normalize {doc}

    Normalize a given annihilator
    

## _normalize#for:i, j in enumerate(list_of) {lead}
convert polynomials to the elements of associated
fraction field

## _normalize#for:i, j in enumerate(list_of)/call:num.append {lead}
corresponding numerators of the sequence of polynomials

## _normalize#for:i, j in enumerate(list_of)/call:denom.append {lead}
corresponding denominators

## _normalize#for:i in denom {lead}
lcm of denominators in the coefficients

## _normalize#for:i, j in enumerate(list_of_coeff)~1 {lead}
multiply the coefficients with lcm

## _normalize#for:i in num {lead}
gcd of numerators in the coefficients

## _normalize#for:i, j in enumerate(list_of_coeff)~2 {lead}
divide all the coefficients by the gcd

## _derivate_diff_eq {doc}

    Let a differential equation a0(x)y(x) + a1(x)y'(x) + ... = 0
    where a0, a1,... are polynomials or rational functions. The function
    returns b0, b1, b2... such that the differential equation
    b0(x)y(x) + b1(x)y'(x) +... = 0 is formed after differentiating the
    former equation.
    

## _hyper_to_meijerg {doc}

    Converts a `hyper` to meijerg.
    

## _hyper_to_meijerg#assign:an {lead}
parameters of the `meijerg` function.

## _add_lists {doc}
Takes polynomial sequences of two annihilators a and b and returns
    the list of polynomials of sum of a and b.
    

## _extend_y0 {doc}

    Tries to find more initial conditions by substituting the initial
    value point in the differential equation.
    

## DMFdiff#if:not isinstance(frac, DMF) {lead}
differentiate a DMF object represented as p/q

## DMFsubs#if:not isinstance(frac, DMF) {lead}
substitute the point x0 in DMF object of the form p/q

## _convert_poly_rat_alg {doc}

    Converts polynomials, rationals and algebraic functions to holonomic.
    

## _convert_poly_rat_alg#if:not func.has(x) {lead}
if the function is constant

## _convert_poly_rat_alg#if:ispoly/assign:sol~1 {lead}
differential equation satisfied by polynomial

## _convert_poly_rat_alg#if:ispoly/if:y0 is None and x0 == 0 and is_singular {lead}
try to compute the conditions for singular points

## _convert_poly_rat_alg#if:ispoly/elif:israt/assign:sol~1 {lead}
differential equation satisfied by rational

## _convert_poly_rat_alg#if:ispoly/elif:is_alg/if:y0 is None and x0 == 0 and is_singular and (lenics is None or lenics <= 1) {lead}
try to compute the conditions for singular points

## _convert_meijerint#assign:fac_list {lead}
lists for sum of meijerg functions

## _convert_meijerint._shift {lead}
finds meijerg representation of x**s * meijerg(a1 ... ap, b1 ... bq, z)

## _convert_meijerint#for:i in range(1, len(G_list)) {lead}
add all the meijerg functions after converting to holonomic

## _create_table {doc}

    Creates the look-up table. For a similar implementation
    see meijerint._create_lookup_table.
    

## _create_table.add {doc}

        Adds a formula in the dictionary
        

## _create_table#call:add~1 {lead}
add some basic functions
