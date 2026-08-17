---
style: plain
---

## <module> {doc}

This module contains functions to:

    - solve a single equation for a single variable, in any domain either real or complex.

    - solve a system of linear equations with N variables and M equations.

    - solve a system of Non Linear Equations with N variables and M equations


## invert_real {doc}

    Inverts a real-valued function. Same as _invert, but sets
    the domain to ``S.Reals`` before inverting.
    

## _invert_real {doc}
Helper function for _invert.

## _invert_real#if:f.is_Add/assign:g, h {lead}
f = g + h

## _invert_real#if:f.is_Mul/assign:g, h {lead}
f = g*h

## _invert_real#if:f.is_Pow/if:not base_has_sym/if:base is not S.Zero/elif:g_ys.args[0] is S.One/return {lead}
special case: 0**x - 1

## _invert_complex {doc}
Helper function for _invert.

## _invert_complex#if:f.is_Add/assign:g, h {lead}
f = g + h

## _invert_complex#if:f.is_Mul/assign:g, h {lead}
f = g*h

## _domain_check#if:f.is_Atom and f.is_finite {lead}
helper for domain check

## _is_finite_with_finite_vars {doc}

    Return True if the given expression is finite. For symbols that
    don't assign a value for `complex` and/or `real`, the domain will
    be used to assign a value; symbols that don't assign a value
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

## _solve_trig {doc}
 Helper to solve trigonometric equations 

## _solve_as_poly {doc}

    Solve the equation using polynomial techniques if it already is a
    polynomial equation or, with a change of variables, can be made so.
    

## _solve_as_poly#if:result is not None/if:isinstance(result, FiniteSet)~1/if:all([s.free_symbols == set() and not isinstance(s, RootOf) for s in result]) {lead}
this is to simplify solutions like -sqrt(-I) to sqrt(2)/2
- sqrt(2)*I/2. We are not expanding for solution with free
variables because that makes the solution more complicated. For
example expand_complex(a) returns re(a) + I*im(a)

## _solve_radical {doc}
 Helper function to solve equations with radicals 

## _solve_radical#if:isinstance(result, Complement) or isinstance(result,ConditionSet)/else/assign:f_set {trail}
solutions for FiniteSet

## _solve_radical#if:isinstance(result, Complement) or isinstance(result,ConditionSet)/else/assign:c_set {trail}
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

## solve_decomposition#for:g in g_s/if:isinstance(y_s, FiniteSet)/else/if:isinstance(y_s, ImageSet)/elif:isinstance(y_s, EmptySet)/return {lead}
y_s is not in the range of g in g_s, so no solution exists
in the given domain

## _solveset {doc}
Helper for solveset to return a result from an expression
    that has already been sympify'ed and is known to contain the
    given symbol.

## _solveset#import:sympy.simplify.simplify {lead}
_check controls whether the answer is checked or not

## _solveset#if:f.is_Add/if:m not in set([S.ComplexInfinity, S.Zero, S.Infinity, S.NegativeInfinity])/assign:f {trail}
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

## _solveset#if:_check/if:isinstance(result, ConditionSet)/return {lead}
it wasn't solved or has enumerated all conditions
-- leave it alone

## _solveset#if:_check/assign:fx~1 {lead}
whittle away all but the symbol-containing core
to use this for testing

## _solveset#if:_check/if:isinstance(result, FiniteSet)/assign:result {lead}
check the result for invalid solutions

## solveset#if:symbol is None/elif:not isinstance(symbol, Symbol)/return {lead}
the xreplace will be needed if a ConditionSet is returned

## linear_eq_to_matrix {lead}
\##############################################################################
\############################### LINSOLVE #####################################
\##############################################################################

## linear_eq_to_matrix#assign:M~2 {lead}
initialise Matrix with symbols + 1 columns

## linear_eq_to_matrix#for:equation in equations/assign:coeff_list {lead}
Extract coeff of symbols

## linear_eq_to_matrix#for:equation in equations/call:coeff_list.append {lead}
append constant term (term free from symbols)

## linear_eq_to_matrix#for:equation in equations/assign:M {lead}
insert equations coeff's into rows

## linear_eq_to_matrix#call:M.row_del {lead}
delete the initialised (Ist) trivial row

## linsolve#if:symbols and hasattr(symbols[0], '__iter__') {lead}
If second argument is an iterable

## linsolve#assign:b {trail}
if we don't get b the input was bad

## linsolve#if:hasattr(system, '__iter__') {lead}
unpack system

## linsolve#if:hasattr(system, '__iter__')/if:len(system) == 2 and isinstance(system[0], Matrix) {lead}
1). (A, b)

## linsolve#if:hasattr(system, '__iter__')/if:not isinstance(system[0], Matrix) {lead}
2). (eq1, eq2, ...)

## linsolve#if:hasattr(system, '__iter__')/if:not isinstance(system[0], Matrix)/for:i, eq in enumerate(system)/try/assign:system[i] {lead}
since we are checking it, we might as well take the
expanded expr that it will give

## linsolve#if:hasattr(system, '__iter__')/elif:isinstance(system, Matrix) and not ( symbols and not isinstance(symbols, GeneratorType) and isinstance(symbols[0], Matrix))/assign:A, b {lead}
3). A augmented with b

## linsolve#try/except:ValueError/return {lead}
No solution

## linsolve#if:params {lead}
Replace free parameters with free symbols

## linsolve#if:params/if:not symbols/assign:idx {lead}
re-use the parameters but put them in order
params       [x, y, z]
free_symbols [2, 0, 4]
idx          [1, 0, 2]

## linsolve#if:params/if:not symbols/assign:replace_dict {lead}
simultaneous replacements {y: x, x: y, z: z}

## _return_conditionset {lead}
\#############################################################################
------------------------------nonlinsolve ---------------------------------#
\#############################################################################

## _return_conditionset#assign:condition_set {lead}
return conditionset

## substitution#if:all_symbols is None {lead}
By default `all_symbols` will be same as `symbols`

## substitution#assign:complements {lead}
storing complements and intersection for particular symbol

## substitution#assign:total_conditionset~1 {lead}
when total_solveset_call is equals to total_conditionset
means solvest fail to solve all the eq.

## substitution._unsolved_syms {doc}
Returns the unsolved symbol present
        in the equation `eq`.
        

## substitution._unsolved_syms {post}
end of _unsolved_syms()

## substitution#assign:eqs_in_better_order {lead}
sort such that equation with the fewest potential symbols is first.
means eq with less number of variable first in the list.

## substitution.add_intersection_complement#assign:final_result {lead}
If solveset have returned some intersection/complement
for any symbol. It will be added in final solution.

## substitution.add_intersection_complement#for:res in result/for:key_res, value_res in res.items()/assign:intersection_true {lead}
Intersection/complement is in Interval or Set.

## substitution.add_intersection_complement#for:res in result/for:key_res, value_res in res.items()/for:key_sym, value_sym in sym_set.items()/if:key_sym == key_res/if:intersection_true/assign:new_value {lead}
testcase is not added for this line(intersection)

## substitution.add_intersection_complement {post}
end of def add_intersection_complement()

## substitution._extract_main_soln {doc}
separate the Complements, Intersections, ImageSet lambda expr
            and it's base_set.
            

## substitution._extract_main_soln#if:isinstance(sol, Complement) {lead}
if there is union, then need to check
Complement, Intersection, Imageset.
Order should not be changed.

## substitution._extract_main_soln#if:isinstance(sol, Complement)/assign:complements[sym] {lead}
extract solution and complement

## substitution._extract_main_soln#if:isinstance(sol, Complement)/assign:sol {post}
complement will be added at the end
using `add_intersection_complement` method

## substitution._extract_main_soln#if:isinstance(sol, Intersection)/if:sol.args[0] != Interval(-oo, oo) {lead}
Interval/Set will be at 0th index always

## substitution._extract_main_soln#if:isinstance(sol, Intersection)/if:sol.args[0] != Interval(-oo, oo)/assign:intersections[sym] {lead}
sometimes solveset returns soln
with intersection `S.Reals`, to confirm that
soln is in `domain=S.Reals` or not. We don't consider
that intersecton.

## substitution._extract_main_soln#if:isinstance(sol, ImageSet) {lead}
after intersection and complement Imageset should
be checked.

## substitution._extract_main_soln#if:isinstance(sol, Union) {lead}
if there is union of Imageset or other in soln.
no testcase is written for this if block

## substitution._extract_main_soln#if:isinstance(sol, Union)/for:sol_arg2 in sol_args {lead}
We need in sequence so append finteset elements
and then imageset or other.

## substitution._extract_main_soln#if:isinstance(sol, Union)/for:sol_arg2 in sol_args/if:isinstance(sol_arg2, FiniteSet)/else/assign:sol {lead}
ImageSet, Intersection, complement then
append them directly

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

## substitution._append_new_soln#if:not satisfy_exclude/if:imgset_yes/elif:soln_imageset/call:_restore_imgset {lead}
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
        solver is `solveset_complex` or `solveset_real`.
        

## substitution._solve_using_known_values#assign:soln_imageset {lead}
stores imageset <expr: imageset(Lambda(n, expr), base)>.

## substitution._solve_using_known_values#for:index, eq in enumerate(eqs_in_better_order) {lead}
sort such that equation with the fewest potential symbols is first.
means eq with less variable first

## substitution._solve_using_known_values#for:index, eq in enumerate(eqs_in_better_order)/assign:imgset_yes {lead}
if imageset expr is used to solve other symbol

## substitution._solve_using_known_values#for:index, eq in enumerate(eqs_in_better_order)/for:res in result/assign:got_symbol {trail}
symbols solved in one iteration

## substitution._solve_using_known_values#for:index, eq in enumerate(eqs_in_better_order)/for:res in result/if:soln_imageset/for:key_res, value_res in res.items() {lead}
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

## substitution._solve_using_known_values#for:index, eq in enumerate(eqs_in_better_order)/for:res in result/if:depen.has(Abs) and solver == solveset_complex/continue {lead}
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
one symbol's real soln , another symbol may have
corresponding complex soln.

## substitution._solve_using_known_values#for:index, eq in enumerate(eqs_in_better_order)/for:res in result/for:sym in unsolved_syms/try/except:NotImplementedError/continue {lead}
If sovleset is not able to solve equation `eq2`. Next
time we may get soln using next equation `eq2`

## substitution._solve_using_known_values#for:index, eq in enumerate(eqs_in_better_order)/for:res in result/for:sym in unsolved_syms/if:isinstance(soln, ConditionSet)/assign:not_solvable {lead}
don't do `continue` we may get soln
in terms of other symbol(s)

## substitution._solve_using_known_values#for:index, eq in enumerate(eqs_in_better_order)/for:res in result/for:sym in unsolved_syms/for:sol in soln/assign:sol, soln_imageset {lead}
sol is not a `Union` since we checked it
before this loop

## substitution._solve_using_known_values#for:index, eq in enumerate(eqs_in_better_order)/for:res in result/for:sym in unsolved_syms/for:sol in soln/if:got_symbol and any([ ss in free for ss in got_symbol ])/continue {lead}
sol depends on previously solved symbols
then continue

## substitution._solve_using_known_values#for:index, eq in enumerate(eqs_in_better_order)/for:res in result/for:sym in unsolved_syms/for:sol in soln/for:k, v in res.items() {lead}
put each solution in res and append the new  result
in the new result list (solution for symbol `s`)
along with old results.

## substitution._solve_using_known_values#for:index, eq in enumerate(eqs_in_better_order)/for:res in result/for:sym in unsolved_syms/for:sol in soln/for:k, v in res.items()/if:isinstance(v, Expr)/assign:rnew[k] {lead}
if any unsolved symbol is present
Then subs known value

## substitution._solve_using_known_values#for:index, eq in enumerate(eqs_in_better_order)/for:res in result/for:sym in unsolved_syms/for:sol in soln/if:soln_imageset {lead}
and add this new solution

## substitution._solve_using_known_values#for:index, eq in enumerate(eqs_in_better_order)/for:res in result/for:sym in unsolved_syms/for:sol in soln/if:soln_imageset/assign:imgst {lead}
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
when `total_solveset_call` is equals to `total_conditionset`
means solvest fails to solve all the eq.
return conditionset in this case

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
eg : [{x: -1, y : 1}, {x : -y , y: y}] then
return [{x : -y, y : y}]

## substitution#if:intersections and complements/assign:result_all_variables {lead}
no testcase is added for this block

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

## _separate_poly_nonpoly#for:eq in system/call:denominators.update {lead}
Store denom expression if it contains symbol

## _separate_poly_nonpoly#for:eq in system/assign:without_radicals {lead}
try to remove sqrt and rational power

## _separate_poly_nonpoly {post}
end of def _separate_poly_nonpoly()

## nonlinsolve#assign:polys, polys_expr, nonpolys, denominators {lead}
main code of def nonlinsolve() starts from here

## nonlinsolve#if:len(symbols) == len(polys)/if:is_zero_dimensional(polys, symbols) {lead}
If all the equations in the system are poly

## nonlinsolve#if:len(symbols) == len(polys)/if:is_zero_dimensional(polys, symbols)/try {lead}
finite number of soln (Zero dimensional system)

## nonlinsolve#if:len(symbols) == len(polys)/if:is_zero_dimensional(polys, symbols)/try/except:NotImplementedError/assign:result {lead}
Right now it doesn't fail for any polynomial system of
equation. If `solve_poly_system` fails then `substitution`
method will handle it.

## nonlinsolve#if:len(symbols) == len(polys)/return {lead}
positive dimensional system

## nonlinsolve#if:len(symbols) == len(polys)/else/assign:result {lead}
If alll the equations are not polynomial.
Use `substitution` method for the system
