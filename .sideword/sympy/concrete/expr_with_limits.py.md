---
style: plain
---

## _common_new {doc}
Return either a special return value or the tuple,
    (function, limits, orientation). This code is common to
    both ExprWithLimits and AddWithLimits.

## _common_new#if:isinstance(function, Equality)/assign:limits, orientation {lead}
This transforms e.g. Integral(Eq(x, y)) to Eq(Integral(x), Integral(y))
but that is only valid for definite integrals.

## _common_new#if:symbols/else/assign:free {lead}
symbol not provided -- we can still try to compute a general form

## _common_new#while:cls == type(function) {lead}
denest any nested calls

## _common_new#assign:reps {lead}
Any embedded piecewise functions need to be brought out to the
top level. We only fold Piecewise that contain the integration
variable.

## _common_new#assign:function~2 {lead}
mask off those that don't

## _common_new#assign:function~3 {lead}
do the fold

## _common_new#assign:function~4 {lead}
remove the masking

## _process_limits {doc}
Process the list of symbols and convert them to canonical limits,
    storing them as Tuple(symbol, lower, upper). The orientation of
    the function is also returned when the upper limit is missing
    so (x, 1, None) becomes (x, None, 1) and the orientation is changed.
    In the case that a limit is specified as (symbol, Range), a list of
    length 4 may be returned if a change of variables is needed; the
    expression that should replace the symbol in the expression is
    the fourth element in the list.
    

## _process_limits#for:V in symbols/if:is_sequence(V) and not isinstance(V, Set)/if:len(V) == 2 and isinstance(V[1], Set)/if:isinstance(V[1], Interval) {trail}
includes Reals

## _process_limits#for:V in symbols/if:is_sequence(V) and not isinstance(V, Set)/if:len(V) == 2 and isinstance(V[1], Set)/if:isinstance(V[1], Interval)/elif:isinstance(V[1], Range)/assign:dx/arg:V[1].step {trail}
direction doesn't matter

## _process_limits#for:V in symbols/if:is_sequence(V) and not isinstance(V, Set)/if:len(V) == 2 and isinstance(V[1], Set)/if:isinstance(V[1], Interval)/else/raise:NotImplementedError {lead}
more complicated sets would require splitting, e.g.
Union(Interval(1, 3), interval(6,10))

## _process_limits#for:V in symbols/if:is_sequence(V) and not isinstance(V, Set)/assign:V/arg:flatten(V)/arg:V {trail}
list of sympified elements/None

## _process_limits#for:V in symbols/if:is_sequence(V) and not isinstance(V, Set)/if:isinstance(V[0], (Symbol, Idx)) or getattr(V[0], '_diff_wrt', False)/if:len(V) == 3/if:V[2] is None and V[1] is not None {lead}
general case

## _process_limits#for:V in symbols/if:is_sequence(V) and not isinstance(V, Set)/if:isinstance(V[0], (Symbol, Idx)) or getattr(V[0], '_diff_wrt', False)/if:not isinstance(newsymbol, Idx) or lenV == 3/if:lenV == 3/if:isinstance(newsymbol, Idx)/assign:lo, hi {lead}
Idx represents an integer which may have
specified values it can take on; if it is
given such a value, an error is raised here
if the summation would try to give it a larger
or smaller value than permitted. None and Symbolic
values will not raise an error.

## ExprWithLimits.__new__#if:any(len(l) != 3 or None in l for l in limits) {lead}
limits must have upper and lower bounds; the indefinite form
is not supported. This restriction does not apply to AddWithLimits

## ExprWithLimits.__new__#assign:obj.is_commutative {trail}
limits already checked

## ExprWithLimits.free_symbols#assign:function, limits {lead}
don't test for any special values -- nominal free symbols
should be returned, e.g. don't return set() if the
function is zero -- treat it like an unevaluated expression.

## ExprWithLimits.free_symbols#assign:reps~1 {lead}
mask off non-symbol integration variables that have
more than themself as a free symbol

## ExprWithLimits.free_symbols#for:xab in limits/if:v in isyms {lead}
take out the target symbol

## ExprWithLimits.free_symbols#for:xab in limits/for:i in xab[1:] {lead}
add in the new symbols

## ExprWithLimits.is_number {doc}
Return True if the Sum has no free symbols, else False.

## ExprWithLimits._eval_subs#call:limits.reverse~1 {lead~1}
If one of the expressions we are replacing is used as a func index
one of two things happens.
  - the old variable first appears as a free variable
    so we perform all free substitutions before it becomes
    a func index.
  - the old variable first appears as a func index, in
    which case we ignore.  See change_index.

## ExprWithLimits._eval_subs#call:limits.reverse~1 {lead~2}
Reorder limits to match standard mathematical practice for scoping

## ExprWithLimits._eval_subs#if:not isinstance(old, Symbol) or old.free_symbols.intersection(self.free_symbols)/else/for:i, xab in enumerate(limits) {lead}
old is a Symbol and a dummy variable of some limit

## ExprWithLimits._eval_subs#for:i, xab in enumerate(limits) {lead}
simplify redundant limits (x, x)  to (x, )

## ExprWithLimits._eval_subs#call:limits.reverse~2 {lead}
Reorder limits back to representation-form

## ExprWithLimits.has_finite_limits#for:lim in self.limits/if:len(lim) == 3/if:any(l.is_infinite for l in lim[1:])/return {lead}
Any of the bounds are +/-oo

## ExprWithLimits.has_finite_limits#for:lim in self.limits/if:len(lim) == 3/if:any(l.is_infinite for l in lim[1:])/elif:any(l.is_infinite is None for l in lim[1:])/if:lim[0].is_infinite is None {lead}
Maybe there are assumptions on the variable?

## AddWithLimits {doc}
Represents unevaluated oriented additions.
        Parent class for Integral and Sum.
    

## AddWithLimits.__new__#assign:arglist/item:orientation*function {trail}
orientation not used in ExprWithLimits

## AddWithLimits.__new__#assign:obj.is_commutative {trail}
limits already checked
