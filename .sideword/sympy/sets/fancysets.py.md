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
    

## Integers._intersect#if:other is Interval(S.NegativeInfinity, S.Infinity) or other is S.Reals/elif:other.is_Interval/return/arg:other {trail}
take out endpoints if open interval

## Integers._eval_imageset#assign:c {lead}
f(x) + c and f(-x) + c cover the same integers
so choose the form that has the fewest negatives

## Integers._eval_imageset#if:match and match[a]/assign:expr {lead}
canonical shift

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

## ImageSet._intersect#if:self.base_set is S.Integers/if:g is not None/assign:a, b {lead}
Diophantine sorts the solutions according to the alphabetic
order of the variable names, since the result should not depend
on the variable name, they are replaced by the dummy variables
below

## ImageSet._intersect#if:self.base_set is S.Integers/if:g is not None/assign:nsol {lead}
since 'a' < 'b', select soln for n

## ImageSet._intersect#if:other == S.Reals/elif:isinstance(other, Interval)/if:all(isinstance(i, FiniteSet) for i in (h1, h2))/if:g2 == n {post}
TODO: Design a technique to handle multiple-inverse
functions

## ImageSet._intersect#if:other == S.Reals/elif:isinstance(other, Interval)/if:all(isinstance(i, FiniteSet) for i in (h1, h2))/if:any(i is None for i in (new_sup, new_inf)) {lead}
Any of the new boundary values cannot be determined

## ImageSet._intersect#if:other == S.Reals/elif:isinstance(other, Interval)/if:all(isinstance(i, FiniteSet) for i in (h1, h2))/if:all(i.is_real for i in (new_sup, new_inf))/if:new_inf > new_sup {lead}
this assumes continuity of underlying function
however fixes the case when it is decreasing

## Range.__new__#if:len(args) == 1/if:isinstance(args[0], range if PY3 else xrange)/assign:args {trail}
use pickle method

## Range.__new__#assign:slc {lead}
expand range

## Range.__new__#if:all(i.is_infinite for i in (start, stop))/if:start == stop/assign:start {lead}
canonical null handled below

## Range.__new__#if:start.is_infinite/else/if:n <= 0/assign:start {lead}
null Range

## Range._intersect#if:other.is_Interval/if:self.size == 0 {lead}
In case of null Range, return an EmptySet.

## Range._intersect#if:other.is_Interval/assign:start {lead}
trim down to self's size, and represent
as a Range with step 1.

## Range._intersect#if:isinstance(other, Range)/if:not other {lead}
non-overlap quick exits

## Range._intersect#if:isinstance(other, Range)/assign:r1~1 {lead}
work with finite end at the start

## Range._intersect#if:isinstance(other, Range)/assign:eq {lead}
this equation represents the values of the Range;
it's a linear equation

## Range._intersect#if:isinstance(other, Range)/assign:a, b {lead}
we want to know when the two equations might
have integer solutions so we use the diophantine
solver

## Range._intersect#if:isinstance(other, Range)/assign:no_solution {lead}
check for no solution

## Range._intersect#if:isinstance(other, Range)/assign:a0 {lead~1}
there is a solution
-------------------

## Range._intersect#if:isinstance(other, Range)/assign:a0 {lead~2}
find the coincident point, c

## Range._intersect._first_finite_point {lead}
find the first point, if possible, in each range
since c may not be that point

## Range._intersect._first_finite_point#assign:st {lead}
st is the signed step we need to take to
get from c to r1.start

## Range._intersect._first_finite_point#assign:s1 {lead}
use Range to calculate the first point:
we want to get as close as possible to
r1.start; the Range will not be null since
it will at least contain c

## Range._intersect._first_finite_point#if:s1 == r1.start/else/if:sign(r1.step) != sign(st) {lead}
if we didn't hit r1.start then, if the
sign of st didn't match the sign of r1.step
we are off by one and s1 is not in r1

## Range._intersect#if:isinstance(other, Range)/assign:step {lead}
calculate the step size of the new Range

## Range._intersect._updated_range {lead}
replace the corresponding start or stop in
the original Ranges with these points; the
result must have at least one point since
we know that s1 and s2 are in the Ranges

## Range._intersect#if:isinstance(other, Range)/if:sign(r1.step) < 0 {lead}
work with them both in the increasing direction

## Range._intersect#if:isinstance(other, Range)/assign:start {lead}
return clipped Range with positive step; it
can't be empty at this point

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

## Range._eval_imageset#if:x not in expr.free_symbols or x in expr.diff(x).free_symbols {lead}
handle f that is linear in f's variable

## Range._eval_imageset#if:self.start.is_finite/assign:F/arg:self.step*x + self.start {trail}
for i in range(len(self))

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

## ComplexRegion._intersect#if:other.is_ComplexRegion/if:(not self.polar) and (not other.polar) {lead}
self in rectangular form

## ComplexRegion._intersect#if:other.is_ComplexRegion/if:(not self.polar) and (not other.polar)/elif:self.polar and other.polar {lead}
self in polar form

## ComplexRegion._intersect#if:other.is_ComplexRegion/if:(not self.polar) and (not other.polar)/elif:self.polar and other.polar/if:(2*S.Pi in theta1 and S.Zero in theta2) or (2*S.Pi in theta2 and S.Zero in theta1) {lead}
0 and 2*Pi means the same

## ComplexRegion._intersect#if:other.is_subset(S.Reals)/if:not self.polar {lead}
self in rectangular form

## ComplexRegion._intersect#if:other.is_subset(S.Reals)/if:not self.polar/elif:self.polar {lead}
self in polar form

## ComplexRegion._union#if:other.is_subset(S.Reals)/assign:other {lead}
treat a subset of reals as a complex region

## ComplexRegion._union#if:other.is_ComplexRegion/if:(not self.polar) and (not other.polar) {lead}
self in rectangular form

## ComplexRegion._union#if:other.is_ComplexRegion/if:(not self.polar) and (not other.polar)/elif:self.polar and other.polar {lead}
self in polar form
