---
style: plain
---

## <module> {doc}

This module contain solvers for all kinds of equations:

    - algebraic or transcendental, use solve()

    - recurrence, use rsolve()

    - differential, use dsolve()

    - nonlinear (numerically), use nsolve()
      (you will need a good starting point)



## _ispow {doc}
Return True if e is a Pow or is exp.

## _simple_dens#assign:dens {lead}
when checking if a denominator is zero, we can just check the
base of powers with nonzero exponents since if the base is zero
the power will be zero, too. To keep it simple and fast, we
limit simplification to exponents that are Numbers

## _simple_dens#for:d in denoms(f, symbols)/if:d.is_Pow and d.exp.is_Number/if:d.exp.is_zero/continue {trail}
foo**0 is never 0

## checksol#if:iterable(f)/for:fi in f/assign:rv {trail}
don't return, wait to see if there's a False

## checksol#if:sol and not f.free_symbols & set(sol.keys())/return {lead}
if f(y) == 0, x=3 does not set f(y) to zero...nor does it not

## checksol#while:1/if:attempt == 0/elif:attempt == 1/if:not val.is_number/assign:_, val {lead}
there are free symbols -- simple expansion might work

## checksol#while:1/if:attempt == 0/elif:attempt == 2/assign:val {lead}
start over without the failed expanded form, possibly
with a simplified solution

## checksol#while:1/if:attempt == 0/elif:attempt == 2/if:flags.get('force', True)/assign:exval {lead}
expansion may work now, so try again and check

## checksol#while:1/if:attempt == 0/elif:attempt == 2/if:flags.get('force', True)/if:exval.is_number/assign:val {lead}
we can decide now

## checksol#while:1/if:attempt == 0/else/assign:pot {lead}
if there are no radicals and no functions then this can't be
zero anymore -- can it?

## checksol#while:1/if:attempt == 0/else/if:flags.get('force', True)/assign:val {lead}
don't do a zero check with the positive assumptions in place

## checksol#while:1/if:attempt == 0/else/assign:nz/arg:val.is_zero {post}
issue 5673: nz may be True even when False
so these are just hacks to keep a false positive
from being returned

## checksol#while:1/if:attempt == 0/else/if:nz is not None/if:val.is_number and val.has(LambertW) {lead}
HACK 1: LambertW (issue 5673)

## checksol#while:1/if:attempt == 0/else/if:nz is not None/if:val.is_number and val.has(LambertW)/return {lead}
don't eval this to verify solution since if we got here,
numerical must be False

## checksol#while:1/if:attempt == 0/else/if:nz is not None/return {lead}
add other HACKs here if necessary, otherwise we assume
the nz value is correct

## checksol#if:flags.get('warn', False) {post}
returns None if it can't conclude
TODO: improve solution testing

## failing_assumptions#return {trail}
{} or {assumption: value != desired}

## solve._sympified_list {lead}
keeping track of how f was passed since if it is a list
a dictionary of results will be returned.
\##########################################################################

## solve#if:not symbols {lead}
preprocess symbol(s)
\##########################################################################

## solve#if:not symbols/assign:symbols~1 {lead}
get symbols from equations

## solve#if:not symbols/if:len(symbols) < len(f)/for:fi in f/for:p in pot/if:isinstance(p, AppliedUndef)/assign:flags['dict'] {trail}
better show symbols

## solve#if:not symbols/if:len(symbols) < len(f)/for:fi in f/for:p in pot/if:isinstance(p, AppliedUndef)/call:pot.skip {trail}
don't go any deeper

## solve#assign:exclude {lead}
remove symbols the user is not interested in

## solve#for:i, fi in enumerate(f)~1 {lead}
preprocess equation(s)
\##########################################################################

## solve#for:i, fi in enumerate(f)~1/assign:f[i] {lead}
rewrite hyperbolics in terms of exp

## solve#for:i, fi in enumerate(f)~1/if:f[i].is_Matrix {lead}
if we have a Matrix, we need to iterate over its elements again

## solve#for:i, fi in enumerate(f)~1/assign:freei {lead}
if we can split it into real and imaginary parts then do so

## solve#for:i, fi in enumerate(f)~1/if:freei and all(s.is_real or s.is_imaginary for s in freei)/assign:had {lead}
accept as long as new re, im, arg or atan2 are not introduced

## solve#if:any(isinstance(fi, (bool, BooleanAtom)) for fi in f) {lead}
real/imag handling -----------------------------

## solve#for:i, fi in enumerate(f)~2/assign:reps {lead}
Abs

## solve#for:i, fi in enumerate(f)~2/assign:_arg {lead}
arg

## solve#for:i, fi in enumerate(f)~2/assign:f[i] {lead}
save changes

## solve#assign:irf {lead}
see if re(s) or im(s) appear

## solve#for:s in symbols/if:s.is_real or s.is_imaginary/continue {trail}
neither re(x) nor im(x) will appear

## solve#for:s in symbols/if:any(fi.has(re(s), im(s)) for fi in f) {lead}
if re(s) or im(s) appear, the auxiliary equation must be present

## solve#if:irf {post}
end of real/imag handling  -----------------------------

## solve#if:not ordered_symbols/assign:symbols {lead}
we do this to make the results returned canonical in case f
contains a system of nonlinear equations; all other cases should
be unambiguous

## solve#assign:f, symbols, swap_sym {lead}
we can solve for non-symbol entities by replacing them with Dummy symbols

## solve#assign:symset {lead}
this is needed in the next two events

## solve#assign:newf {lead}
get rid of equations that have no symbols of interest; we don't
try to solve them because the user didn't ask and they might be
hard to solve; this means that solutions may be given in terms
of the eliminated equations e.g. solve((x-y, y-3), x) -> {x: y}

## solve#for:fi in f~1/assign:ok {lead}
let the solver handle equations that..
- have no symbols but are expressions
- have symbols of interest
- have no symbols of interest but are constant
but when an expression is not constant and has no symbols of
interest, it can't change what we obtain for a solution from
the remaining equations so we don't include it; and if it's
zero it can be removed and if it's not zero, there is no
solution for the equation set as a whole

The reason for doing this filtering is to allow an answer
to be obtained to queries like solve((x - y, y), x); without
this mod the return value is []

## solve#assign:seen {lead}
mask off any Object that we aren't going to invert: Derivative,
Integral, etc... so that solving for anything that they contain will
give an implicit solution

## solve#assign:non_inverts~3 {lead}
Both xreplace and subs are needed below: xreplace to force substitution
inside Derivative, subs to handle non-straightforward substitutions

## solve#assign:floats {lead}
rationalize Floats

## solve#assign:flags['_denominators'] {lead}
capture any denominators before rewriting since
they may disappear after the rewrite, e.g. issue 14779

## solve._has_piecewise {lead}
Any embedded piecewise functions need to be brought out to the
top level so that the appropriate strategy gets selected.
However, this is necessary only if one of the piecewise
functions depends on one of the symbols we are solving for.

## solve#if:bare_f {lead}

try to get a solution
\##########################################################################

## solve#if:non_inverts {lead}

postprocessing
\##########################################################################
Restore masked-off objects

## solve#if:swap_sym {lead}
Restore original "symbols" if a dictionary is returned.
This is not necessary for
  - the single univariate equation case
    since the symbol will have been removed from the solution;
  - the nonlinear poly_system since that only supports zero-dimensional
    systems and those results come back as a list

** unless there were Derivatives with the symbols, but those were handled
   above.

## solve#if:not flags.get('dict', False) and solution and ordered_symbols and not isinstance(solution, dict) and all(isinstance(sol, dict) for sol in solution) {lead}
undo the dictionary solutions returned when the system was only partially
solved with poly-system if all symbols are present

## solve#assign:check {lead}
Get assumptions about symbols, to filter solutions.
Note that if assumptions about a solution can't be verified, it is still
returned.

## solve#if:floats and solution and flags.get('rational', None) is None {lead}
restore floats

## solve#if:check and solution {trail}
assumption checking

## solve#if:check and solution/assign:got_None {trail}
solutions for which one or more symbols gave None

## solve#if:check and solution/assign:no_False {trail}
solutions for which no symbols gave False

## solve#if:check and solution/if:isinstance(solution, tuple)/return {lead}
this has already been checked and is in as_set form

## solve#if:check and solution/if:isinstance(solution, tuple)/elif:isinstance(solution, list)/if:isinstance(solution[0], tuple)/else {trail}
list of expressions

## solve#if:check and solution/if:isinstance(solution, tuple)/elif:isinstance(solution, (Relational, And, Or))/if:warn and symbols[0].assumptions0 {post}
TODO: check also variable assumptions for inequalities

## solve#if:check and solution/if:isinstance(solution, tuple)/else/raise:TypeError {trail}
improve the checker

## solve#assign:as_dict {lead}

done
\##########################################################################

## solve#if:not as_set and isinstance(solution, list)/call:solution.sort {lead}
Make sure that a list of solutions is ordered in a canonical way.

## solve#if:not solution~1 {lead}
return a list of mappings or []

## _solve {doc}
Return a checked solution for f in terms of one or more of the
    symbols. A list should be returned except for the case when a linear
    undetermined-coefficients equation is encountered (in which case
    a dictionary is returned).

    If no method is implemented to solve the equation, a NotImplementedError
    will be raised. In the case that conversion of an expression to a Poly
    gives None a ValueError will be raised.

## _solve#if:len(symbols) != 1/if:len(ex) == 1/try/assign:soln {lead}
soln may come back as dict, list of dicts or tuples, or
tuple of symbol list and set of solution tuples

## _solve#if:len(symbols) != 1/assign:failed {lead}
find first successful solution

## _solve#if:len(symbols) != 1/for:s in symbols/if:xi == s/if:flags.get('simplify', True) {lead}
no need to check but we should simplify if desired

## _solve#if:len(symbols) != 1/for:s in symbols/if:xi == s/if:got_s and any([ss in vfree for ss in got_s])/continue {lead}
sol depends on previously solved symbols: discard it

## _solve#if:len(symbols) != 1/for:s in symbols/if:xi == s/elif:xi {trail}
there might be a non-linear solution if xi is not 0

## _solve#if:len(symbols) != 1/for:s in failed/try/for:sol in soln/if:got_s and any([ss in sol.free_symbols for ss in got_s])/continue {lead}
sol depends on previously solved symbols: discard it

## _solve#assign:flags['check'] {lead}
/!\ capture this flag then set it to False so that no checking in
recursive calls will be done; only the final answer is checked

## _solve#if:f.is_Mul {lead}
build up solutions if f is a Mul

## _solve#if:f.is_Mul/if:check/assign:dens {lead}
all solutions have been checked but now we must
check that the solutions do not set denominators
in any factor to zero

## _solve#if:f.is_Mul/assign:check {lead}
set flags for quick exit at end; solutions for each
factor were already checked and simplified

## _solve#if:f.is_Mul/elif:f.is_Piecewise/for:i, (expr, cond) in enumerate(f.args)/assign:args {lead}
the explicit condition for this expr is the current cond
and none of the previous conditions

## _solve#if:f.is_Mul/elif:f.is_Piecewise/for:i, (expr, cond) in enumerate(f.args)/for:candidate in candidates/if:candidate in result/continue {lead}
an unconditional value was already there

## _solve#if:f.is_Mul/elif:f.is_Piecewise/for:i, (expr, cond) in enumerate(f.args)/for:candidate in candidates/try/if:_eval_simpify is not None/assign:v {lead}
unconditionally take the simpification of v

## _solve#if:f.is_Mul/elif:f.is_Piecewise/for:i, (expr, cond) in enumerate(f.args)/for:candidate in candidates/try/except:TypeError/continue {lead}
incompatible type with condition(s)

## _solve#if:f.is_Mul/elif:f.is_Piecewise/assign:check {lead}
set flags for quick exit at end; solutions for each
piece were already checked and simplified

## _solve#if:f.is_Mul/else/assign:f_num, sol {lead}
first see if it really depends on symbol and whether there
is only a linear solution

## _solve#if:f.is_Mul/else/if:f_num is S.Zero or sol is S.NaN/elif:f_num.is_Symbol/if:flags.get('simplify', True) {lead}
no need to check but simplify if desired

## _solve#if:f.is_Mul/else/assign:result {trail}
no solution was obtained

## _solve#if:f.is_Mul/else/assign:msg {trail}
there is no failure message

## _solve#if:f.is_Mul/else/try {lead~1}
Poly is generally robust enough to convert anything to
a polynomial and tell us the different generators that it
contains, so we will inspect the generators identified by
polys to figure out what to do.

## _solve#if:f.is_Mul/else/try {lead~2}
try to identify a single generator that will allow us to solve this
as a polynomial, followed (perhaps) by a change of variables if the
generator is not a symbol

## _solve._as_base_q {doc}
Return (b**e, q) for x = b**(p*e/q) where p/q is the leading
            Rational of the exponent of x, e.g. exp(-2*x/3) -> (exp(x), 3)
            

## _solve._as_base_q#if:c.is_Rational and c is not S.One {trail}
c could be a Float

## _solve#if:f.is_Mul/else/if:len(gens) > 1/assign:bases, qs {lead}
If there is more than one generator, it could be that the
generators have the same base but different powers, e.g.
  >>> Poly(exp(x) + 1/exp(x))
  Poly(exp(-x) + exp(x), exp(-x), exp(x), domain='ZZ')

If unrad was not disabled then there should be no rational
exponents appearing as in
  >>> Poly(sqrt(x) + sqrt(sqrt(x)))
  Poly(sqrt(x) + x**(1/4), sqrt(x), x**(1/4), domain='ZZ')

## _solve#if:f.is_Mul/else/if:len(gens) > 1/if:len(bases) > 1 or not all(q == 1 for q in qs)/if:not other and len(funcs.intersection(trig)) > 1/if:newf != f_num/assign:flags['check']~1 {lead}
don't check the rewritten form --check
solutions in the un-rewritten form below

## _solve#if:f.is_Mul/else/if:len(gens) > 1/if:len(bases) > 1 or not all(q == 1 for q in qs)/if:result is False and funcs {lead}
just a simple case - see if replacement of single function
clears all symbol-dependent functions, e.g.
log(x) - log(log(x) - 1) - 3 can be solved even though it has
two generators.

## _solve#if:f.is_Mul/else/if:len(gens) > 1/if:len(bases) > 1 or not all(q == 1 for q in qs)/if:result is False and funcs/assign:funcs/arg:ordered(funcs)/arg:funcs {trail}
put shallowest function first

## _solve#if:f.is_Mul/else/if:len(gens) > 1/if:len(bases) > 1 or not all(q == 1 for q in qs)/if:result is False and funcs/assign:ftry {lead}
perform the substitution

## _solve#if:f.is_Mul/else/if:len(gens) > 1/if:len(bases) > 1 or not all(q == 1 for q in qs)/if:result is False and funcs/if:not ftry.has(symbol) {lead}
if no Functions left, we can proceed with usual solve

## _solve#if:f.is_Mul/else/if:len(gens) > 1/if:len(bases) > 1 or not all(q == 1 for q in qs)/else/assign:u {lead}
e.g. case where gens are exp(x), exp(-x)

## _solve._expand {lead}
this will be resolved by factor in _tsolve but we might
as well try a simple expansion here to get things in
order so something like the following will work now without
having to factor:

>>> eq = (exp(I*(-x-2))+exp(I*(x+2)))
>>> eq.subs(exp(x),y)  # fails
exp(I*(-x - 2)) + exp(I*(x + 2))
>>> eq.expand().subs(exp(x),y)  # works
y**I*exp(2*I) + y**(-I)*exp(-2*I)

## _solve#if:f.is_Mul/else/if:len(gens) > 1/elif:len(gens) == 1/assign:poly {lead}
There is only one generator that we are interested in, but
there may have been more than one generator identified by
polys (e.g. for symbols other than the one we are interested
in) so recast the poly in terms of our generator of interest.
Also use composite=True with f_num since Poly won't update
poly as documented in issue 8810.

## _solve#if:f.is_Mul/else/if:len(gens) > 1/elif:len(gens) == 1/if:not flags.pop('tsolve', False) {lead}
if we aren't on the tsolve-pass, use roots

## _solve#if:f.is_Mul/else/if:len(gens) > 1/elif:len(gens) == 1/if:not flags.pop('tsolve', False)/if:sum(soln.values()) < deg/try {lead}
e.g. roots(32*x**5 + 400*x**4 + 2032*x**3 +
           5000*x**2 + 6250*x + 3189) -> {}
so all_roots is used and RootOf instances are
returned *unless* the system is multivariate
or high-order EX domain.

## _solve#if:f.is_Mul/else/if:len(gens) > 1/elif:len(gens) == 1/if:not flags.pop('tsolve', False)/if:soln is not None/if:u != symbol/try/except:NotImplementedError/assign:soln {lead}
perhaps _tsolve can handle f_num

## _solve#if:f.is_Mul/else/if:len(gens) > 1/elif:len(gens) == 1/if:not flags.pop('tsolve', False)/if:soln is not None/if:u != symbol/else/assign:check {trail}
only dens need to be checked

## _solve#if:f.is_Mul/else/if:len(gens) > 1/elif:len(gens) == 1/if:not flags.pop('tsolve', False)/if:soln is not None/if:soln is not None/if:len(soln) > 2/assign:flags['simplify'] {lead}
if the flag wasn't set then unset it since high-order
results are quite long. Perhaps one could base this
decision on a certain critical length of the
roots. In addition, wester test M2 has an expression
whose roots can be shown to be real with the
unsimplified form of the solution whereas only one of
the simplified forms appears to be real.

## _solve#if:result is False~1 {lead}
fallback if above fails
-----------------------

## _solve#if:result is False~1/if:flags.pop('_unrad', True) {lead}
try unrad

## _solve#if:result is False~1/if:flags.pop('_unrad', True)/if:u/if:rv is not None/assign:flags['simplify'] {lead}
if the flag wasn't set then unset it since unrad results
can be quite long or of very high order

## _solve#if:result is False~1/if:flags.pop('_unrad', True)/if:u/else/pass {trail}
for coverage

## _solve#if:result is False~2 {lead}
try _tsolve

## _solve#if:result is False~2/call:flags.pop/arg:'tsolve' {trail}
allow tsolve to be used on next pass

## _solve#if:result is False~2 {post}
----------- end of fallback ----------------------------

## _solve#if:flags.get('simplify', True)/assign:flags['simplify'] {lead}
we just simplified the solution so we now set the flag to
False so the simplification doesn't happen again in checksol()

## _solve#if:checkdens/assign:dens {lead}
reject any result that makes any denom. affirmatively 0;
if in doubt, keep it

## _solve#if:check/assign:result {lead}
keep only results if the check is not False

## _solve_system#if:not polys/else/if:all(p.is_linear for p in polys)/if:flags.pop('particular', False) {lead}
returns a dictionary ({symbols: values}) or None

## _solve_system#if:not polys/else/if:all(p.is_linear for p in polys)/else/if:len(symbols) > len(polys)/for:syms in subsets(free, len(polys))/try/assign:res {lead}
returns [] or list of tuples of solutions for syms

## _solve_system#if:not polys/else/if:all(p.is_linear for p in polys)/else/if:len(symbols) > len(polys)/for:syms in subsets(free, len(polys))/try/if:res/for:r in res/for:r1 in r/if:got_s and any([ss in r1.free_symbols for ss in got_s])/assign:skip {lead}
sol depends on previously
solved symbols: discard it

## _solve_system#if:not polys/else/if:all(p.is_linear for p in polys)/else/if:len(symbols) > len(polys)/else/try/if:result/assign:result {lead}
we don't know here if the symbols provided
were given or not, so let solve resolve that.
A list of dictionaries is going to always be
returned from here.

## _solve_system._ok_syms {lead}
For each failed equation, see if we can solve for one of the
remaining symbols from that equation. If so, we update the
solution set and continue with the next failed equation,
repeating until we are done or we get an equation that can't
be solved.

## _solve_system#if:failed/assign:solved_syms/arg:solved_syms {trail}
set of symbols we have solved for

## _solve_system#if:failed/assign:legal/arg:symbols {trail}
what we are interested in

## _solve_system#if:failed/assign:u {lead}
sort so equation with the fewest potential symbols is first

## _solve_system#if:failed/assign:u {trail}
used in solution checking

## _solve_system#if:failed/for:eq in ordered(failed, lambda _: len(_ok_syms(_)))/for:r in result/assign:eq2 {lead}
update eq with everything that is known so far

## _solve_system#if:failed/for:eq in ordered(failed, lambda _: len(_ok_syms(_)))/for:r in result/if:check and r {lead}
if check is True then we see if it satisfies this
equation, otherwise we just accept it

## _solve_system#if:failed/for:eq in ordered(failed, lambda _: len(_ok_syms(_)))/for:r in result/if:check and r/if:b is not None/if:b {lead}
this solution is sufficient to know whether
it is valid or not so we either accept or
reject it, then continue

## _solve_system#if:failed/for:eq in ordered(failed, lambda _: len(_ok_syms(_)))/for:r in result/assign:ok_syms {lead}
search for a symbol amongst those available that
can be solved for

## _solve_system#if:failed/for:eq in ordered(failed, lambda _: len(_ok_syms(_)))/for:r in result/if:not ok_syms/break {trail}
skip as it's independent of desired symbols

## _solve_system#if:failed/for:eq in ordered(failed, lambda _: len(_ok_syms(_)))/for:r in result/for:s in ok_syms/for:sol in soln {lead}
put each solution in r and append the now-expanded
result in the new result list; use copy since the
solution for s in being added in-place

## _solve_system#if:failed/for:eq in ordered(failed, lambda _: len(_ok_syms(_)))/for:r in result/for:s in ok_syms/for:sol in soln/if:got_s and any([ss in sol.free_symbols for ss in got_s])/continue {lead}
sol depends on previously solved symbols: discard it

## _solve_system#if:failed/for:eq in ordered(failed, lambda _: len(_ok_syms(_)))/for:r in result/for:s in ok_syms/for:sol in soln/assign:rnew[s] {lead}
and add this new solution

## _solve_system#assign:default_simplify/arg:failed {trail}
rely on system-solvers to simplify

## _solve_system#if:flags.get('simplify', default_simplify)/assign:flags['simplify'] {trail}
don't need to do so in checksol now

## solve_linear#assign:derivs {lead}
derivatives are easy to do but tricky to analyze to see if they
are going to disallow a linear solution, so for simplicity we
just evaluate the ones that have the symbols of interest

## solve_linear#for:xi in sorted(symbols, key=default_sort_key) {trail}
canonical order

## solve_linear#for:xi in sorted(symbols, key=default_sort_key)/if:isinstance(derivs[xi], list) {lead}
if there are derivatives in this var, calculate them now

## solve_linear#for:xi in sorted(symbols, key=default_sort_key)/assign:free {lead}
dnewn_dxi can be nonzero if it survives differentation by any
of its free symbols

## solve_linear#for:xi in sorted(symbols, key=default_sort_key)/if:dnewn_dxi and (not free or any(dnewn_dxi.diff(s) for s in free))/if:xi not in dnewn_dxi.free_symbols/if:not any(checksol(di, {xi: vi}, minimal=True) is True for di in dens)/assign:irep {lead}
simplify any trivial integral

## solve_linear#for:xi in sorted(symbols, key=default_sort_key)/if:dnewn_dxi and (not free or any(dnewn_dxi.diff(s) for s in free))/if:xi not in dnewn_dxi.free_symbols/if:not any(checksol(di, {xi: vi}, minimal=True) is True for di in dens)/assign:vi {lead}
do a slight bit of simplification

## solve_linear#if:n.is_Symbol {trail}
no solution for this symbol was found

## minsolve_linear_system {doc}

    Find a particular solution to a linear system.

    In particular, try to find a solution with the minimal possible number
    of non-zero variables using a naive algorithm with exponential complexity.
    If ``quick=True``, a heuristic is used.
    

## minsolve_linear_system#assign:s0 {lead}
Check if there are any non-zero solutions at all

## minsolve_linear_system#if:quick/assign:s {lead}
We just solve the system and try to heuristically find a nice
solution.

## minsolve_linear_system#if:quick/while:s/assign:k {lead}
NOTE sort by default_sort_key to get deterministic result

## minsolve_linear_system#if:quick/else/import:itertools {lead}
We try to select n variables which we want to be non-zero.
All others will be assumed zero. We try to solve the modified system.
If there is a non-trivial solution, just set the free variables to
one. If we do this for increasing n, trying all combinations of
variables, we will find an optimal solution.
We speed up slightly by starting at one less than the number of
variables the quick method manages.

## solve_linear_system#if:system.rows == system.cols - 1 == len(symbols)/try/assign:inv {lead}
well behaved n-equations and n-unknowns

## solve_linear_system#if:system.rows == system.cols - 1 == len(symbols)/try/if:not all(i.is_zero for i in rv.values())/return {lead}
non-trivial solution

## solve_linear_system#assign:i, m/item:0 {trail}
don't count augmentation

## solve_linear_system#while:i < matrix.rows/if:i == m/if:any(matrix[i:, m]) {lead}
an overdetermined system

## solve_linear_system#while:i < matrix.rows/if:i == m/if:any(matrix[i:, m])/return {trail}
no solutions

## solve_linear_system#while:i < matrix.rows/if:i == m/if:any(matrix[i:, m])/else/assign:matrix {lead}
remove trailing rows

## solve_linear_system#while:i < matrix.rows/if:not matrix[i, i]/for:k in range(i + 1, m) {lead}
there is no pivot in current column
so try to find one in other columns

## solve_linear_system#while:i < matrix.rows/if:not matrix[i, i]/for:k in range(i + 1, m)/else/if:matrix[i, m]/if:not matrix[i, m].free_symbols {lead}
We need to know if this is always zero or not. We
assume that if there are free symbols that it is not
identically zero (or that there is more than one way
to make this zero). Otherwise, if there are none, this
is a constant and we assume that it does not simplify
to zero XXX are there better (fast) ways to test this?
The .equals(0) method could be used but that can be
slow; numerical testing is prone to errors of scaling.

## solve_linear_system#while:i < matrix.rows/if:not matrix[i, i]/for:k in range(i + 1, m)/else/if:matrix[i, m]/if:not matrix[i, m].free_symbols/return {trail}
no solution

## solve_linear_system#while:i < matrix.rows/if:not matrix[i, i]/for:k in range(i + 1, m)/else/if:matrix[i, m]/assign:nrows {lead}
A row of zeros with a non-zero rhs can only be accepted
if there is another equivalent row. Any such rows will
be deleted.

## solve_linear_system#while:i < matrix.rows/if:not matrix[i, i]/for:k in range(i + 1, m)/else/if:matrix[i, m]/while:j < matrix.rows/assign:rowj {lead}
do we need to see if the rhs of j
is a constant multiple of i's rhs?

## solve_linear_system#while:i < matrix.rows/if:not matrix[i, i]/for:k in range(i + 1, m)/else/if:matrix[i, m]/if:nrows == matrix.rows/return {lead}
no solution

## solve_linear_system#while:i < matrix.rows/if:not matrix[i, i]/for:k in range(i + 1, m)/else/call:matrix.row_del {lead}
zero row or was a linear combination of
other rows or was a row with a symbolic
expression that matched other rows, e.g. [0, 0, x - y]
so now we can safely skip it

## solve_linear_system#while:i < matrix.rows/if:not matrix[i, i]/for:k in range(i + 1, m)/else/if:not matrix/return {lead}
every choice of variable values is a solution
so we return an empty dict instead of None

## solve_linear_system#while:i < matrix.rows/if:not matrix[i, i]/assign:syms[i], syms[k] {lead}
we want to change the order of columns so
the order of variables must also change

## solve_linear_system#while:i < matrix.rows/call:matrix.row_op {lead}
divide all elements in the current row by the pivot

## solve_linear_system#while:i < matrix.rows/for:k in range(i + 1, matrix.rows)/if:matrix[k, i]/call:matrix.row_op {lead}
subtract from the current row the row containing
pivot and multiplied by extracted coefficient

## solve_linear_system#if:len(syms) == matrix.rows {lead}
if there weren't any problems, augmented matrix is now
in row-echelon form so we can check how many solutions
there are and extract them using back substitution

## solve_linear_system#if:len(syms) == matrix.rows/assign:k, solutions {lead}
this system is Cramer equivalent so there is
exactly one solution to this system of equations

## solve_linear_system#if:len(syms) == matrix.rows/while:k >= 0/for:j in range(k + 1, m) {lead}
run back-substitution for variables

## solve_linear_system#if:len(syms) == matrix.rows/elif:len(syms) > matrix.rows/assign:k, solutions {lead}
this system will have infinite number of solutions
dependent on exactly len(syms) - i parameters

## solve_linear_system#if:len(syms) == matrix.rows/elif:len(syms) > matrix.rows/while:k >= 0/for:j in range(k + 1, i) {lead}
run back-substitution for variables

## solve_linear_system#if:len(syms) == matrix.rows/elif:len(syms) > matrix.rows/while:k >= 0/for:j in range(i, m) {lead}
run back-substitution for parameters

## solve_linear_system#if:len(syms) == matrix.rows/else/return {trail}
no solutions

## solve_undetermined_coeffs#if:isinstance(equ, Equality)/assign:equ {lead}
got equation, so move all the
terms to the left hand side

## solve_undetermined_coeffs#if:not any(equ.has(sym) for equ in system)/return {lead}
consecutive powers in the input expressions have
been successfully collected, so solve remaining
system using Gaussian elimination algorithm

## solve_undetermined_coeffs#if:not any(equ.has(sym) for equ in system)/else/return {trail}
no solutions

## det_perm {doc}
Return the det(``M``) by using permutations to select factors.
    For size larger than 8 the number of permutations becomes prohibitively
    large, or if there are no symbols in the matrix, it is better to use the
    standard determinant routines, e.g. `M.det()`.

    See Also
    ========
    det_minor
    det_quick
    

## det_perm#for:perm in generate_bell(n)/assign:term/arg:*fac {trail}
disaster with unevaluated Mul -- takes forever for n=7

## det_minor {doc}
Return the ``det(M)`` computed from minors without
    introducing new nesting in products.

    See Also
    ========
    det_perm
    det_quick
    

## det_quick {doc}
Return ``det(M)`` assuming that either
    there are lots of zeros or the size of the matrix
    is small. If this assumption is not met, then the normal
    Matrix.det function will be used with method = ``method``.

    See Also
    ========
    det_minor
    det_perm
    

## inv_quick {doc}
Return the inverse of ``M``, assuming that either
    there are lots of zeros or the size of the matrix
    is small.
    

## multi_inverses {lead}
these are functions that have multiple inverse values per period

## _tsolve#try/if:lhs.is_Add/assign:f {lead}
it's time to try factoring; powdenest is used
to try get powers in standard form for better factoring

## _tsolve#try/if:lhs.is_Add/elif:lhs.is_Pow/if:any(t.is_Dummy for t in rhs.free_symbols) {lead}
_tsolve calls this with Dummy before passing the actual number in.

## _tsolve#try/if:lhs.is_Add/elif:lhs.is_Pow/if:any(t.is_Dummy for t in rhs.free_symbols)/raise:NotImplementedError {trail}
_tsolve will call here again...

## _tsolve#try/if:lhs.is_Add/elif:lhs.is_Pow/if:not rhs {lead}
a ** g(x) == 0

## _tsolve#try/if:lhs.is_Add/elif:lhs.is_Pow/if:not rhs/assign:sol_base {lead}
f(x)**g(x) only has solutions where f(x) == 0 and g(x) != 0 at
the same place

## _tsolve#try/if:lhs.is_Add/elif:lhs.is_Pow/if:not lhs.base.has(sym) {lead}
a ** g(x) == b

## _tsolve#try/if:lhs.is_Add/elif:lhs.is_Pow/if:not lhs.base.has(sym)/if:lhs.base == rhs.as_base_exp()[0] {lead}
Gets most solutions...

## _tsolve#try/if:lhs.is_Add/elif:lhs.is_Pow/if:not lhs.base.has(sym)/if:lhs.base == rhs.as_base_exp()[0]/assign:sol {lead}
handles case when bases are equal

## _tsolve#try/if:lhs.is_Add/elif:lhs.is_Pow/if:not lhs.base.has(sym)/if:lhs.base == rhs.as_base_exp()[0]/else/assign:sol {lead}
handles cases when bases are not equal and exp
may or may not be equal

## _tsolve.equal {lead}
Check for duplicate solutions

## _tsolve#try/if:lhs.is_Add/elif:lhs.is_Pow/if:not lhs.base.has(sym)/assign:e_rat~1 {lead}
Guess a rational exponent

## _tsolve#try/if:lhs.is_Add/elif:lhs.is_Pow/if:not lhs.base.has(sym)/else {lead}
f(x) ** g(x) == c

## _tsolve#try/if:lhs.is_Add/elif:lhs.is_Pow/if:not lhs.base.has(sym)/else/assign:check {lead}
Collect possible solutions and check with subtitution later.

## _tsolve#try/if:lhs.is_Add/elif:lhs.is_Pow/if:not lhs.base.has(sym)/else/if:rhs == 1/call:check.extend~1 {lead}
f(x) ** g(x) = 1 -- g(x)=0 or f(x)=+-1

## _tsolve#try/if:lhs.is_Add/elif:lhs.is_Pow/if:not lhs.base.has(sym)/else/if:rhs == 1/elif:rhs.is_Rational/for:d in (i for i in divisors(abs(rhs.p)) if i != 1)/if:not t/continue {trail}
rhs.p != d**b

## _tsolve#try/if:lhs.is_Add/elif:lhs.is_Function and len(lhs.args) == 1/if:lhs.func in multi_inverses/assign:soln {lead}
sin(x) = 1/3 -> x - asin(1/3) & x - (pi - asin(1/3))

## _tsolve#if:flags.pop('bivariate', True) {lead}
maybe it is a lambert pattern

## _tsolve#if:flags.pop('bivariate', True)/assign:g {lead}
lambert forms may need some help being recognized, e.g. changing
2**(3*x) + x**3*log(2)**3 + 3*x**2*log(2)**2 + 3*x*log(2) + 1
to 2**(3*x) + (x*log(2) + 1)**3

## _tsolve#if:flags.pop('bivariate', True)/if:lhs.has(sym)/try/except:NotImplementedError/if:len(g) == 2 {lead}
maybe it's a convoluted function

## _tsolve#if:flags.pop('force', True)/if:pos.has(u)/else/pass {trail}
here for coverage

## _tsolve#return {trail}
here for coverage

## nsolve#decorator:conserve_mpmath_dps {lead}
TODO: option for calculating J numerically

## nsolve#if:'method' in kwargs {lead}
there are several other SymPy functions that use method= so
guard against that here

## nsolve#assign:as_dict {lead}
keyword argument to return result as a dictionary

## nsolve#if:len(args) == 3 {lead}
interpret arguments

## nsolve#if:not isinstance(f, Matrix)/if:isinstance(f, Equality) {lead}
assume it's a sympy expression

## nsolve#if:not isinstance(f, Matrix)/assign:f {lead}
the function is much better behaved if there is no denominator
but sending the numerator is left to the user since sometimes
the function is better behaved when the denominator is present
e.g., issue 11768

## nsolve#assign:J~1 {lead}
derive Jacobian

## nsolve#assign:f {lead}
create functions

## nsolve#assign:x {lead}
solve the system numerically

## _invert#if:eq.args/assign:eq {lead}
make sure we are working with flat eq

## _invert#while:True/while:True/if:lhs.is_Add {lead}
dep + indep == rhs

## _invert#while:True/while:True/if:lhs.is_Add/if:indep is S.Zero {lead}
this indicates we have done it all

## _invert#while:True/while:True/if:lhs.is_Add/else {lead}
dep * indep == rhs

## _invert#while:True/while:True/if:lhs.is_Add/else/if:indep is S.One {lead}
this indicates we have done it all

## _invert#while:True/if:lhs.is_Add {lead}
collect like-terms in symbols

## _invert#while:True/if:lhs.is_Add and not rhs and len(lhs.args) == 2 and not lhs.is_polynomial(*symbols) {lead}
if it's a two-term Add with rhs = 0 and two powers we can get the
dependent terms together, e.g. 3*f(x) + 2*g(x) -> f(x)/g(x) = -2/3

## _invert#while:True/if:lhs.is_Add and not rhs and len(lhs.args) == 2 and not lhs.is_polynomial(*symbols)/if:any(_ispow(i) for i in (ad, bd))/if:a_base == b_base/assign:lhs {lead}
a = -b

## _invert#while:True/if:lhs.is_Add and not rhs and len(lhs.args) == 2 and not lhs.is_polynomial(*symbols)/if:any(_ispow(i) for i in (ad, bd))/elif:ai == -bi/if:isinstance(ad, Function) and ad.func == bd.func/if:len(ad.args) == len(bd.args) == 1/elif:len(ad.args) == len(bd.args)/raise:NotImplementedError {lead}
should be able to solve
f(x, y) - f(2 - x, 0) == 0 -> x == 1

## _invert#while:True/if:lhs.is_Function/if:hasattr(lhs, 'inverse') and len(lhs.args) == 1/assign:rhs {lead}
                   -1
f(x) = g  ->  x = f  (g)

/!\ inverse should not be defined if there are multiple values
for the function -- these are handled in _tsolve


## _invert#while:True/if:lhs.is_Function/if:hasattr(lhs, 'inverse') and len(lhs.args) == 1/elif:lhs.func == rhs.func/if:len(lhs.args) == len(rhs.args) == 1/elif:len(lhs.args) == len(rhs.args)/raise:NotImplementedError {lead}
should be able to solve
f(x, y) == f(2, 3) -> x == 2
f(x, x + y) == f(2, 3) -> x == 2

## _invert#while:True/if:lhs.is_Pow and ( lhs.exp.is_Integer and dointpow or not lhs.exp.is_Integer and len(symbols) > 1 and len(lhs.base.free_symbols & set(symbols)) > 1) {lead}
base**a = b -> base = b**(1/a) if
   a is an Integer and dointpow=True (this gives real branch of root)
   a is not an Integer and the equation is multivariate and the
     base has more than 1 symbol in it
The rationale for this is that right now the multi-system solvers
doesn't try to resolve generators to see, for example, if the whole
system is written in terms of sqrt(x + y) so it will just fail, so we
do that step here.

## unrad._cov#if:cov/assign:oldp, olde {lead}
XXX - uncovered

## unrad._canonical#if:cov/assign:p, e {lead}
change symbol to vanilla so no solutions are eliminated

## unrad._canonical#assign:eq {lead}
remove constants and powers of factors since these don't change
the location of the root; XXX should factor or factor_terms be used?

## unrad._canonical#if:eq.is_Mul/assign:eq/arg:*args {trail}
leave as Mul for more efficient solving

## unrad._canonical#assign:free {lead}
make the sign canonical

## unrad._Q#assign:c {lead}
return leading Rational of denominator of Pow's exponent

## unrad._take {lead}
define the _take method that will determine whether a term is of interest

## unrad._take#for:pow in Mul.make_args(d) {lead}
return True if coefficient of any factor's exponent's den is not 1

## unrad#assign:eq~1 {lead}
preconditioning

## unrad#if:all(_Q(g) == 1 for g in gens) {lead}
check for trivial case
- already a polynomial in integer powers

## unrad#if:any(g.as_base_exp()[1].has(*syms) for g in gens) {lead}
- an exponent has a symbol of interest (don't handle)

## unrad._rads_bases_lcm#assign:lcm {lead}
if all the bases are the same or all the radicals are in one
term, `lcm` will be the lcm of the denominators of the
exponents of the radicals

## unrad#assign:newsyms {lead}
only keep in syms symbols that actually appear in radicals;
and update gens

## unrad#assign:drad {lead}
get terms together that have common generators

## unrad#assign:rterms~3 {lead}
the output will depend on the order terms are processed, so
make it canonical quickly

## unrad#assign:ok {trail}
we don't have a solution yet

## unrad#if:len(rterms) == 1 and not (rterms[0].is_Add and lcm > 2)/else/if:len(bases) == 1/else/assign:gens {lead}
no longer consider integer powers as generators

## unrad#if:len(rterms) == 1 and not (rterms[0].is_Add and lcm > 2)/else/if:len(rterms) == 2/if:not others/elif:not log(lcm, 2).is_Integer/assign:r0, r1 {lead}
the lcm-is-power-of-two case is handled below

## unrad#if:len(rterms) == 1 and not (rterms[0].is_Add and lcm > 2)/else/if:len(rterms) == 2/elif:len(rterms) == 3/assign:info {lead}
two cube roots and another with order less than 5
(so an analytical solution can be found) or a base
that matches one of the cube root bases

## unrad#if:len(rterms) == 1 and not (rterms[0].is_Add and lcm > 2)/else/if:len(rterms) == 2/elif:len(rterms) == 3/if:info[0][LCM] == info[1][LCM] == 3/if:info[1][BASES] == info[2][BASES]/elif:info[2][LCM] < 5/assign:a, b, c, d, A, B {lead}
a*root(A, 3) + b*root(B, 3) + others = c

## unrad#if:len(rterms) == 1 and not (rterms[0].is_Add and lcm > 2)/else/if:len(rterms) == 2/elif:len(rterms) == 3/if:info[0][LCM] == info[1][LCM] == 3/if:info[1][BASES] == info[2][BASES]/elif:info[2][LCM] < 5/assign:zz {lead}
zz represents the unraded expression into which the
specifics for this case are substituted

## unrad#if:len(rterms) == 1 and not (rterms[0].is_Add and lcm > 2)/else/if:not ok {lead}
handle power-of-2 cases

## unrad#if:len(rterms) == 1 and not (rterms[0].is_Add and lcm > 2)/else/if:not ok/if:log(lcm, 2).is_Integer and (not others and len(rterms) == 4 or len(rterms) < 4)/if:len(rterms) == 4/assign:r0, r1, r2, r3 {lead}
(r0+r1)**2 - (r2+r3)**2

## unrad#if:len(rterms) == 1 and not (rterms[0].is_Add and lcm > 2)/else/if:not ok/if:log(lcm, 2).is_Integer and (not others and len(rterms) == 4 or len(rterms) < 4)/if:len(rterms) == 4/elif:len(rterms) == 3/assign:r0, r1, r2 {lead}
(r1+r2)**2 - (r0+others)**2

## unrad#if:len(rterms) == 1 and not (rterms[0].is_Add and lcm > 2)/else/if:not ok/if:log(lcm, 2).is_Integer and (not others and len(rterms) == 4 or len(rterms) < 4)/if:len(rterms) == 4/elif:len(rterms) == 2/assign:r0, r1 {lead}
r0**2 - (r1+others)**2

## unrad#assign:rpt {trail}
XXX how many repeats with others unchanging is enough?
