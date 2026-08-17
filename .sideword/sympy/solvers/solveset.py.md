---
style: plain
---

## <module> {doc}

This module contains functions to:

    - solve a single equation for a single variable, in any domain either real or complex.

    - solve a single transcendental equation for a single variable in any domain either real or complex.
      (currently supports solving in real domain only)

    - solve a system of linear equations with N variables and M equations.

    - solve a system of Non Linear Equations with N variables and M equations


## NonlinearError {doc}
Raised when unexpectedly encountering nonlinear equations

## _invert#if:domain is S.Complexes {lead}
Avoid adding gratuitous intersections with S.Complexes. Actual
conditions should be handled by the respective inverters.

## invert_real {doc}

    Inverts a real-valued function. Same as :func:`invert_complex`, but sets
    the domain to ``S.Reals`` before inverting.
    

## _invert_real {doc}
Helper function for _invert.

## _invert_real#if:f.is_Add/assign:g, h {lead}
f = g + h

## _invert_real#if:f.is_Mul/assign:g, h {lead}
f = g*h

## _invert_real#if:f.is_Pow/if:not expo_has_sym/if:expo.is_rational/if:den % 2 == 0 and num % 2 == 1 and den.is_zero is False/assign:root {lead}
Here we have f(x)**(num/den) = y
where den is nonzero and even and y is an element
of the set g_ys.
den is even, so we are only interested in the cases
where both f(x) and y are positive.
Restricting y to be positive (using the set g_ys_pos)
means that y**(den/num) is always positive.
Therefore it isn't necessary to also constrain f(x)
to be positive because we are only going to
find solutions of f(x) = y**(d/n)
where the rhs is already required to be positive.

## _invert_real#if:f.is_Pow/if:not expo_has_sym/if:expo.is_rational/else/pass {lead}
indeterminate exponent, e.g. Float or parity of
num, den of rational could not be determined

## _invert_real#if:f.is_Pow/if:not expo_has_sym/if:expo.is_rational/else/pass {trail}
use default return

## _invert_real#if:f.is_Pow/if:not base_has_sym/if:base.is_positive/elif:base.is_zero/if:one == S.true/return {lead}
special case: 0**x - 1

## _invert_complex {doc}
Helper function for _invert.

## _invert_complex#if:f.is_Add/assign:g, h {lead}
f = g + h

## _invert_complex#if:f.is_Mul/assign:g, h {lead}
f = g*h

## _invert_complex#if:f.is_Pow/if:expo.is_Rational and g_ys == FiniteSet(0) {lead}
special case: g**r = 0
Could be improved like `_invert_real` to handle more general cases.

## _invert_complex#if:isinstance(f, exp) or (f.is_Pow and f.base == S.Exp1)/if:isinstance(g_ys, ImageSet)/assign:g_ys_expr {lead}
can solve upto `(d*exp(exp(...(exp(a*x + b))...) + c)` format.
Further can be improved to `(d*exp(exp(...(exp(a*x**n + b*x**(n-1) + ... + f))...) + c)`.

## _invert_abs {doc}
Helper function for inverting absolute value functions.

    Returns the complete result of inverting an absolute value
    function along with the conditions which must also be satisfied.

    If it is certain that all these conditions are met, a :class:`~.FiniteSet`
    of all possible solutions is returned. If any condition cannot be
    satisfied, an :class:`~.EmptySet` is returned. Otherwise, a
    :class:`~.ConditionSet` of the solutions, with all the required conditions
    specified, is returned.

    

## _invert_abs#if:not g_ys.is_FiniteSet/assign:pos {lead}
this could be used for FiniteSet, but the
results are more compact if they aren't, e.g.
ConditionSet(x, Contains(n, Interval(0, oo)), {-n, n}) vs
Union(Intersection(Interval(0, oo), {n}), Intersection(Interval(-oo, 0), {-n}))
for the solution of abs(x) - n

## _invert_abs#assign:unknown {lead}
check conditions: all these must be true. If any are unknown
then return them as conditions which must be satisfied

## _invert_abs#assign:g_x, values {lead}
this is slightly different than above: instead of solving
+/-f on positive values, here we solve for f on +/- g_ys

## _domain_check#if:f.is_Atom and f.is_finite {lead}
helper for domain check

## _domain_check#if:f.is_Atom and f.is_finite/elif:isinstance(f, Piecewise)/for:expr, cond in f.args {lead}
Check the cases of the Piecewise in turn. There might be invalid
expressions in later cases that don't apply e.g.
   solveset(Piecewise((0, Eq(x, 0)), (1/x, True)), x)

## _domain_check#if:f.is_Atom and f.is_finite/elif:isinstance(f, Piecewise)/for:expr, cond in f.args/if:condsubs is S.false/else/return {lead}
We don't know which case of the Piecewise holds. On this
basis we cannot decide whether any solution is in or out of
the domain. Ideally this function would allow returning a
symbolic condition for the validity of the solution that
could be handled in the calling code. In the mean time we'll
give this particular solution the benefit of the doubt and
let it pass.

## _domain_check#if:f.is_Atom and f.is_finite/else/return {lead}
TODO : We should not blindly recurse through all args of arbitrary expressions like this

## _is_finite_with_finite_vars {doc}

    Return True if the given expression is finite. For symbols that
    do not assign a value for `complex` and/or `real`, the domain will
    be used to assign a value; symbols that do not assign a value
    for `finite` will be made finite. All other assumptions are
    left unmodified.
    

## _is_finite_with_finite_vars.assumptions#if:domain.is_subset(S.Reals)/call:A.setdefault {lead}
if this gets set it will make complex=True, too

## _is_finite_with_finite_vars.assumptions#if:domain.is_subset(S.Reals)/else/call:A.setdefault {lead}
don't change 'real' because being complex implies
nothing about being real

## _solve_as_rational {doc}
 solve rational functions

## _solve_as_rational#if:not h.has(symbol)/try/except:NotImplementedError/return {lead}
The polynomial formed from g could end up having
coefficients in a ring over which finding roots
isn't implemented yet, e.g. ZZ[a] for some symbol a

## _solve_as_rational#if:not h.has(symbol)/try/except:CoercionFailed/return {lead}
contained oo, zoo or nan

## _SolveTrig1Error {doc}
Raised when _solve_trig1 heuristics do not apply

## _solve_trig {doc}
Function to call other helpers to solve trigonometric equations 

## _solve_trig1 {doc}
Primary solver for trigonometric and hyperbolic equations

    Returns either the solution set as a ConditionSet (auto-evaluated to a
    union of ImageSets if no variables besides 'symbol' are involved) or
    raises _SolveTrig1Error if f == 0 cannot be solved.

    Notes
    =====
    Algorithm:
    1. Do a change of variable x -> mu*x in arguments to trigonometric and
    hyperbolic functions, in order to reduce them to small integers. (This
    step is crucial to keep the degrees of the polynomials of step 4 low.)
    2. Rewrite trigonometric/hyperbolic functions as exponentials.
    3. Proceed to a 2nd change of variable, replacing exp(I*x) or exp(x) by y.
    4. Solve the resulting rational equation.
    5. Use invert_complex or invert_real to return to the original variable.
    6. If the coefficients of 'symbol' were symbolic in nature, add the
    necessary consistency conditions in a ConditionSet.

    

## _solve_trig1#assign:x {lead}
Prepare change of variable

## _solve_trig1#if:not any(a.has(symbol) for a in trig_arguments) {lead}
trigsimp may have reduced the equation to an expression
that is independent of 'symbol' (e.g. cos**2+sin**2)

## _solve_trig1#for:ar in trig_arguments/if:poly_ar.degree() > 1 {trail}
degree >1 still bad

## _solve_trig1#for:ar in trig_arguments/if:poly_ar.degree() == 0 {trail}
degree 0, don't care

## _solve_trig1#for:ar in trig_arguments/assign:c {trail}
got the coefficient of 'symbol'

## _solve_trig1#if:isinstance(solns, FiniteSet)/assign:cov {lead}
revert the change of variable

## _solve_trig1#if:isinstance(solns, FiniteSet)/if:mu.has(Symbol) {lead}
In case of symbolic coefficients, the solution set is only valid
if numerator and denominator of mu are non-zero.

## _solve_trig1#if:isinstance(solns, FiniteSet)/if:domain is S.Complexes {lead}
Actual conditions are returned as part of the ConditionSet. Adding an
intersection with C would only complicate some solution sets due to
current limitations of intersection code. (e.g. #19154)

## _solve_trig1#if:isinstance(solns, FiniteSet)/if:domain is S.Complexes/return {lead}
This is a slight abuse of ConditionSet. Ideally this should
be some kind of "PiecewiseSet". (See #19507 discussion)

## _solve_trig2 {doc}
Secondary helper to solve trigonometric equations,
    called when first helper fails 

## _solve_trig2#if:not trig_functions {lead}
todo: This solver can be extended to hyperbolics if the
analogous change of variable to tanh (instead of tan)
is used.

## _solve_trig2#for:ar in trig_arguments {lead}
todo: The pre-processing below (extraction of numerators, denominators,
gcd, lcm, mu, etc.) should be updated to the enhanced version in
_solve_trig1. (See #19507)

## _solve_trig2#for:ar in trig_arguments/if:poly_ar.degree() > 1 {trail}
degree >1 still bad

## _solve_trig2#for:ar in trig_arguments/if:poly_ar.degree() == 0 {trail}
degree 0, don't care

## _solve_trig2#for:ar in trig_arguments/assign:c {trail}
got the coefficient of 'symbol'

## _solve_trig2#if:len(numerators) > 1 {lead}
ilcm() and igcd() require more than one argument

## _solve_trig2#if:isinstance(solns, FiniteSet)/if:degree(h) > degree(g) {trail}
If degree(denom)>degree(num) then there

## _solve_trig2#if:isinstance(solns, FiniteSet)/if:degree(h) > degree(g)/assign:result/arg:result {trail}
would be another sol at Lim(denom-->oo)

## _solve_as_poly {doc}

    Solve the equation using polynomial techniques if it already is a
    polynomial equation or, with a change of variables, can be made so.
    

## _solve_as_poly#if:result is not None/if:isinstance(result, FiniteSet)/if:all(s.atoms(Symbol, AppliedUndef) == set() and not isinstance(s, RootOf) for s in result) {lead}
this is to simplify solutions like -sqrt(-I) to sqrt(2)/2
- sqrt(2)*I/2. We are not expanding for solution with symbols
or undefined functions because that makes the solution more complicated.
For example, expand_complex(a) returns re(a) + I*im(a)

## _solve_as_poly#if:result is not None/if:isinstance(result, FiniteSet) and domain != S.Complexes/assign:result {lead}
Avoid adding gratuitous intersections with S.Complexes. Actual
conditions should be handled elsewhere.

## _solve_radical {doc}
 Helper function to solve equations with radicals 

## _solve_radical#if:not isinstance(result, FiniteSet)/else/assign:f_set {trail}
solutions for FiniteSet

## _solve_radical#if:not isinstance(result, FiniteSet)/else/assign:c_set {trail}
solutions for ConditionSet

## _solve_abs {doc}
 Helper function to solve equation involving absolute value function 

## solve_decomposition#assign:g_s {lead}
decompose the given function

## solve_decomposition#assign:y_s {lead}
`y_s` represents the set of values for which the function `g` is to be
solved.
`solutions` represent the solutions of the equations `g = y_s` or
`g = 0` depending on the type of `y_s`.
As we are interested in solving the equation: f = 0

## solve_decomposition#for:g in g_s/if:isinstance(y_s, FiniteSet)/else/if:isinstance(y_s, ImageSet)/elif:y_s is S.EmptySet/return {lead}
y_s is not in the range of g in g_s, so no solution exists
in the given domain

## _solveset {doc}
Helper for solveset to return a result from an expression
    that has already been sympify'ed and is known to contain the
    given symbol.

## _solveset#import:sympy.simplify.simplify {lead}
_check controls whether the answer is checked or not

## _solveset#if:f.is_Mul/elif:f.is_Add/if:m not in {S.ComplexInfinity, S.Zero, S.Infinity, S.NegativeInfinity}/assign:f {trail}
XXX condition `m != 0` should be added to soln

## _solveset#assign:solver {lead}
assign the solvers to use

## _solveset#if:f.expand().is_zero/elif:f.is_Mul and all(_is_finite_with_finite_vars(m, domain) for m in f.args)/assign:result {lead}
if f(x) and g(x) are both finite we can say that the solution of
f(x)*g(x) == 0 is same as Union(f(x) == 0, g(x) == 0) is not true in
general. g(x) can grow to infinitely large for the values where
f(x) == 0. To be sure that we are not silently allowing any
wrong solutions we are using this technique only if both f and g are
finite for a finite input.

## _solveset#if:f.expand().is_zero/else/if:lhs == symbol/if:isinstance(rhs_s, FiniteSet) {lead}
do some very minimal simplification since
repeated inversion may have left the result
in a state that other solvers (e.g. poly)
would have simplified; this is done here
rather than in the inverter since here it
is only done once whereas there it would
be repeated for each step of the inversion

## _solveset#if:f.expand().is_zero/else/if:lhs == symbol/elif:isinstance(rhs_s, FiniteSet)/for:equation in [lhs - rhs for rhs in rhs_s]/if:equation == f/if:u/else/if:not isinstance(result_rational, ConditionSet)/else/assign:t_result {lead}
may be a transcendental type equation

## _solveset#if:f.expand().is_zero/else/if:lhs == symbol/elif:isinstance(rhs_s, FiniteSet)/for:equation in [lhs - rhs for rhs in rhs_s]/if:equation == f/if:u/else/if:not isinstance(result_rational, ConditionSet)/else/if:isinstance(t_result, ConditionSet)/assign:factored {lead}
might need factoring; this is expensive so we
have delayed until now. To avoid recursion
errors look for a non-trivial factoring into
a product of symbol dependent terms; I think
that something that factors as a Pow would
have already been recognized by now.

## _solveset#if:f.expand().is_zero/else/if:lhs == symbol/elif:isinstance(rhs_s, FiniteSet)/for:equation in [lhs - rhs for rhs in rhs_s]/if:equation == f/if:u/else/if:not isinstance(result_rational, ConditionSet)/else/if:isinstance(t_result, ConditionSet)/if:factored.is_Mul and equation != factored/if:not dep.is_Add/assign:t_results {lead}
non-trivial factoring of equation
but use form with constants
in case they need special handling

## _solveset#if:_check/if:isinstance(result, ConditionSet)/return {lead}
it wasn't solved or has enumerated all conditions
-- leave it alone

## _solveset#if:_check/if:isinstance(orig_f, Expr) {lead}
whittle away all but the symbol-containing core
to use this for testing

## _solveset#if:_check/if:isinstance(result, FiniteSet)/assign:result {lead}
check the result for invalid solutions

## _is_modular#assign:modterms {lead}
extract modterms from f.

## _is_modular#return {lead~1}
only one Mod should be present

## _is_modular#return {lead~2}
B-> function of symbol

## _is_modular#return {lead~3}
C-> to be an integer.

## _is_modular#return {lead~4}
free from other funcs

## _invert_modular#if:rhs.is_real is False or any(term.is_real is False for term in list(_term_factors(a)))/return {lead}
Check for complex arguments

## _invert_modular#if:abs(rhs) >= abs(m)/return {lead}
if rhs has value greater than value of m.

## _invert_modular#if:a.is_Add/assign:g, h {lead}
g + h = a

## _invert_modular#if:a.is_Mul/assign:g, h {lead}
g*h = a

## _invert_modular#if:a.is_Pow/assign:base, expo {lead}
base**expo = a

## _invert_modular#if:a.is_Pow/if:expo.has(symbol) and not base.has(symbol)/try {lead}
remainder -> solution independent of n of equation.
m, rhs are made coprime by dividing igcd(m, rhs)

## _invert_modular#if:a.is_Pow/if:expo.has(symbol) and not base.has(symbol)/try/except:ValueError {trail}
log does not exist

## _invert_modular#if:a.is_Pow/if:expo.has(symbol) and not base.has(symbol)/assign:period {lead}
period -> coefficient of n in the solution and also referred as
the least period of expo in which it is repeats itself.
(a**(totient(m)) - 1) divides m. Here is link of theorem:
(https://en.wikipedia.org/wiki/Euler's_theorem)

## _invert_modular#if:a.is_Pow/if:expo.has(symbol) and not base.has(symbol)/for:p in divisors(period)/if:pow(a.base, p, m / igcd(m, a.base)) == 1 {lead}
there might a lesser period exist than totient(m).

## _invert_modular#if:a.is_Pow/if:expo.has(symbol) and not base.has(symbol)/return {lead}
recursion is not applied here since _invert_modular is currently
not smart enough to handle infinite rhs as here expo has infinite
rhs = ImageSet(Lambda(n, period*n + remainder), S.Naturals0).

## _solve_modular#assign:unsolved_result {lead}
extract modterm and g_y from f

## _solve_modular#if:f.as_coefficients_dict()[modterm].is_negative/assign:rhs {lead}
checks if coefficient of modterm is negative in main equation.

## _solve_modular#if:rhs.has(symbol)/return {lead}
TODO Case: A-> function of symbol, can be extended here
in future.

## _solve_exponential#if:lhs != newlhs/assign:neweq {lead}
it may also be advantageous to factor the new expr

## _solve_exponential#if:lhs != newlhs/if:neweq != (lhs - rhs)/return/arg:neweq {trail}
try again with _solveset

## _solve_exponential#if:not (isinstance(lhs, Add) and len(lhs.args) == 2)/return {lead}
solving for the sum of more than two powers is possible
but not yet implemented

## _is_exponential#for:expr_arg in _term_factors(f)/if:isinstance(expr_arg, Pow) and symbol not in expr_arg.base.free_symbols or isinstance(expr_arg, exp)/assign:rv {trail}
symbol in exponent

## _is_exponential#for:expr_arg in _term_factors(f)/if:isinstance(expr_arg, Pow) and symbol not in expr_arg.base.free_symbols or isinstance(expr_arg, exp)/else/return {trail}
dependent on symbol in non-exponential way

## _is_logarithmic#for:term in Add.make_args(f)/for:term_arg in Mul.make_args(term)/if:isinstance(term_arg, log)/if:saw_log/return {trail}
more than one log in term

## _is_logarithmic#for:term in Add.make_args(f)/for:term_arg in Mul.make_args(term)/if:isinstance(term_arg, log)/else/return {trail}
dependent on symbol in non-log way

## _is_lambert#assign:no_of_symbols {lead}
total number of symbols in equation

## _is_lambert#assign:no_of_trig {lead}
total number of trigonometric terms in equation

## _is_lambert#if:f.is_Add and no_of_symbols >= 2/assign:lambert_funcs {lead}
`log`, `HyperbolicFunction`, `TrigonometricFunction` should have symbols
and no_of_trig < no_of_symbols

## _is_lambert#if:f.is_Add and no_of_symbols >= 2/if:any(isinstance(arg, lambert_funcs) for arg in term_factors if arg.has(symbol))/elif:any(isinstance(arg, (Pow, exp)) for arg in term_factors if (arg.as_base_exp()[1]).has(symbol)) {lead}
here, `Pow`, `exp` exponent should have symbols

## _transolve.add_type {doc}

        Helper for ``_transolve`` to handle equations of
        ``Add`` type, i.e. equations taking the form as
        ``a*f(x) + b*g(x) + .... = c``.
        For example: 4**x + 8**x = 0
        

## _transolve.add_type#if:_is_exponential(lhs, symbol) {lead}
check if it is exponential type equation

## _transolve.add_type#if:_is_exponential(lhs, symbol)/elif:_is_logarithmic(lhs, symbol) {lead}
check if it is logarithmic type equation

## _transolve#assign:lhs, rhs_s {lead}
invert_complex handles the call to the desired inverter based
on the domain specified.

## solveset#if:symbol is None/elif:not isinstance(symbol, Symbol)/return {lead}
the xreplace will be needed if a ConditionSet is returned

## solveset#if:symbol not in _rc {lead}
solveset should ignore assumptions on symbols

## solveset#if:symbol not in _rc/try {lead}
try to use the original symbol if possible

## solveset#assign:f, mask {lead}
Abs has its own handling method which avoids the
rewriting property that the first piece of abs(x)
is for x >= 0 and the 2nd piece for x < 0 -- solutions
can look better if the 2nd condition is x <= 0. Since
the solution is a set, duplication of results is not
an issue, e.g. {y, -y} when y is 0 will be {0}

## solveset#assign:f~2/arg:Piecewise {trail}
everything that's not an Abs

## solveset#for:d, e in mask/assign:e {lead}
everything *in* an Abs

## _solveset_multi {doc}
Basic implementation of a multivariate solveset.

    For internal use (not ready for public consumption)

## solvify#if:solution_set is S.EmptySet/else/if:period is not None/else/if:isinstance(solution, Union)/if:any(isinstance(i, FiniteSet) for i in solution.args) {lead}
concerned about only FiniteSet with Union but not about ImageSet
if required could be extend

## linear_coeffs {lead}
\##############################################################################
\############################### LINSOLVE #####################################
\##############################################################################

## linear_coeffs#for:t in terms/else/return {trail}
default is still list but this won't matter

## linsolve#if:symbols and hasattr(symbols[0], '__iter__') {lead}
If second argument is an iterable

## linsolve#assign:b {trail}
if we don't get b the input was bad

## linsolve#assign:b {post}
unpack system

## linsolve#if:hasattr(system, '__iter__')/if:len(system) == 2 and isinstance(system[0], MatrixBase) {lead}
1). (A, b)

## linsolve#if:hasattr(system, '__iter__')/if:not isinstance(system[0], MatrixBase) {lead}
2). (eq1, eq2, ...)

## linsolve#if:hasattr(system, '__iter__')/if:not isinstance(system[0], MatrixBase)/assign:eqs~1 {lead}

Pass to the sparse solver implemented in polys. It is important
that we do not attempt to convert the equations to a matrix
because that would be very inefficient for large sparse systems
of equations.


## linsolve#if:hasattr(system, '__iter__')/if:not isinstance(system[0], MatrixBase)/try/except:PolyNonlinearError/raise:NonlinearError {lead}
e.g. cos(x) contains an element of the set of generators

## linsolve#if:hasattr(system, '__iter__')/elif:isinstance(system, MatrixBase) and not ( symbols and not isinstance(symbols, GeneratorType) and isinstance(symbols[0], MatrixBase))/assign:A, b {lead}
3). A augmented with b

## linsolve#assign:eqs {lead}
This is just a wrapper for solve_lin_sys

## linsolve#assign:sol~2 {lead}
sol = {sym:val for sym, val in sol.items() if sym != val}

## _return_conditionset {lead}
\#############################################################################
------------------------------nonlinsolve ---------------------------------#
\#############################################################################

## _return_conditionset#assign:eqs {lead}
return conditionset

## substitution#if:all_symbols is None {lead}
By default `all_symbols` will be same as `symbols`

## substitution#assign:complements {lead}
storing complements and intersection for particular symbol

## substitution#assign:total_conditionset~1 {lead}
when total_solveset_call equals total_conditionset
it means that solveset failed to solve all eqs.

## substitution._unsolved_syms {doc}
Returns the unsolved symbol present
        in the equation `eq`.
        

## substitution._unsolved_syms {post}
end of _unsolved_syms()

## substitution#assign:eqs_in_better_order {lead}
sort such that equation with the fewest potential symbols is first.
means eq with less number of variable first in the list.

## substitution.add_intersection_complement#assign:final_result {lead}
If solveset has returned some intersection/complement
for any symbol, it will be added in the final solution.

## substitution.add_intersection_complement {post}
end of def add_intersection_complement()

## substitution._extract_main_soln {doc}
Separate the Complements, Intersections, ImageSet lambda expr and
        its base_set. This function returns the unmasks sol from different classes
        of sets and also returns the appended ImageSet elements in a
        soln_imageset (dict: where key as unmasked element and value as ImageSet).
        

## substitution._extract_main_soln#if:isinstance(sol, ConditionSet) {lead}
if there is union, then need to check
Complement, Intersection, Imageset.
Order should not be changed.

## substitution._extract_main_soln#if:isinstance(sol, ConditionSet)/assign:sol {lead}
extracts any solution in ConditionSet

## substitution._extract_main_soln#if:isinstance(sol, Complement)/assign:complements[sym] {lead}
extract solution and complement

## substitution._extract_main_soln#if:isinstance(sol, Complement)/assign:sol {post}
complement will be added at the end
using `add_intersection_complement` method

## substitution._extract_main_soln#if:isinstance(sol, Union) {lead}
if there is union of Imageset or other in soln.
no testcase is written for this if block

## substitution._extract_main_soln#if:isinstance(sol, Union)/for:sol_arg2 in sol_args {lead}
We need in sequence so append finteset elements
and then imageset or other.

## substitution._extract_main_soln#if:isinstance(sol, Union)/for:sol_arg2 in sol_args/if:isinstance(sol_arg2, FiniteSet)/else/assign:sol {lead}
ImageSet, Intersection, complement then
append them directly

## substitution._extract_main_soln#if:isinstance(sol, Intersection)/if:sol.args[0] not in (S.Reals, S.Complexes) {lead}
Interval/Set will be at 0th index always

## substitution._extract_main_soln#if:isinstance(sol, Intersection)/if:sol.args[0] not in (S.Reals, S.Complexes)/assign:intersections[sym] {lead}
Sometimes solveset returns soln with intersection
S.Reals or S.Complexes. We don't consider that
intersection.

## substitution._extract_main_soln#if:isinstance(sol, ImageSet) {lead}
after intersection and complement Imageset should
be checked.

## substitution._extract_main_soln {post}
end of def _extract_main_soln()

## substitution._check_exclude {lead}
helper function for _append_new_soln

## substitution._check_exclude#if:imgset_yes/assign:rnew_copy {lead}
replace all dummy variables (Imageset lambda variables)
with zero before `checksol`. Considering fundamental soln
for `checksol`.

## substitution._check_exclude#try {lead}
satisfy_exclude == true if it satisfies the expr of `exclude` list.

## substitution._check_exclude#try/assign:satisfy_exclude {lead}
something like : `Mod(-log(3), 2*I*pi)` can't be
simplified right now, so `checksol` returns `TypeError`.
when this issue is fixed this try block should be
removed. Mod(-log(3), 2*I*pi) == -log(3)

## substitution._check_exclude {post}
end of def _check_exclude()

## substitution._restore_imgset {lead}
helper function for _append_new_soln

## substitution._restore_imgset {post}
end of def _restore_imgset()

## substitution._append_new_soln {doc}
If `rnew` (A dict <symbol: soln>) contains valid soln
        append it to `newresult` list.
        `imgset_yes` is (base, dummy_var) if there was imageset in previously
         calculated result(otherwise empty tuple). `original_imageset` is dict
         of imageset expr and imageset from this result.
        `soln_imageset` dict of imageset expr and imageset of new soln.
        

## substitution._append_new_soln#if:not satisfy_exclude {lead}
soln should not satisfy expr present in `exclude` list.

## substitution._append_new_soln#if:not satisfy_exclude/if:imgset_yes {lead}
if it is imageset

## substitution._append_new_soln#if:not satisfy_exclude/if:imgset_yes/if:sym and sol/assign:dummy_list {lead}
when `sym` and `sol` is `None` means no new
soln. In that case we will append rnew directly after
substituting original imagesets in rnew values if present
(second last line of this function using _restore_imgset)

## substitution._append_new_soln#if:not satisfy_exclude/if:imgset_yes/if:sym and sol/assign:local_n_list {lead}
use one dummy `n` which is in
previous imageset

## substitution._append_new_soln#if:not satisfy_exclude/if:imgset_yes/elif:sol in soln_imageset.keys()/call:_restore_imgset {lead}
restore original imageset

## substitution._append_new_soln {post}
end of def _append_new_soln()

## substitution._new_order_result#assign:first_priority {lead}
separate first, second priority. `res` that makes `eq` value equals
to zero, should be used first then other result(second priority).
If it is not done then we may miss some soln.

## substitution._solve_using_known_values {doc}
Solves the system using already known solution
        (result contains the dict <symbol: value>).
        solver is :func:`~.solveset_complex` or :func:`~.solveset_real`.
        

## substitution._solve_using_known_values#assign:soln_imageset {lead}
stores imageset <expr: imageset(Lambda(n, expr), base)>.

## substitution._solve_using_known_values#for:index, eq in enumerate(eqs_in_better_order) {lead}
sort such that equation with the fewest potential symbols is first.
means eq with less variable first

## substitution._solve_using_known_values#for:index, eq in enumerate(eqs_in_better_order)/assign:imgset_yes {lead}
if imageset expr is used to solve other symbol

## substitution._solve_using_known_values#for:index, eq in enumerate(eqs_in_better_order)/for:res in result/assign:got_symbol {trail}
symbols solved in one iteration

## substitution._solve_using_known_values#for:index, eq in enumerate(eqs_in_better_order)/for:res in result/for:key_res, value_res in res.items() {lead}
find the imageset and use its expr.

## substitution._solve_using_known_values#for:index, eq in enumerate(eqs_in_better_order)/for:res in result/assign:eq2 {lead}
update eq with everything that is known so far

## substitution._solve_using_known_values#for:index, eq in enumerate(eqs_in_better_order)/for:res in result/if:not unsolved_syms/if:res/if:delete_res/call:result.remove {lead}
`delete_res` is true, means substituting `res` in
eq2 doesn't return `zero` or deleting the `res`
(a soln) since it staisfies expr of `exclude`
list.

## substitution._solve_using_known_values#for:index, eq in enumerate(eqs_in_better_order)/for:res in result/if:not unsolved_syms/continue {trail}
skip as it's independent of desired symbols

## substitution._solve_using_known_values#for:index, eq in enumerate(eqs_in_better_order)/for:res in result/if:(depen1.has(Abs) or depen2.has(Abs)) and solver == solveset_complex/continue {lead}
Absolute values cannot be inverted in the
complex domain

## substitution._solve_using_known_values#for:index, eq in enumerate(eqs_in_better_order)/for:res in result/for:sym in unsolved_syms/try/if:isinstance(soln, Complement)/assign:complements[sym] {lead}
separate solution and complement

## substitution._solve_using_known_values#for:index, eq in enumerate(eqs_in_better_order)/for:res in result/for:sym in unsolved_syms/try/if:isinstance(soln, Complement)/assign:soln {post}
complement will be added at the end

## substitution._solve_using_known_values#for:index, eq in enumerate(eqs_in_better_order)/for:res in result/for:sym in unsolved_syms/try/if:isinstance(soln, Intersection)/if:soln.args[0] != Interval(-oo, oo) {lead}
Interval will be at 0th index always

## substitution._solve_using_known_values#for:index, eq in enumerate(eqs_in_better_order)/for:res in result/for:sym in unsolved_syms/try/if:isinstance(soln, Intersection)/if:soln.args[0] != Interval(-oo, oo)/assign:intersections[sym] {lead}
sometimes solveset returns soln
with intersection S.Reals, to confirm that
soln is in domain=S.Reals

## substitution._solve_using_known_values#for:index, eq in enumerate(eqs_in_better_order)/for:res in result/for:sym in unsolved_syms/try/if:index > 0 and solver == solveset_real/if:not isinstance(soln, (ImageSet, ConditionSet)) {lead}
one symbol's real soln, another symbol may have
corresponding complex soln.

## substitution._solve_using_known_values#for:index, eq in enumerate(eqs_in_better_order)/for:res in result/for:sym in unsolved_syms/try/if:index > 0 and solver == solveset_real/if:not isinstance(soln, (ImageSet, ConditionSet))/assign:soln/arg:eq2 {trail}
might give ValueError with Abs

## substitution._solve_using_known_values#for:index, eq in enumerate(eqs_in_better_order)/for:res in result/for:sym in unsolved_syms/try/except:(NotImplementedError, ValueError)/continue {lead}
If solveset is not able to solve equation `eq2`. Next
time we may get soln using next equation `eq2`

## substitution._solve_using_known_values#for:index, eq in enumerate(eqs_in_better_order)/for:res in result/for:sym in unsolved_syms/if:isinstance(soln, ConditionSet)/if:soln.base_set in (S.Reals, S.Complexes)/assign:not_solvable {lead}
don't do `continue` we may get soln
in terms of other symbol(s)

## substitution._solve_using_known_values#for:index, eq in enumerate(eqs_in_better_order)/for:res in result/for:sym in unsolved_syms/for:sol in soln/assign:sol, soln_imageset {lead}
sol is not a `Union` since we checked it
before this loop

## substitution._solve_using_known_values#for:index, eq in enumerate(eqs_in_better_order)/for:res in result/for:sym in unsolved_syms/for:sol in soln/if:got_symbol and any( ss in free for ss in got_symbol )/continue {lead}
sol depends on previously solved symbols
then continue

## substitution._solve_using_known_values#for:index, eq in enumerate(eqs_in_better_order)/for:res in result/for:sym in unsolved_syms/for:sol in soln/for:k, v in res.items() {lead}
put each solution in res and append the new  result
in the new result list (solution for symbol `s`)
along with old results.

## substitution._solve_using_known_values#for:index, eq in enumerate(eqs_in_better_order)/for:res in result/for:sym in unsolved_syms/for:sol in soln/for:k, v in res.items()/if:isinstance(v, Expr) and isinstance(sol, Expr)/assign:rnew[k] {lead}
if any unsolved symbol is present
Then subs known value

## substitution._solve_using_known_values#for:index, eq in enumerate(eqs_in_better_order)/for:res in result/for:sym in unsolved_syms/for:sol in soln/if:sol in soln_imageset.keys() {lead}
and add this new solution

## substitution._solve_using_known_values#for:index, eq in enumerate(eqs_in_better_order)/for:res in result/for:sym in unsolved_syms/for:sol in soln/if:sol in soln_imageset.keys()/assign:imgst {lead}
replace all lambda variables with 0.

## substitution._solve_using_known_values#for:index, eq in enumerate(eqs_in_better_order)/for:res in result/for:sym in unsolved_syms/for:sol in soln/if:delete_res/call:result.remove {lead}
deleting the `res` (a soln) since it staisfies
eq of `exclude` list

## substitution._solve_using_known_values#for:index, eq in enumerate(eqs_in_better_order)/for:res in result/for:sym in unsolved_syms/if:not not_solvable {lead}
solution got for sym

## substitution._solve_using_known_values#for:index, eq in enumerate(eqs_in_better_order)/if:newresult {lead}
next time use this new soln

## substitution._solve_using_known_values {post}
end def _solve_using_know_values()

## substitution#assign:total_conditionset~2 {lead}
If total_solveset_call is equal to total_conditionset
then solveset failed to solve all of the equations.
In this case we return a ConditionSet here.

## substitution#assign:filtered_complex {lead}
don't keep duplicate solutions

## substitution#assign:result~1 {lead}
overall result

## substitution#for:res in result/if:not res/continue {lead}
means {None : None}

## substitution#for:res in result/if:len(res) < len(all_symbols) {lead}
If length < len(all_symbols) means infinite soln.
Some or all the soln is dependent on 1 symbol.
eg. {x: y+2} then final soln {x: y+2, y: y}

## substitution#if:result_infinite/assign:result_all_variables {lead}
we have general soln
eg : [{x: -1, y : 1}, {x : -y, y: y}] then
return [{x : -y, y : y}]

## substitution#assign:result~2 {lead}
convert to ordered tuple

## substitution {post}
end of def substitution()

## _handle_positive_dimensional#assign:_symbols {lead}
substitution method where new system is groebner basis of the system

## _handle_positive_dimensional {post}
end of def _handle_positive_dimensional()

## _handle_zero_dimensional#assign:result {lead}
solve 0 dimensional poly system using `solve_poly_system`

## _handle_zero_dimensional#assign:result_update {lead}
May be some extra soln is added because
we used `unrad` in `_separate_poly_nonpoly`, so
need to check and remove if it is not a soln.

## _handle_zero_dimensional {post}
end of def _handle_zero_dimensional()

## _separate_poly_nonpoly#assign:unrad_changed {lead}
unrad_changed stores a list of expressions containing
radicals that were processed using unrad
this is useful if solutions need to be checked later.

## _separate_poly_nonpoly#for:eq in system/call:denominators.update {lead}
Store denom expressions that contain symbols

## _separate_poly_nonpoly#for:eq in system/if:isinstance(eq, Equality) {lead}
Convert equality to expression

## _separate_poly_nonpoly#for:eq in system/assign:without_radicals {lead}
try to remove sqrt and rational power

## _separate_poly_nonpoly {post}
end of def _separate_poly_nonpoly()

## _handle_poly#param:polys {post}
_handle_poly(polys, symbols) -> (poly_sol, poly_eqs)

We will return possible solution information to nonlinsolve as well as a
new system of polynomial equations to be solved if we cannot solve
everything directly here. The new system of polynomial equations will be
a lex-order Groebner basis for the original system. The lex basis
hopefully separate some of the variables and equations and give something
easier for substitution to work with.

## _handle_poly#assign:no_information {lead}
The format for representing solution sets in nonlinsolve and substitution
is a list of dicts. These are the special cases:

## _handle_poly#assign:no_information/item:{} {trail}
No equations solved yet

## _handle_poly#assign:no_solutions {trail}
The system is inconsistent and has no solutions.

## _handle_poly#assign:no_equations {lead}
If there is no need to attempt further solution of these equations then
we return no equations:

## _handle_poly#if:inexact/assign:polys {lead}
The use of Groebner over RR is likely to result incorrectly in an
inconsistent Groebner basis. So, convert any float coefficients to
Rational before computing the Groebner basis.

## _handle_poly#assign:basis {lead}
Compute a Groebner basis in grevlex order wrt the ordering given. We will
try to convert this to lex order later. Usually it seems to be more
efficient to compute a lex order basis by computing a grevlex basis and
converting to lex with fglm.

## _handle_poly#if:1 in basis {lead}

No solutions (inconsistent equations)?


## _handle_poly#if:1 in basis/assign:poly_sol {lead}
No solutions:

## _handle_poly#if:1 in basis/elif:basis.is_zero_dimensional {lead}

Finite number of solutions (zero-dimensional case)


## _handle_poly#if:1 in basis/elif:basis.is_zero_dimensional/assign:basis {lead}
Convert Groebner basis to lex ordering

## _handle_poly#if:1 in basis/elif:basis.is_zero_dimensional/if:inexact {lead}
Convert polynomial coefficients back to float before calling
solve_poly_system

## _handle_poly#if:1 in basis/elif:basis.is_zero_dimensional/try {lead}
Solve the zero-dimensional case using solve_poly_system if possible.
If some polynomials have factors that cannot be solved in radicals
then this will fail. Using solve_poly_system(..., strict=True)
ensures that we either get a complete solution set in radicals or
UnsolvableFactorError will be raised.

## _handle_poly#if:1 in basis/elif:basis.is_zero_dimensional/try/except:UnsolvableFactorError/assign:poly_sol {lead}
Failure... not fully solvable in radicals. Return the lex-order
basis for substitution to handle.

## _handle_poly#if:1 in basis/elif:basis.is_zero_dimensional/try/else/assign:poly_sol {lead}
Success! We have a finite solution set and solve_poly_system has
succeeded in finding all solutions. Return the solutions and also
an empty list of remaining equations to be solved.

## _handle_poly#if:1 in basis/else {lead}

Infinite families of solutions (positive-dimensional case)


## _handle_poly#if:1 in basis/else/assign:poly_sol {lead}
In this case the grevlex basis cannot be converted to lex using the
fglm method and also solve_poly_system cannot solve the equations. We
would like to return a lex basis but since we can't use fglm we
compute the lex basis directly here. The time required to recompute
the basis is generally significantly less than the time required by
substitution to solve the new system.

## nonlinsolve#assign:polys, polys_expr, nonpolys, denominators, unrad_changed {lead}
main code of def nonlinsolve() starts from here

## nonlinsolve#if:polys/if:poly_sol and poly_sol[0]/if:unrad_syms == poly_syms and unrad_changed/assign:poly_sol {lead}
if all the symbols have been solved by _handle_poly
and unrad has been used then check solutions

## nonlinsolve#assign:remaining {lead}
Collect together the unsolved polynomials with the non-polynomial
equations.

## nonlinsolve#assign:to_tuple {lead}
to_tuple converts a solution dictionary to a tuple containing the
value for each symbol

## nonlinsolve#if:not remaining/return {lead}
If there is nothing left to solve then return the solution from
solve_poly_system directly.

## nonlinsolve#if:not remaining/else/assign:subs_res {lead}
Here we handle:

 1. The Groebner basis if solve_poly_system failed.
 2. The Groebner basis in the positive-dimensional case.
 3. Any non-polynomial equations

If solve_poly_system did succeed then we pass those solutions in as
preliminary results.

## nonlinsolve#if:not remaining/else/if:unrad_changed {lead}
check solutions produced by substitution. Currently, checking is done for
only those solutions which have non-Set variable values.
