---
style: plain
---

## ExprCondPair {doc}
Represents an expression, condition pair.

## ExprCondPair.expr {doc}

        Returns the expression of this pair.
        

## ExprCondPair.cond {doc}

        Returns the condition of this pair.
        

## ExprCondPair.free_symbols {doc}

        Return the free symbols of this pair.
        

## ExprCondPair.free_symbols#assign:result {lead}
Overload Basic.free_symbols because self.args[1] may contain non-Basic

## Piecewise.__new__#assign:newargs {lead}
(Try to) sympify args first

## Piecewise.__new__#for:ec in args/assign:pair {lead}
ec could be a ExprCondPair or a tuple

## Piecewise.eval#assign:all_conds_evaled {lead}
Check for situations where we can evaluate the Piecewise object.
1) Hit an unevaluable cond (e.g. x<1) -> keep object
2) Hit a true condition -> return that expr
3) Remove false conditions, if no conditions left -> raise ValueError

## Piecewise.eval#assign:all_conds_evaled {trail}
Do all conds eval to a bool?

## Piecewise.eval#assign:piecewise_again {trail}
Should we pass args to Piecewise again?

## Piecewise.eval#for:expr, cond in args/if:isinstance(expr, Piecewise) {lead}
Check here if expr is a Piecewise and collapse if one of
the conds in expr matches cond. This allows the collapsing
of Piecewise((Piecewise(x,x<0),x<0)) to Piecewise((x,x<0)).
This is important when using piecewise_fold to simplify
multiple Piecewise instances having the same conds.
Eventually, this code should be able to collapse Piecewise's
having different intervals, but this will probably require
using the new assumptions.

## Piecewise.eval#for:expr, cond in args/if:isinstance(expr, Piecewise)/for:e, c in expr.args/if:c == cond and (or1 == or2 or cond != true) {lead}
Don't collapse if cond is "True" as this leads to
incorrect simplifications with nested Piecewises.

## Piecewise.doit {doc}

        Evaluate this piecewise function.
        

## Piecewise._eval_interval {doc}
Evaluates the function along the sym in a given interval ab

## Piecewise._eval_interval#param:self {post}
FIXME: Currently complex intervals are not supported.  A possible
replacement algorithm, discussed in issue 5227, can be found in the
following papers;
    http://portal.acm.org/citation.cfm?id=281649
    http://citeseerx.ist.psu.edu/viewdoc/download?doi=10.1.1.70.4127&rep=rep1&type=pdf

## Piecewise._eval_interval#if:a is None or b is None/return {lead}
In this case, it is just simple substitution

## Piecewise._eval_interval#assign:int_expr {lead}
Determine what intervals the expr,cond pairs affect.

## Piecewise._eval_interval#assign:ret_fun {lead}
Finally run through the intervals and sum the evaluation.

## Piecewise._eval_interval#for:int_a, int_b, expr in int_expr/if:isinstance(expr, Piecewise)/assign:ret_fun {lead}
If we still have a Piecewise by now, _sort_expr_cond would
already have determined that its conditions are independent
of the integration variable, thus we just use substitution.

## Piecewise._sort_expr_cond {doc}
Determine what intervals the expr, cond pairs affect.

        1) If cond is True, then log it as default
        1.1) Currently if cond can't be evaluated, throw NotImplementedError.
        2) For each inequality, if previous cond defines part of the interval
           update the new conds interval.
           -  eg x < 1, x < 3 -> [oo,1],[1,3] instead of [oo,1],[oo,3]
        3) Sort the intervals to make it easier to find correct exprs

        Under normal use, we return the expr,cond pairs in increasing order
        along the real axis corresponding to the symbol sym.  If targetcond
        is given, we return a list of (lowerbound, upperbound) pairs for
        this condition.

## Piecewise._sort_expr_cond#for:expr, cond in expr_cond/if:sym not in cond.free_symbols/else/assign:lower, upper/item:cond.lts {trail}
part 1: initialize with givens

## Piecewise._sort_expr_cond#for:expr, cond in expr_cond/if:sym not in cond.free_symbols/else/if:cond.lts == sym {trail}
part 1a: expand the side ...

## Piecewise._sort_expr_cond#for:expr, cond in expr_cond/if:sym not in cond.free_symbols/else/if:cond.lts == sym/assign:lower {trail}
e.g. x <= 0 ---> -oo <= 0

## Piecewise._sort_expr_cond#for:expr, cond in expr_cond/if:sym not in cond.free_symbols/else/if:cond.lts == sym/elif:cond.gts == sym {trail}
part 1a: ... that can be expanded

## Piecewise._sort_expr_cond#for:expr, cond in expr_cond/if:sym not in cond.free_symbols/else/if:cond.lts == sym/elif:cond.gts == sym/assign:upper {trail}
e.g. x >= 0 --->  oo >= 0

## Piecewise._sort_expr_cond#for:expr, cond in expr_cond/assign:lower, upper {lead}
part 1b: Reduce (-)infinity to what was passed in.

## Piecewise._sort_expr_cond#for:expr, cond in expr_cond/for:n in range(len(int_expr))/if:self.__eval_cond(lower < int_expr[n][1]) and self.__eval_cond(lower >= int_expr[n][0]) {lead}
Part 2: remove any interval overlap.  For any conflicts, the
iterval already there wins, and the incoming interval updates
its bounds accordingly.

## Piecewise._sort_expr_cond#for:expr, cond in expr_cond/if:self.__eval_cond(lower >= upper) != True {trail}
Is it still an interval?

## Piecewise._sort_expr_cond#assign:holes {lead}
Add holes to list of intervals if there is a default value,
otherwise raise a ValueError.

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
