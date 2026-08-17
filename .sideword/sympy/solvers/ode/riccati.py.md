---
style: plain
---

## <module> {doc}

This module contains :py:meth:`~sympy.solvers.ode.riccati.solve_riccati`,
a function which gives all rational particular solutions to first order
Riccati ODEs. A general first order Riccati ODE is given by -

.. math:: y' = b_0(x) + b_1(x)w + b_2(x)w^2

where `b_0, b_1` and `b_2` can be arbitrary rational functions of `x`
with `b_2 \ne 0`. When `b_2 = 0`, the equation is not a Riccati ODE
anymore and becomes a Linear ODE. Similarly, when `b_0 = 0`, the equation
is a Bernoulli ODE. The algorithm presented below can find rational
solution(s) to all ODEs with `b_2 \ne 0` that have a rational solution,
or prove that no rational solution exists for the equation.

Background
==========

A Riccati equation can be transformed to its normal form

.. math:: y' + y^2 = a(x)

using the transformation

.. math:: y = -b_2(x) - \frac{b'_2(x)}{2 b_2(x)} - \frac{b_1(x)}{2}

where `a(x)` is given by

.. math:: a(x) = \frac{1}{4}\left(\frac{b_2'}{b_2} + b_1\right)^2 - \frac{1}{2}\left(\frac{b_2'}{b_2} + b_1\right)' - b_0 b_2

Thus, we can develop an algorithm to solve for the Riccati equation
in its normal form, which would in turn give us the solution for
the original Riccati equation.

Algorithm
=========

The algorithm implemented here is presented in the Ph.D thesis
"Rational and Algebraic Solutions of First-Order Algebraic ODEs"
by N. Thieu Vo. The entire thesis can be found here -
https://www3.risc.jku.at/publications/download/risc_5387/PhDThesisThieu.pdf

We have only implemented the Rational Riccati solver (Algorithm 11,
Pg 78-82 in Thesis). Before we proceed towards the implementation
of the algorithm, a few definitions to understand are -

1. Valuation of a Rational Function at `\infty`:
    The valuation of a rational function `p(x)` at `\infty` is equal
    to the difference between the degree of the denominator and the
    numerator of `p(x)`.

    NOTE: A general definition of valuation of a rational function
    at any value of `x` can be found in Pg 63 of the thesis, but
    is not of any interest for this algorithm.

2. Zeros and Poles of a Rational Function:
    Let `a(x) = \frac{S(x)}{T(x)}, T \ne 0` be a rational function
    of `x`. Then -

    a. The Zeros of `a(x)` are the roots of `S(x)`.
    b. The Poles of `a(x)` are the roots of `T(x)`. However, `\infty`
    can also be a pole of a(x). We say that `a(x)` has a pole at
    `\infty` if `a(\frac{1}{x})` has a pole at 0.

Every pole is associated with an order that is equal to the multiplicity
of its appearence as a root of `T(x)`. A pole is called a simple pole if
it has an order 1. Similarly, a pole is called a multiple pole if it has
an order `\ge` 2.

Necessary Conditions
====================

For a Riccati equation in its normal form,

.. math:: y' + y^2 = a(x)

we can define

a. A pole is called a movable pole if it is a pole of `y(x)` and is not
a pole of `a(x)`.
b. Similarly, a pole is called a non-movable pole if it is a pole of both
`y(x)` and `a(x)`.

Then, the algorithm states that a rational solution exists only if -

a. Every pole of `a(x)` must be either a simple pole or a multiple pole
of even order.
b. The valuation of `a(x)` at `\infty` must be even or be `\ge` 2.

This algorithm finds all possible rational solutions for the Riccati ODE.
If no rational solutions are found, it means that no rational solutions
exist.

The algorithm works for Riccati ODEs where the coefficients are rational
functions in the independent variable `x` with rational number coefficients
i.e. in `Q(x)`. The coefficients in the rational function cannot be floats,
irrational numbers, symbols or any other kind of expression. The reasons
for this are -

1. When using symbols, different symbols could take the same value and this
would affect the multiplicity of poles if symbols are present here.

2. An integer degree bound is required to calculate a polynomial solution
to an auxiliary differential equation, which in turn gives the particular
solution for the original ODE. If symbols/floats/irrational numbers are
present, we cannot determine if the expression for the degree bound is an
integer or not.

Solution
========

With these definitions, we can state a general form for the solution of
the equation. `y(x)` must have the form -

.. math:: y(x) = \sum_{i=1}^{n} \sum_{j=1}^{r_i} \frac{c_{ij}}{(x - x_i)^j} + \sum_{i=1}^{m} \frac{1}{x - \chi_i} + \sum_{i=0}^{N} d_i x^i

where `x_1, x_2, \dots, x_n` are non-movable poles of `a(x)`,
`\chi_1, \chi_2, \dots, \chi_m` are movable poles of `a(x)`, and the values
of `N, n, r_1, r_2, \dots, r_n` can be determined from `a(x)`. The
coefficient vectors `(d_0, d_1, \dots, d_N)` and `(c_{i1}, c_{i2}, \dots, c_{i r_i})`
can be determined from `a(x)`. We will have 2 choices each of these vectors
and part of the procedure is figuring out which of the 2 should be used
to get the solution correctly.

Implementation
==============

In this implementatin, we use ``Poly`` to represent a rational function
rather than using ``Expr`` since ``Poly`` is much faster. Since we cannot
represent rational functions directly using ``Poly``, we instead represent
a rational function with 2 ``Poly`` objects - one for its numerator and
the other for its denominator.

The code is written to match the steps given in the thesis (Pg 82)

Step 0 : Match the equation -
Find `b_0, b_1` and `b_2`. If `b_2 = 0` or no such functions exist, raise
an error

Step 1 : Transform the equation to its normal form as explained in the
theory section.

Step 2 : Initialize an empty set of solutions, ``sol``.

Step 3 : If `a(x) = 0`, append `\frac{1}/{(x - C1)}` to ``sol``.

Step 4 : If `a(x)` is a rational non-zero number, append `\pm \sqrt{a}`
to ``sol``.

Step 5 : Find the poles and their multiplicities of `a(x)`. Let
the number of poles be `n`. Also find the valuation of `a(x)` at
`\infty` using ``val_at_inf``.

NOTE: Although the algorithm considers `\infty` as a pole, it is
not mentioned if it a part of the set of finite poles. `\infty`
is NOT a part of the set of finite poles. If a pole exists at
`\infty`, we use its multiplicty to find the laurent series of
`a(x)` about `\infty`.

Step 6 : Find `n` c-vectors (one for each pole) and 1 d-vector using
``construct_c`` and ``construct_d``. Now, determine all the ``2**(n + 1)``
combinations of choosing between 2 choices for each of the `n` c-vectors
and 1 d-vector.

NOTE: The equation for `d_{-1}` in Case 4 (Pg 80) has a printinig
mistake. The term `- d_N` must be replaced with `-N d_N`. The same
has been explained in the code as well.

For each of these above combinations, do

Step 8 : Compute `m` in ``compute_m_ybar``. `m` is the degree bound of
the polynomial solution we must find for the auxiliary equation.

Step 9 : In ``compute_m_ybar``, compute ybar as well where ``ybar`` is
one part of y(x) -

.. math:: \overline{y}(x) = \sum_{i=1}^{n} \sum_{j=1}^{r_i} \frac{c_{ij}}{(x - x_i)^j} + \sum_{i=0}^{N} d_i x^i

Step 10 : If `m` is a non-negative integer -

Step 11: Find a polynomial solution of degree `m` for the auxiliary equation.

There are 2 cases possible -

    a. `m` is a non-negative integer: We can solve for the coefficients
    in `p(x)` using Undetermined Coefficients.

    b. `m` is not a non-negative integer: In this case, we cannot find
    a polynomial solution to the auxiliary equation, and hence, we ignore
    this value of `m`.

Step 12 : For each `p(x)` that exists, append `ybar + \frac{p'(x)}{p(x)}`
to ``sol``.

Step 13 : For each solution in ``sol``, apply an inverse transformation,
so that the solutions of the original equation are found using the
solutions of the equation in its normal form.


## riccati_normal {doc}

    Given a solution `w(x)` to the equation

    .. math:: w'(x) = b_0(x) + b_1(x)*w(x) + b_2(x)*w(x)^2

    and rational function coefficients `b_1(x)` and
    `b_2(x)`, this function transforms the solution to
    give a solution `y(x)` for its corresponding normal
    Riccati ODE

    .. math:: y'(x) + y(x)^2 = a(x)

    using the transformation

    .. math:: y(x) = -b_2(x)*w(x) - b'_2(x)/(2*b_2(x)) - b_1(x)/2
    

## riccati_inverse_normal {doc}

    Inverse transforming the solution to the normal
    Riccati ODE to get the solution to the Riccati ODE.
    

## riccati_inverse_normal#if:bp is None {lead}
bp is the expression which is independent of the solution
and hence, it need not be computed again

## riccati_inverse_normal#return {lead}
w(x) = -y(x)/b2(x) - b2'(x)/(2*b2(x)^2) - b1(x)/(2*b2(x))

## riccati_reduced {doc}

    Convert a Riccati ODE into its corresponding
    normal Riccati ODE.
    

## riccati_reduced#if:not match {lead}
If equation is not a Riccati ODE, exit

## riccati_reduced#assign:b0, b1, b2 {lead}
Using the rational functions, find the expression for a(x)

## riccati_reduced#return {lead}
Normal form of Riccati ODE is f'(x) + f(x)^2 = a(x)

## linsolve_dict {doc}

    Get the output of linsolve as a dict
    

## linsolve_dict#assign:sol {lead}
Convert tuple type return value of linsolve
to a dictionary for ease of use

## match_riccati {doc}

    A function that matches and returns the coefficients
    if an equation is a Riccati ODE

    Parameters
    ==========

    eq: Equation to be matched
    f: Dependent variable
    x: Independent variable

    Returns
    =======

    match: True if equation is a Riccati ODE, False otherwise
    funcs: [b0, b1, b2] if match is True, [] otherwise. Here,
    b0, b1 and b2 are rational functions which match the equation.
    

## match_riccati#if:isinstance(eq, Eq) {lead}
Group terms based on f(x)

## match_riccati#if:cf != 0 and isinstance(eq, Add) {lead}
There must be an f(x).diff(x) term.
eq must be an Add object since we are using the expanded
equation and it must have atleast 2 terms (b2 != 0)

## match_riccati#if:cf != 0 and isinstance(eq, Add)/assign:eq {lead}
Divide all coefficients by the coefficient of f(x).diff(x)
and add the terms again to get the same equation

## match_riccati#if:cf != 0 and isinstance(eq, Add)/assign:b1 {lead}
Match the equation with the pattern

## match_riccati#if:cf != 0 and isinstance(eq, Add)/if:any(len(x.atoms(Symbol)) > 1 or len(x.atoms(Float)) for x in funcs) {lead}
Check if coefficients are not symbols and floats

## match_riccati#if:cf != 0 and isinstance(eq, Add)/if:len(b0.atoms(f)) or not all((b2 != 0, b0.is_rational_function(x), b1.is_rational_function(x), b2.is_rational_function(x))) {lead}
If b_0(x) contains f(x), it is not a Riccati ODE

## val_at_inf#return {lead}
Valuation of a rational function at oo = deg(denom) - deg(numer)

## check_necessary_conds {doc}

    The necessary conditions for a rational solution
    to exist are as follows -

    i) Every pole of a(x) must be either a simple pole
    or a multiple pole of even order.

    ii) The valuation of a(x) at infinity must be even
    or be greater than or equal to 2.

    Here, a simple pole is a pole with multiplicity 1
    and a multiple pole is a pole with multiplicity
    greater than 1.
    

## inverse_transform_poly {doc}

    A function to make the substitution
    x -> 1/x in a rational function that
    is represented using Poly objects for
    numerator and denominator.
    

## inverse_transform_poly#assign:one {lead}
Declare for reuse

## inverse_transform_poly#assign:pwr {lead}
Check if degree of numerator is same as denominator

## inverse_transform_poly#if:pwr >= 0/if:num.expr != 0 {lead}
Denominator has greater degree. Substituting x with
1/x would make the extra power go to the numerator

## inverse_transform_poly#if:pwr >= 0/else/assign:num {lead}
Numerator has greater degree. Substituting x with
1/x would make the extra power go to the denominator

## limit_at_inf {doc}

    Find the limit of a rational function
    at oo
    

## limit_at_inf#assign:pwr {lead}
pwr = degree(num) - degree(den)

## limit_at_inf#if:pwr > 0 {lead}
Numerator has a greater degree than denominator
Limit at infinity would depend on the sign of the
leading coefficients of numerator and denominator

## limit_at_inf#if:pwr > 0/elif:pwr == 0 {lead}
Degree of numerator is equal to that of denominator
Limit at infinity is just the ratio of leading coeffs

## limit_at_inf#if:pwr > 0/else {lead}
Degree of numerator is less than that of denominator
Limit at infinity is just 0

## construct_c_case_1#assign:num1, den1 {lead}
Find the coefficient of 1/(x - pole)**2 in the
Laurent series expansion of a(x) about pole.

## construct_c_case_1#if:r != -S(1)/4 {lead}
If multiplicity is 2, the coefficient to be added
in the c-vector is c = (1 +- sqrt(1 + 4*r))/2

## construct_c_case_2#param:num {post}
Generate the coefficients using the recurrence
relation mentioned in (5.14) in the thesis (Pg 80)

## construct_c_case_2#assign:ri {lead}
r_i = mul/2

## construct_c_case_2#assign:ser {lead}
Find the Laurent series coefficients about the pole

## construct_c_case_2#assign:cplus {lead}
Start with an empty memo to store the coefficients
This is for the plus case

## construct_c_case_2#assign:cplus[ri-1] {lead}
Base Case

## construct_c_case_2#assign:s {lead}
Iterate backwards to find all coefficients

## construct_c_case_2#assign:cminus {lead}
Memo for the minus case

## construct_c_case_2#assign:cplus[0] {lead}
Find the 0th coefficient in the recurrence

## construct_c_case_2#if:cplus != cminus {lead}
Add both the plus and minus cases' coefficients

## construct_c_case_3#return {lead}
If multiplicity is 1, the coefficient to be added
in the c-vector is 1 (no choice)

## construct_c {doc}

    Helper function to calculate the coefficients
    in the c-vector for each pole.
    

## construct_c#for:pole, mul in zip(poles, muls)/if:mul == 1 {lead}
Case 3

## construct_c#for:pole, mul in zip(poles, muls)/if:mul == 1/call:c[-1].extend {lead}
Add the coefficients from Case 3

## construct_c#for:pole, mul in zip(poles, muls)/if:mul == 1/elif:mul == 2 {lead}
Case 1

## construct_c#for:pole, mul in zip(poles, muls)/if:mul == 1/elif:mul == 2/call:c[-1].extend {lead}
Add the coefficients from Case 1

## construct_c#for:pole, mul in zip(poles, muls)/if:mul == 1/else {lead}
Case 2

## construct_c#for:pole, mul in zip(poles, muls)/if:mul == 1/else/call:c[-1].extend {lead}
Add the coefficients from Case 2

## construct_d_case_4#assign:dplus {lead}
Initialize an empty vector

## construct_d_case_4#assign:dplus[N] {lead}
d_N = sqrt(a_{2*N})

## construct_d_case_4#for:s in range(N-1, -2, -1) {lead}
Use the recurrence relations to find
the value of d_s

## construct_d_case_4#assign:dminus {lead}
Coefficients for the case of d_N = -sqrt(a_{2*N})

## construct_d_case_4#assign:dplus[-1] {lead}
The third equation in Eq 5.15 of the thesis is WRONG!
d_N must be replaced with N*d_N in that equation.

## construct_d_case_5#assign:dplus {lead}
List to store coefficients for plus case

## construct_d_case_5#assign:dplus[0] {lead}
d_0  = sqrt(a_0)

## construct_d_case_5#assign:dplus[-1] {lead}
d_(-1) = a_(-1)/(2*d_0)

## construct_d_case_5#assign:dminus {lead}
Coefficients for the minus case are just the negative
of the coefficients for the positive case.

## construct_d_case_6#assign:s_inf {lead}
s_oo = lim x->0 1/x**2 * a(1/x) which is equivalent to
s_oo = lim x->oo x**2 * a(x)

## construct_d_case_6#if:s_inf != -S(1)/4 {lead}
d_(-1) = (1 +- sqrt(1 + 4*s_oo))/2

## construct_d {doc}

    Helper function to calculate the coefficients
    in the d-vector based on the valuation of the
    function at oo.
    

## construct_d#assign:mul {lead}
Multiplicity of oo as a pole

## construct_d#if:val_inf < 0 {lead}
Case 4

## construct_d#if:val_inf < 0/elif:val_inf == 0 {lead}
Case 5

## construct_d#if:val_inf < 0/else {lead}
Case 6

## rational_laurent_series {doc}

    The function computes the Laurent series coefficients
    of a rational function.

    Parameters
    ==========

    num: A Poly object that is the numerator of `f(x)`.
    den: A Poly object that is the denominator of `f(x)`.
    x: The variable of expansion of the series.
    r: The point of expansion of the series.
    m: Multiplicity of r if r is a pole of `f(x)`. Should
    be zero otherwise.
    n: Order of the term upto which the series is expanded.

    Returns
    =======

    series: A dictionary that has power of the term as key
    and coefficient of that term as value.

    Below is a basic outline of how the Laurent series of a
    rational function `f(x)` about `x_0` is being calculated -

    1. Substitute `x + x_0` in place of `x`. If `x_0`
    is a pole of `f(x)`, multiply the expression by `x^m`
    where `m` is the multiplicity of `x_0`. Denote the
    the resulting expression as g(x). We do this substitution
    so that we can now find the Laurent series of g(x) about
    `x = 0`.

    2. We can then assume that the Laurent series of `g(x)`
    takes the following form -

    .. math:: g(x) = \frac{num(x)}{den(x)} = \sum_{m = 0}^{\infty} a_m x^m

    where `a_m` denotes the Laurent series coefficients.

    3. Multiply the denominator to the RHS of the equation
    and form a recurrence relation for the coefficients `a_m`.
    

## rational_laurent_series#if:r == oo/assign:num, den {lead}
Series at x = oo is equal to first transforming
the function from x -> 1/x and finding the
series at x = 0

## rational_laurent_series#if:r/assign:num {lead}
For an expansion about a non-zero point, a
transformation from x -> x + r must be made

## rational_laurent_series#assign:num, den {lead}
Remove the pole from the denominator if the series
expansion is about one of the poles

## rational_laurent_series#assign:maxdegree {lead}
Equate coefficients for the first terms (base case)

## rational_laurent_series#assign:recursion {lead}
Use the recursion relation for the rest

## compute_m_ybar {doc}

    Helper function to calculate -

    1. m - The degree bound for the polynomial
    solution that must be found for the auxiliary
    differential equation.

    2. ybar - Part of the solution which can be
    computed using the poles, c and d vectors.
    

## compute_m_ybar#assign:dybar {lead}
Calculate the first (nested) summation for ybar
as given in Step 9 of the Thesis (Pg 82)

## compute_m_ybar#for:i, polei in enumerate(poles)/assign:m/arg:choice[i][0] {trail}
can't accumulate Poly and use with Add

## compute_m_ybar#for:i in range(N+1) {lead}
Calculate the second summation for ybar

## solve_aux_eq {doc}

    Helper function to find a polynomial solution
    of degree m for the auxiliary differential
    equation.
    

## solve_aux_eq#assign:psyms {lead}
Assume that the solution is of the type
p(x) = C_0 + C_1*x + ... + C_{m-1}*x**(m-1) + x**m

## solve_aux_eq#assign:auxeq {lead}
Eq (5.16) in Thesis - Pg 81

## solve_aux_eq#if:m != 0/return {lead}
m is a non-zero integer. Find the constant terms using undetermined coefficients

## solve_aux_eq#if:m != 0/else/return {lead}
m == 0 . Check if 1 (x**0) is a solution to the auxiliary equation

## remove_redundant_sols {doc}

    Helper function to remove redundant
    solutions to the differential equation.
    

## remove_redundant_sols#param:sol1 {post}
If y1 and y2 are redundant solutions, there is
some value of the arbitrary constant for which
they will be equal

## remove_redundant_sols#assign:e {lead}
Cross multiply

## remove_redundant_sols#assign:syms {lead}
Check if there are any constants

## remove_redundant_sols#if:len(syms)/assign:redn {lead}
Find values of constants for which solutions are equal

## remove_redundant_sols#if:len(syms)/if:len(redn)/if:len(syms1) > len(syms2) {lead}
Return the general solution over a particular solution

## remove_redundant_sols#if:len(syms)/if:len(redn)/if:len(syms1) > len(syms2)/elif:len(syms1) == len(syms2) {lead}
If both have constants, return the lesser complex solution

## get_gen_sol_from_part_sol {doc}
"
    Helper function which computes the general
    solution for a Riccati ODE from its particular
    solutions.

    There are 3 cases to find the general solution
    from the particular solutions for a Riccati ODE
    depending on the number of particular solution(s)
    we have - 1, 2 or 3.

    For more information, see Section 6 of
    "Methods of Solution of the Riccati Differential Equation"
    by D. R. Haaheim and F. M. Stein
    

## get_gen_sol_from_part_sol#if:len(part_sols) == 0 {lead}
If no particular solutions are found, a general
solution cannot be found

## get_gen_sol_from_part_sol#if:len(part_sols) == 0/elif:len(part_sols) == 1 {lead}
In case of a single particular solution, the general
solution can be found by using the substitution
y = y1 + 1/z and solving a Bernoulli ODE to find z.

## get_gen_sol_from_part_sol#if:len(part_sols) == 0/elif:len(part_sols) == 2 {lead}
In case of 2 particular solutions, the general solution
can be found by solving a separable equation. This is
the most common case, i.e. most Riccati ODEs have 2
rational particular solutions.

## get_gen_sol_from_part_sol#if:len(part_sols) == 0/elif:len(part_sols) == 2/if:len(y1.atoms(Dummy)) + len(y2.atoms(Dummy)) > 0 {lead}
One of them already has a constant

## get_gen_sol_from_part_sol#if:len(part_sols) == 0/elif:len(part_sols) == 2/if:len(y1.atoms(Dummy)) + len(y2.atoms(Dummy)) > 0/else {lead}
Introduce a constant

## get_gen_sol_from_part_sol#if:len(part_sols) == 0/else {lead}
In case of 3 particular solutions, a closed form
of the general solution can be obtained directly

## solve_riccati {doc}

    The main function that gives particular/general
    solutions to Riccati ODEs that have atleast 1
    rational particular solution.
    

## solve_riccati#assign:a {lead}
Step 1 : Convert to Normal Form

## solve_riccati#assign:presol~1 {lead}
Step 2

## solve_riccati#if:num == 0 {lead}
Step 3 : a(x) is 0

## solve_riccati#if:num == 0/elif:x not in num.free_symbols.union(den.free_symbols) {lead}
Step 4 : a(x) is a non-zero constant

## solve_riccati#assign:poles {lead}
Step 5 : Find poles and valuation at infinity

## solve_riccati#if:len(poles)/if:not check_necessary_conds(val_inf, muls) {lead}
Check necessary conditions (outlined in the module docstring)

## solve_riccati#if:len(poles)/assign:c {lead}
Step 6
Construct c-vectors for each singular point

## solve_riccati#if:len(poles)/assign:d {lead}
Construct d vectors for each singular point

## solve_riccati#if:len(poles)/call:c.append {lead~1}
Step 7 : Iterate over all possible combinations and return solutions
For each possible combination, generate an array of 0's and 1's
where 0 means pick 1st choice and 1 means pick the second choice.

## solve_riccati#if:len(poles)/call:c.append {lead~2}
NOTE: We could exit from the loop if we find 3 particular solutions,
but it is not implemented here as -
  a. Finding 3 particular solutions is very rare. Most of the time,
     only 2 particular solutions are found.
  b. In case we exit after finding 3 particular solutions, it might
     happen that 1 or 2 of them are redundant solutions. So, instead of
     spending some more time in computing the particular solutions,
     we will end up computing the general solution from a single
     particular solution which is usually slower than computing the
     general solution from 2 or 3 particular solutions.

## solve_riccati#if:len(poles)/for:choice in choices/if:m.is_nonnegative == True and m.is_integer == True {lead}
Step 10 : Check if a valid solution exists. If yes, also check
if m is a non-negative integer

## solve_riccati#if:len(poles)/for:choice in choices/if:m.is_nonnegative == True and m.is_integer == True/assign:psol, coeffs, exists {lead}
Step 11 : Find polynomial solutions of degree m for the auxiliary equation

## solve_riccati#if:len(poles)/for:choice in choices/if:m.is_nonnegative == True and m.is_integer == True/if:exists {lead}
Step 12 : If valid polynomial solution exists, append solution.

## solve_riccati#if:len(poles)/for:choice in choices/if:m.is_nonnegative == True and m.is_integer == True/if:exists/if:psol == 1 and coeffs == 0 {lead}
m == 0 case

## solve_riccati#if:len(poles)/for:choice in choices/if:m.is_nonnegative == True and m.is_integer == True/if:exists/if:psol == 1 and coeffs == 0/call:presol.append {lead}
p(x) = 1, so p'(x)/p(x) term need not be added

## solve_riccati#if:len(poles)/for:choice in choices/if:m.is_nonnegative == True and m.is_integer == True/if:exists/if:psol == 1 and coeffs == 0/elif:len(coeffs) {lead}
m is a positive integer and there are valid coefficients

## solve_riccati#if:len(poles)/for:choice in choices/if:m.is_nonnegative == True and m.is_integer == True/if:exists/if:psol == 1 and coeffs == 0/elif:len(coeffs)/assign:psol {lead}
Substitute the valid coefficients to get p(x)

## solve_riccati#if:len(poles)/for:choice in choices/if:m.is_nonnegative == True and m.is_integer == True/if:exists/if:psol == 1 and coeffs == 0/elif:len(coeffs)/call:presol.append {lead}
y(x) = ybar(x) + p'(x)/p(x)

## solve_riccati#assign:remove {lead}
Remove redundant solutions from the list of existing solutions

## solve_riccati#assign:bp {lead}
Step 15 : Inverse transform the solutions of the equation in normal form

## solve_riccati#if:gensol {lead}
If general solution is required, compute it from the particular solutions

## solve_riccati#assign:presol~2 {lead}
Inverse transform the particular solutions
