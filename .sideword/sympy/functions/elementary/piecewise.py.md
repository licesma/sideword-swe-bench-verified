---
style: plain
---

## Undefined {trail}
Piecewise()

## ExprCondPair {doc}
Represents an expression, condition pair.

## ExprCondPair.expr {doc}

        Returns the expression of this pair.
        

## ExprCondPair.cond {doc}

        Returns the condition of this pair.
        

## Piecewise.__new__#assign:newargs {lead}
(Try to) sympify args first

## Piecewise.__new__#for:ec in args/assign:pair {lead}
ec could be a ExprCondPair or a tuple

## Piecewise.eval {doc}
Either return a modified version of the args or, if no
        modifications were made, return None.

        Modifications that are made here:
        1) relationals are made canonical
        2) any False conditions are dropped
        3) any repeat of a previous condition is ignored
        3) any args past one with a true condition are dropped

        If there are no args left, nan will be returned.
        If there is a single arg with a True condition, its
        corresponding expression will be returned.
        

## Piecewise.eval#assign:newargs {trail}
the unevaluated conditions

## Piecewise.eval#assign:current_cond {trail}
the conditions up to a given e, c pair

## Piecewise.eval#assign:args {lead}
make conditions canonical

## Piecewise.eval#for:e, c in _args/if:not c.is_Atom and not isinstance(c, Relational)/if:len(free) == 1/if:len(funcs) == 1 and len( c.xreplace({list(funcs)[0]: Dummy()} ).free_symbols) == 1/assign:free {lead}
we can treat function like a symbol

## Piecewise.eval#for:e, c in _args/if:not c.is_Atom and not isinstance(c, Relational)/if:len(free) == 1/try/else/for:i in c.atoms(Relational)/if:ic.rhs in (S.Infinity, S.NegativeInfinity)/if:not _c.has(ic.rhs)/assign:reps[i] {lead}
don't accept introduction of
new Relationals with +/-oo

## Piecewise.eval#for:expr, cond in args/if:isinstance(expr, Piecewise) {lead}
Check here if expr is a Piecewise and collapse if one of
the conds in expr matches cond. This allows the collapsing
of Piecewise((Piecewise((x,x<0)),x<0)) to Piecewise((x,x<0)).
This is important when using piecewise_fold to simplify
multiple Piecewise instances having the same conds.
Eventually, this code should be able to collapse Piecewise's
having different intervals, but this will probably require
using the new assumptions.

## Piecewise.eval#for:expr, cond in args/if:isinstance(expr, Piecewise)/for:i, (e, c) in enumerate(expr.args)/if:c in current_cond/continue {lead}
this would already have triggered

## Piecewise.eval#for:expr, cond in args/if:isinstance(expr, Piecewise)/for:i, (e, c) in enumerate(expr.args)/if:c == cond/if:c != True/if:unmatching {lead}
nothing past this condition will ever
trigger and only those args before this
that didn't match a previous condition
could possibly trigger

## Piecewise.eval#for:expr, cond in args/assign:got {lead}
check for condition repeats

## Piecewise.eval#for:expr, cond in args/for:i in ([cond] + (list(cond.args) if isinstance(cond, And) else []) {lead}
-- if an And contains a condition that was
   already encountered, then the And will be
   False: if the previous condition was False
   then the And will be False and if the previous
   condition is True then then we wouldn't get to
   this point. In either case, we can skip this condition.

## Piecewise.eval#for:expr, cond in args/if:isinstance(cond, And) {lead}
-- if not(c) is already in current_cond then c is
   a redundant condition in an And. This does not
   apply to Or, however: (e1, c), (e2, Or(~c, d))
   is not (e1, c), (e2, d) because if c and d are
   both False this would give no results when the
   true answer should be (e2, True)

## Piecewise.eval#for:expr, cond in args/if:newargs {lead}
collect successive e,c pairs when exprs or cond match

## Piecewise.eval#assign:missing {lead}
some conditions may have been redundant

## Piecewise.eval#assign:same {lead}
some conditions may have changed

## Piecewise.eval#if:not newargs {lead}
if either change happened we return the expr with the
updated args

## Piecewise.doit {doc}

        Evaluate this piecewise function.
        

## Piecewise._eval_simplify#for:i, (expr, cond) in enumerate(args)/if:isinstance(cond, And) {lead}
try to simplify conditions and the expression for
equalities that are part of the condition, e.g.
Piecewise((n, And(Eq(n,0), Eq(n + m, 0))), (1, True))
-> Piecewise((0, And(Eq(n, 0), Eq(m, 0))), (1, True))

## Piecewise._eval_simplify#for:i, (expr, cond) in enumerate(args)/if:eqs/for:j, e in enumerate(eqs)/if:_blessed(e) {lead}
these blessed lhs objects behave like Symbols
and the rhs are simple replacements for the "symbols"

## Piecewise._eval_simplify#assign:prevexpr {lead}
See if expressions valid for an Equal expression happens to evaluate
to the same function as in the next piecewise segment, see:
https://github.com/sympy/sympy/issues/8458

## Piecewise._eval_simplify#for:i, (expr, cond) in reversed(list(enumerate(args)))/if:prevexpr is not None/if:eqs and not other/for:e in eqs/if:_blessed(e) {lead}
these blessed lhs objects behave like Symbols
and the rhs are simple replacements for the "symbols"

## Piecewise._eval_simplify#for:i, (expr, cond) in reversed(list(enumerate(args)))/if:prevexpr is not None/if:_prevexpr == _expr {lead}
Did it evaluate to the same?

## Piecewise._eval_simplify#for:i, (expr, cond) in reversed(list(enumerate(args)))/if:prevexpr is not None/if:_prevexpr == _expr/assign:args[i] {lead}
Set the expression for the Not equal section to the same
as the next. These will be merged when creating the new
Piecewise

## Piecewise._eval_simplify#for:i, (expr, cond) in reversed(list(enumerate(args)))/if:prevexpr is not None/if:_prevexpr == _expr/else/assign:prevexpr {lead}
Update the expression that we compare against

## Piecewise._handle_irel {doc}
Return either None (if the conditions of self depend only on x) else
        a Piecewise expression whose expressions (handled by the handler that
        was passed) are paired with the governing x-independent relationals,
        e.g. Piecewise((A, a(x) & b(y)), (B, c(x) | c(y)) ->
        Piecewise(
            (handler(Piecewise((A, a(x) & True), (B, c(x) | True)), b(y) & c(y)),
            (handler(Piecewise((A, a(x) & True), (B, c(x) | False)), b(y)),
            (handler(Piecewise((A, a(x) & False), (B, c(x) | True)), c(y)),
            (handler(Piecewise((A, a(x) & False), (B, c(x) | False)), True))
        

## Piecewise._handle_irel#assign:rel {lead}
identify governing relationals

## Piecewise._handle_irel#if:irel/for:truth in product((1, 0), repeat=len(irel))/if:1 not in truth {lead}
only store the true conditions since the false are implied
when they appear lower in the Piecewise args

## Piecewise._handle_irel#if:irel/for:truth in product((1, 0), repeat=len(irel))/if:1 not in truth/assign:cond {trail}
flag this one so it doesn't get combined

## Piecewise._handle_irel#if:irel/for:truth in product((1, 0), repeat=len(irel))/if:1 not in truth/else/if:len(free) == 1/try/assign:t/arg:andargs {post}
ValueError when there are potentially
nonvanishing imaginary parts

## Piecewise._handle_irel#if:irel/for:truth in product((1, 0), repeat=len(irel))/if:1 not in truth/else/if:len(free) == 1/try/except:(ValueError, NotImplementedError)/assign:t {lead}
at least isolate free symbol on left

## Piecewise._handle_irel#if:irel/for:truth in product((1, 0), repeat=len(irel))/if:1 not in truth/else/if:t is S.false/continue {trail}
an impossible combination

## Piecewise._handle_irel#if:irel/for:truth in product((1, 0), repeat=len(irel))/if:cond is not None {lead}
the ec pairs are being collected since all possibilities
are being enumerated, but don't put the last one in since
its expr might match a previous expression and it
must appear last in the args

## Piecewise._handle_irel#if:irel/for:truth in product((1, 0), repeat=len(irel))/if:cond is not None/call:exprinorder.append {lead}
but since we only store the true conditions we must maintain
the order so that the expression with the most true values
comes first

## Piecewise._handle_irel#if:irel/for:k in args {lead}
convert collected conditions as args of Or

## Piecewise._handle_irel#if:irel/assign:args~2 {lead}
take them in the order obtained

## Piecewise._handle_irel#if:irel/call:args.append {lead}
add in the last arg

## Piecewise._handle_irel#if:irel/assign:trues {lead}
if any condition reduced to True, it needs to go last
and there should only be one of them or else the exprs
should agree

## Piecewise._handle_irel#if:irel/if:not trues/assign:e, c {lead}
make the last one True since all cases were enumerated

## Piecewise._eval_integral#try {lead}
handle a Piecewise from -oo to oo with and no x-independent relationals
-----------------------------------------------------------------------

## Piecewise._eval_integral#try/except:NotImplementedError/return/arg:self {trail}
unevaluated

## Piecewise._eval_integral#for:k, p in enumerate(pieces)/if:p == (-oo, oo)/for:j, (a, b, i) in enumerate(done) {lead}
all undone intervals will get this key

## Piecewise._eval_integral#for:k, p in enumerate(pieces)/if:p == (-oo, oo)/break {trail}
nothing else to consider

## Piecewise._eval_integral#if:any(i == -1 for (a, b, i) in done) {lead}
append an arg if there is a hole so a reference to
argument -1 will give Undefined

## Piecewise._eval_integral#assign:args {lead}
return the sum of the intervals

## Piecewise._eval_integral#for:a, b, i in done/if:b is S.Infinity {lead}
see if we know whether b is contained in original
condition

## Piecewise._eval_interval {doc}
Evaluates the function along the sym in a given interval [a, b]

## Piecewise._eval_interval#import:sympy.core.symbol {lead}
FIXME: Currently complex intervals are not supported.  A possible
replacement algorithm, discussed in issue 5227, can be found in the
following papers;
    http://portal.acm.org/citation.cfm?id=281649
    http://citeseerx.ist.psu.edu/viewdoc/download?doi=10.1.1.70.4127&rep=rep1&type=pdf

## Piecewise._eval_interval#if:a is None or b is None/return {lead}
In this case, it is just simple substitution

## Piecewise._eval_interval#if:_first {trail}
get only x-dependent relationals

## Piecewise._eval_interval#if:_first/if:(lo < hi) is S.true or ( hi is S.Infinity or lo is S.NegativeInfinity)/else/if:a == _a and b == _b/assign:neg, pos {lead}
it's purely symbolic so just swap lo and hi and
change the sign to get the value for when lo > hi

## Piecewise._eval_interval#if:_first/if:(lo < hi) is S.true or ( hi is S.Infinity or lo is S.NegativeInfinity)/else/if:a == _a and b == _b/else/assign:neg, pos {lead}
at least one of the bounds was comparable, so allow
_eval_interval to use that information when computing
the interval with lo and hi reversed

## Piecewise._eval_interval#if:_first/if:(lo < hi) is S.true or ( hi is S.Infinity or lo is S.NegativeInfinity)/else/assign:p {lead}
allow simplification based on ordering of lo and hi

## Piecewise._eval_interval#if:_first/if:(lo < hi) is S.true or ( hi is S.Infinity or lo is S.NegativeInfinity)/else/if:a == _a {lead}
assemble return expression; make the first condition be Lt
b/c then the first expression will look the same whether
the lo or hi limit is symbolic

## Piecewise._eval_interval#if:_first/if:(lo < hi) is S.true or ( hi is S.Infinity or lo is S.NegativeInfinity)/else/if:a == _a {trail}
the lower limit was symbolic

## Piecewise._eval_interval#try {lead}
handle a Piecewise with lo <= hi and no x-independent relationals
-----------------------------------------------------------------

## Piecewise._eval_interval#try/except:NotImplementedError/return {lead}
not being able to do the interval of f(x) can
be stated as not being able to do the integral
of f'(x) over the same range

## Piecewise._eval_interval#try/except:NotImplementedError/return/arg:self.diff(x)/arg:x {trail}
unevaluated

## Piecewise._eval_interval#for:k, p in enumerate(pieces)/if:p[:2] == (-oo, oo)/for:j, (a, b, i) in enumerate(done) {lead}
all undone intervals will get this key

## Piecewise._eval_interval#for:k, p in enumerate(pieces)/if:p[:2] == (-oo, oo)/break {trail}
nothing else to consider

## Piecewise._eval_interval#assign:sum {lead}
return the sum of the intervals

## Piecewise._eval_interval#for:a, b, i in done/if:i == -1/return {lead}
TODO simplify hi <= upto

## Piecewise._intervals {doc}
Return a list of unique tuples, (a, b, e, i), where a and b
        are the lower and upper bounds in which the expression e of
        argument i in self is defined and a < b (when involving
        numbers) or a <= b when involving symbols.

        If there are any relationals not involving sym, or any
        relational cannot be solved for sym, NotImplementedError is
        raised. The calling routine should have removed such
        relationals before calling this routine.

        The evaluated conditions will be returned as ranges.
        Discontinuous ranges will be returned separately with
        identical expressions. The first condition that evaluates to
        True will be returned as the last tuple with a, b = -oo, oo.
        

## Piecewise._intervals._solve_relational#if:isinstance(rv, Relational)/if:rv.rel_op == '=='/assign:rv {lead}
this equality has been affirmed to have the form
Eq(sym, rhs) where rhs is sym-free; it represents
a zero-width interval which will be ignored
whether it is an isolated condition or contained
within an And or an Or

## Piecewise._intervals._solve_relational#if:isinstance(rv, Relational)/if:rv.rel_op == '=='/elif:rv.rel_op == '!='/try/except:TypeError/assign:rv {lead}
e.g. x != I ==> all real x satisfy

## Piecewise._intervals#assign:reps {lead}
make self canonical wrt Relationals

## Piecewise._intervals#assign:args {lead}
process args individually so if any evaluate, their position
in the original Piecewise will be known

## Piecewise._intervals#assign:expr_cond {lead}
precondition args

## Piecewise._intervals#assign:int_expr {lead}
determine intervals represented by conditions

## Piecewise._intervals#for:iarg, expr, cond in expr_cond/if:isinstance(cond, And)/for:cond2 in cond.args/if:isinstance(cond2, Equality)/assign:lower {trail}
ignore

## Piecewise._intervals#for:iarg, expr, cond in expr_cond/if:isinstance(cond, And)/for:cond2 in cond.args/if:isinstance(cond2, Equality)/else/call:nonsymfail/arg:cond2 {trail}
should never get here

## Piecewise._intervals#for:iarg, expr, cond in expr_cond/if:isinstance(cond, And)/elif:isinstance(cond, Relational)/assign:lower, upper/item:cond.lts {trail}
part 1: initialize with givens

## Piecewise._intervals#for:iarg, expr, cond in expr_cond/if:isinstance(cond, And)/elif:isinstance(cond, Relational)/if:cond.lts == sym {trail}
part 1a: expand the side ...

## Piecewise._intervals#for:iarg, expr, cond in expr_cond/if:isinstance(cond, And)/elif:isinstance(cond, Relational)/if:cond.lts == sym/assign:lower {trail}
e.g. x <= 0 ---> -oo <= 0

## Piecewise._intervals#for:iarg, expr, cond in expr_cond/if:isinstance(cond, And)/elif:isinstance(cond, Relational)/if:cond.lts == sym/elif:cond.gts == sym {trail}
part 1a: ... that can be expanded

## Piecewise._intervals#for:iarg, expr, cond in expr_cond/if:isinstance(cond, And)/elif:isinstance(cond, Relational)/if:cond.lts == sym/elif:cond.gts == sym/assign:upper {trail}
e.g. x >= 0 --->  oo >= 0

## Piecewise._eval_subs#assign:args {lead}
this is strictly not necessary, but we can keep track
of whether True or False conditions arise and be
somewhat more efficient by avoiding other substitutions
and avoiding invalid conditions that appear after a
True condition

## Piecewise.__eval_cond {doc}
Return the truth value of the condition.

## Piecewise._eval_rewrite_as_ITE#for:i, (b, c) in enumerate(args)/for:c in c.args if isinstance(c, Or) else [c] {lead}
loop over independent conditions for this b

## Piecewise._eval_rewrite_as_ITE#for:i, (b, c) in enumerate(args)/for:c in c.args if isinstance(c, Or) else [c]/if:byfree[x] in (S.UniversalSet, S.Reals)/assign:args[i] {lead}
collapse the ith condition to True and break

## Piecewise._eval_rewrite_as_ITE#assign:last, _ {trail}
ignore all past ith arg

## piecewise_fold#if:isinstance(expr, (ExprCondPair, Piecewise))/for:e, c in expr.args/assert:not c.has(Piecewise) {lead}
we don't keep Piecewise in condition because
it has to be checked to see that it's complete
and we convert it to ITE at that time

## piecewise_fold#if:isinstance(expr, (ExprCondPair, Piecewise))/else/if:expr.is_Add or expr.is_Mul and expr.is_commutative {lead}
Given
    P1 = Piecewise((e11, c1), (e12, c2), A)
    P2 = Piecewise((e21, c1), (e22, c2), B)
    ...
the folding of f(P1, P2) is trivially
Piecewise(
  (f(e11, e21), c1),
  (f(e12, e22), c2),
  (f(Piecewise(A), Piecewise(B)), True))
Certain objects end up rewriting themselves as thus, so
we do that grouping before the more generic folding.
The following applies this idea when f = Add or f = Mul
(and the expression is commutative).

## piecewise_fold#if:isinstance(expr, (ExprCondPair, Piecewise))/else/if:expr.is_Add or expr.is_Mul and expr.is_commutative/for:c in list(ordered(pc))/if:len(pc[c]) > 1/assign:com {lead}
the first one is the same; there may be more

## piecewise_fold#if:isinstance(expr, (ExprCondPair, Piecewise))/else/if:expr.is_Add or expr.is_Mul and expr.is_commutative/for:c in list(ordered(pc))/if:len(pc[c]) > 1/for:a in pargs/if:n == len(a) {trail}
no more args

## piecewise_fold#if:isinstance(expr, (ExprCondPair, Piecewise))/else/if:expr.is_Add or expr.is_Mul and expr.is_commutative/for:c in list(ordered(pc))/if:len(pc[c]) > 1/for:a in pargs/if:a[n].cond == True {trail}
no longer Piecewise

## piecewise_fold#if:isinstance(expr, (ExprCondPair, Piecewise))/else/if:expr.is_Add or expr.is_Mul and expr.is_commutative/for:c in list(ordered(pc))/if:len(pc[c]) > 1/for:a in pargs/if:a[n].cond == True/else {trail}
restore the remaining Piecewise

## piecewise_fold#if:isinstance(expr, (ExprCondPair, Piecewise))/else/assign:folded {lead}
fold
