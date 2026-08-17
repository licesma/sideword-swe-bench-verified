---
style: plain
---

## Naturals0 {doc}
Represents the whole numbers which are all the non-negative integers,
    inclusive of zero.

    See Also
    ========

    Naturals : positive integers; does not include 0
    Integers : also includes the negative integers
    

## ImageSet._contains#if:self._is_multivariate()/if:not is_sequence(L.expr)/return {lead}
exprs -> (numer, denom) and check again
XXX this is a bad idea -- make the user
remap self to desired form

## ImageSet._contains#if:self._is_multivariate()/else/if:isinstance(L.expr, Expr)/assign:solnsSet {lead}
scalar -> scalar mapping

## ImageSet._contains#if:self._is_multivariate()/else/if:isinstance(L.expr, Expr)/else/for:e, o in zip(L.expr, other) {lead}
scalar -> vector

## ImageSet._contains#if:self._is_multivariate()/else/if:isinstance(L.expr, Expr)/else/for:e, o in zip(L.expr, other)/for:soln in solns/try/if:soln in self.base_set/break {trail}
check next pair

## ImageSet._contains#if:self._is_multivariate()/else/if:isinstance(L.expr, Expr)/else/for:e, o in zip(L.expr, other)/for:soln in solns/else/return {trail}
never broke so there was no True

## Range.__new__#if:len(args) == 1/if:isinstance(args[0], range if PY3 else xrange)/assign:args {trail}
use pickle method

## Range.__new__#assign:slc {lead}
expand range

## Range.__new__#if:all(i.is_infinite for i in (start, stop))/if:start == stop/assign:start {lead}
canonical null handled below

## Range.__new__#if:start.is_infinite/else/if:n <= 0/assign:start {lead}
null Range

## Range._contains#if:(ref - other) % self.step {trail}
off sequence

## Range.__getitem__#assign:ambiguous {lead}
if we had to take every other element in the following
oo, ..., 6, 4, 2, 0
we might get oo, ..., 4, 0 or oo, ..., 6, 2

## Range.__getitem__#if:isinstance(i, slice)/if:self.size.is_finite/else {trail}
infinite Range

## Range.__getitem__#if:isinstance(i, slice)/if:self.size.is_finite/else/if:self.stop.is_infinite {lead}
---------------------
handle infinite on right
  e.g. Range(0, oo) or Range(0, -oo, -1)
--------------------

## Range.__getitem__#if:isinstance(i, slice)/if:self.size.is_finite/else/if:self.stop.is_infinite/return {lead}
start and stop are not interdependent --
they only depend on step --so we use the
equivalent reversed values

## Range.__getitem__#if:isinstance(i, slice)/if:self.size.is_finite/else/if:start is None {lead}
---------------------
handle infinite on the left
  e.g. Range(oo, 0, -1) or Range(-oo, 0)
--------------------
consider combinations of
start/stop {== None, < 0, == 0, > 0} and
step {< 0, > 0}

## Range.__getitem__#if:isinstance(i, slice)/if:self.size.is_finite/else/if:start is None/if:stop is None/if:step < 0/else {trail}
== 1

## Range.__getitem__#if:isinstance(i, slice)/if:self.size.is_finite/else/if:start is None/if:stop is None/elif:stop < 0/if:step < 0/else {trail}
> 0

## Range.__getitem__#if:isinstance(i, slice)/if:self.size.is_finite/else/if:start is None/if:stop is None/elif:stop == 0/if:step > 0/else {trail}
< 0

## Range.__getitem__#if:isinstance(i, slice)/if:self.size.is_finite/else/if:start is None/if:stop is None/elif:stop == 1/if:step > 0/raise:ValueError {trail}
infinite singleton

## Range.__getitem__#if:isinstance(i, slice)/if:self.size.is_finite/else/if:start is None/if:stop is None/elif:stop == 1/if:step > 0/else {trail}
< 0

## Range.__getitem__#if:isinstance(i, slice)/if:self.size.is_finite/else/if:start is None/if:stop is None/else {trail}
> 1

## Range.__getitem__#if:isinstance(i, slice)/if:self.size.is_finite/else/if:start is None/elif:start < 0/if:stop is None/if:step < 0/else {trail}
> 0

## Range.__getitem__#if:isinstance(i, slice)/if:self.size.is_finite/else/if:start is None/elif:start < 0/if:stop is None/elif:stop == 0/if:step < 0/else {trail}
> 0

## Range.__getitem__#if:isinstance(i, slice)/if:self.size.is_finite/else/if:start is None/elif:start == 0/if:stop is None/if:step < 0/raise:ValueError {trail}
infinite singleton

## Range.__getitem__#if:isinstance(i, slice)/if:self.size.is_finite/else/if:start is None/elif:start == 0/if:stop is None/if:step < 0/else {trail}
== 1

## Range.__getitem__#if:isinstance(i, slice)/if:self.size.is_finite/else/if:start is None/elif:start == 0/if:stop is None/elif:stop < 0/if:step > 1/else {trail}
< 0

## Range.__getitem__#if:isinstance(i, slice)/if:self.size.is_finite/else/if:start is None/elif:start == 0/if:stop is None/else {trail}
>= 0

## normalize_theta_set#if:theta.is_Interval/if:interval_len >= 2*S.Pi {lead}
one complete circle

## ComplexRegion.__new__#if:polar == False {lead}
Rectangular Form

## ComplexRegion.__new__#if:polar == False/if:all(_a.is_FiniteSet for _a in sets.args) and (len(sets.args) == 2)/assign:complex_num {lead}
** ProductSet of FiniteSets in the Complex Plane. **
For Cases like ComplexRegion({2, 4}*{3}), It
would return {2 + 3*I, 4 + 3*I}

## ComplexRegion.__new__#if:polar == False/elif:polar == True {lead}
Polar Form

## ComplexRegion.__new__#if:polar == False/elif:polar == True/if:not sets.is_ProductSet {lead}
sets is Union of ProductSets

## ComplexRegion.__new__#if:polar == False/elif:polar == True/if:not sets.is_ProductSet/else {lead}
sets is ProductSets

## ComplexRegion.__new__#if:polar == False/elif:polar == True/for:k, v in enumerate(new_sets) {lead}
Normalize input theta

## ComplexRegion._contains#if:not isinstance(other, Expr) and not isinstance(other, Tuple) {lead}
If the other is not an Expression, and neither a Tuple

## ComplexRegion._contains#if:not self.polar {lead}
self in rectangular form

## ComplexRegion._contains#if:not self.polar/elif:self.polar {lead}
self in polar form
