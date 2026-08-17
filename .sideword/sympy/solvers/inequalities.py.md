---
style: plain
---

## <module> {doc}
Tools for solving inequalities and systems of inequalities. 

## solve_univariate_inequality#if:domain.is_subset(S.Reals) is False/else/pass {trail}
continue with attempt to solve in Real domain

## solve_univariate_inequality#assign:_gen {lead}
This keeps the function independent of the assumptions about `gen`.
`solveset` makes sure this function is called only when the domain is
real.

## solve_univariate_inequality#if:expr is S.true/else/if:rv is None/try~1/assign:solns {lead}
this might raise ValueError on its own
or it might give None...

## solve_univariate_inequality#if:expr is S.true/else/if:rv is None/try~1/if:solns is None/raise:ValueError {lead}
in which case we raise ValueError

## solve_univariate_inequality#if:expr is S.true/else/if:rv is None/try~1/except:(ValueError, NotImplementedError)/raise:NotImplementedError {lead}
replace gen with generic x since it's
univariate anyway

## solve_univariate_inequality.valid#assign:v {lead}
this is used to see if gen=x satisfies the
relational by substituting it into the
expanded form and testing against 0, e.g.
if expr = x*(x + 1) < 2 then e = x*(x + 1) - 2
and expanded_e = x**2 + x - 2; the test is
whether a given value of x satisfies
x**2 + x - 2 < 0

expanded_e, expr and gen used from enclosing scope

## solve_univariate_inequality.valid#if:v.is_extended_real is False/else/raise:NotImplementedError {lead}
not comparable or couldn't be evaluated

## solve_univariate_inequality#if:expr is S.true/else/if:rv is None/try~2/assign:critical_points {lead}
remove points that are not between inf and sup of domain

## solve_univariate_inequality#if:expr is S.true/else/if:rv is None/try~2/if:all(r.is_number for r in critical_points)/else/if:sifted[None]/raise:NotImplementedError {lead}
there were some roots that weren't known
to be real

## solve_univariate_inequality#if:expr is S.true/else/if:rv is None/assign:make_real {lead}
If expr contains imaginary coefficients, only take real
values of x for which the imaginary part is 0

## solve_univariate_inequality#if:expr is S.true/else/if:rv is None/for:x in reals/if:x in singularities/else/if:x in discontinuities/else {trail}
it's a solution

## _pt {doc}
Return a point between start and end

## _pt#if:not start.is_infinite and not end.is_infinite/else/if:end.is_infinite {lead}
if possible, use a multiple of self which has
better behavior when checking assumptions than
an expression obtained by adding or subtracting 1

## _solve_inequality.classify#try {lead}
return True or False if ie evaluates when substituting s with
i else None (if unevaluated) or NaN (when there is an error
in evaluating)

## _solve_inequality#try/if:p.degree() == 0/elif:not linear and p.degree() > 1/raise:NotImplementedError {lead}
handle in except clause

## _solve_inequality#try/except:(PolynomialError, NotImplementedError)/if:not linear/assign:okoo {lead}
remove restrictions wrt +/-oo that may have been
applied when using sets to simplify the relationship

## _solve_inequality#if:rv is None/assign:e~1 {trail}
this is in expanded form

## _solve_inequality#if:rv is None/assign:rhs~1 {lead}
Do a safe inversion of e, moving non-s terms
to the rhs and dividing by a nonzero factor if
the relational is Eq/Ne; for other relationals
the sign must also be positive or negative

## _solve_inequality#if:rv is None/if:a.is_zero != False or a.is_negative == a.is_positive is None and ie.rel_op not in ('!=', '==') {lead~1}
don't divide by potential 0

## _solve_inequality#if:rv is None/if:a.is_zero != False or a.is_negative == a.is_positive is None and ie.rel_op not in ('!=', '==') {lead~2}
if sign is not known then

## _solve_inequality#if:rv is None/if:a.is_zero != False or a.is_negative == a.is_positive is None and ie.rel_op not in ('!=', '==') {trail}
reject if not Eq/Ne

## _solve_inequality#if:rv is None/assign:beginning_denoms {lead}
return conditions under which the value is
valid, too.

## _solve_inequality#if:rv is None/for:d in beginning_denoms - current_denoms/if:isinstance(c, Eq) and c.lhs == s/if:classify(rv, s, c.rhs) is S.true/call:conds.append {lead}
rv is permitting this value but it shouldn't

## _reduce_inequalities#param:inequalities {post}
helper for reduce_inequalities

## _reduce_inequalities#for:inequality in inequalities/assign:expr, rel/item:inequality.lhs {trail}
rhs is 0

## _reduce_inequalities#for:inequality in inequalities/assign:gens {lead}
check for gens using atoms which is more strict than free_symbols to
guard against EX domain which won't be handled by
reduce_rational_inequalities

## reduce_inequalities#assign:recast {lead}
make vanilla symbol real

## reduce_inequalities#assign:keep {lead}
prefilter

## reduce_inequalities#assign:rv {lead}
solve system

## reduce_inequalities#return {lead}
restore original symbols and return
