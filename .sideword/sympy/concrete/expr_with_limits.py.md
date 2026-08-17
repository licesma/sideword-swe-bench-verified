---
style: plain
---

## _common_new {doc}
Return either a special return value or the tuple,
    (function, limits, orientation). This code is common to
    both ExprWithLimits and AddWithLimits.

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
    

## ExprWithLimits.__new__#if:any(len(l) != 3 or None in l for l in limits) {lead}
limits must have upper and lower bounds; the indefinite form
is not supported. This restriction does not apply to AddWithLimits

## ExprWithLimits.__new__#assign:obj.is_commutative {trail}
limits already checked

## ExprWithLimits.free_symbols#assign:function, limits {lead}
don't test for any special values -- nominal free symbols
should be returned, e.g. don't return set() if the
function is zero -- treat it like an unevaluated expression.

## ExprWithLimits.free_symbols#for:xab in limits/if:xab[0] in isyms {lead}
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

## AddWithLimits {doc}
Represents unevaluated oriented additions.
        Parent class for Integral and Sum.
    

## AddWithLimits.__new__#assign:arglist/item:orientation*function {trail}
orientation not used in ExprWithLimits

## AddWithLimits.__new__#assign:obj.is_commutative {trail}
limits already checked
