---
style: plain
---

## intersection_sets~6#if:other.is_ComplexRegion/if:(not self.polar) and (not other.polar) {lead}
self in rectangular form

## intersection_sets~6#if:other.is_ComplexRegion/if:(not self.polar) and (not other.polar)/elif:self.polar and other.polar {lead}
self in polar form

## intersection_sets~6#if:other.is_ComplexRegion/if:(not self.polar) and (not other.polar)/elif:self.polar and other.polar/if:(2*S.Pi in theta1 and S.Zero in theta2) or (2*S.Pi in theta2 and S.Zero in theta1) {lead}
0 and 2*Pi means the same

## intersection_sets~6#if:other.is_subset(S.Reals)/if:not self.polar {lead}
self in rectangular form

## intersection_sets~6#if:other.is_subset(S.Reals)/if:not self.polar/elif:self.polar {lead}
self in polar form

## intersection_sets~8#if:not all(i.is_number for i in a.args + b.args[:2]) {lead}
Check that there are no symbolic arguments

## intersection_sets~8#if:a.size == 0 {lead}
In case of null Range, return an EmptySet.

## intersection_sets~8#assign:start {lead}
trim down to self's size, and represent
as a Range with step 1.

## intersection_sets~10#if:not all(all(v.is_number for v in r.args) for r in [a, b]) {lead}
Check that there are no symbolic range arguments

## intersection_sets~10#if:not b {lead}
non-overlap quick exits

## intersection_sets~10#assign:r1~1 {lead}
work with finite end at the start

## intersection_sets~10#if:r1.start.is_infinite~2 {lead}
If both ends are infinite then it means that one Range is just the set
of all integers (the step must be 1).

## intersection_sets~10#assign:eq {lead}
this equation represents the values of the Range;
it's a linear equation

## intersection_sets~10#assign:va, vb {lead}
we want to know when the two equations might
have integer solutions so we use the diophantine
solver

## intersection_sets~10#assign:no_solution {lead}
check for no solution

## intersection_sets~10#assign:a0 {lead~1}
there is a solution
-------------------

## intersection_sets~10#assign:a0 {lead~2}
find the coincident point, c

## intersection_sets._first_finite_point {lead}
find the first point, if possible, in each range
since c may not be that point

## intersection_sets._first_finite_point#assign:st {lead}
st is the signed step we need to take to
get from c to r1.start

## intersection_sets._first_finite_point#assign:s1 {lead}
use Range to calculate the first point:
we want to get as close as possible to
r1.start; the Range will not be null since
it will at least contain c

## intersection_sets._first_finite_point#if:s1 == r1.start/else/if:sign(r1.step) != sign(st) {lead}
if we didn't hit r1.start then, if the
sign of st didn't match the sign of r1.step
we are off by one and s1 is not in r1

## intersection_sets~10#assign:step {lead}
calculate the step size of the new Range

## intersection_sets._updated_range {lead}
replace the corresponding start or stop in
the original Ranges with these points; the
result must have at least one point since
we know that s1 and s2 are in the Ranges

## intersection_sets~10#if:sign(r1.step) < 0 {lead}
work with them both in the increasing direction

## intersection_sets~10#assign:start {lead}
return clipped Range with positive step; it
can't be empty at this point

## intersection_sets~12#if:len(self.lamda.variables) > 1 or self.lamda.signature != self.lamda.variables {lead}
Only handle the straight-forward univariate case

## intersection_sets~12#if:base_set is S.Integers {lead}
Intersection between ImageSets with Integers as base set
For {f(n) : n in Integers} & {g(m) : m in Integers} we solve the
diophantine equations f(n)=g(m).
If the solutions for n are {h(t) : t in Integers} then we return
{f(h(t)) : t in integers}.
If the solutions for n are {n_1, n_2, ..., n_k} then we return
{f(n_i) : 1 <= i <= k}.

## intersection_sets~12#if:base_set is S.Integers/if:isinstance(other, ImageSet) and other.base_sets == (S.Integers,)/assign:m {lead}
Symbol of second ImageSet lambda must be distinct from first

## intersection_sets~12#if:base_set is S.Integers/if:gm is not None/try/except:(TypeError, NotImplementedError)/return {lead}
TypeError if equation not polynomial with rational coeff.
NotImplementedError if correct format but no solver.

## intersection_sets~12#if:base_set is S.Integers/if:gm is not None/if:len(solns) == 0 {lead}
3 cases are possible for solns:
- empty set,
- one or more parametric (infinite) solutions,
- a finite number of (non-parametric) solution couples.
Among those, there is one type of solution set that is
not helpful here: multiple parametric solutions.

## intersection_sets._solution_union#assign:sols {lead}
return a union of linear solutions to i in expr;
if i cannot be solved, use a ConditionSet for solution

## intersection_sets~12#if:other == S.Reals/if:im.is_zero/pass {lead}
allow re-evaluation
of self in this case to make
the result canonical

## intersection_sets~12#if:other == S.Reals/if:im.is_zero/else/assign:base_set {lead}
univarite imaginary part in same variable;
use numer instead of as_numer_denom to keep
this as fast as possible while still handling
simple cases

## intersection_sets~12#if:other == S.Reals/assign:base_set {lead}
exclude values that make denominators 0

## intersection_sets~12#if:other == S.Reals/elif:isinstance(other, Interval)/if:all(isinstance(i, FiniteSet) for i in (h1, h2))/if:g2 == n {post}
TODO: Design a technique to handle multiple-inverse
functions

## intersection_sets~12#if:other == S.Reals/elif:isinstance(other, Interval)/if:all(isinstance(i, FiniteSet) for i in (h1, h2))/if:any(i is None for i in (new_sup, new_inf)) {lead}
Any of the new boundary values cannot be determined

## intersection_sets~12#if:other == S.Reals/elif:isinstance(other, Interval)/if:all(isinstance(i, FiniteSet) for i in (h1, h2))/if:all(i.is_real for i in (new_sup, new_inf))/if:new_inf > new_sup {lead}
this assumes continuity of underlying function
however fixes the case when it is decreasing

## intersection_sets~14#assign:infty {lead}
handle (-oo, oo)

## intersection_sets~14#if:not a._is_comparable(b) {lead}
We can't intersect [0,3] with [x,6] -- we don't know if x>0 or x<0

## intersection_sets~14#if:a.start <= b.end and b.start <= a.end/if:a.start < b.start {lead}
Get topology right.

## intersection_sets~18#try/except:TypeError/return {trail}
could not evaluate `el in b` due to symbolic ranges.

## _intlike_interval#try/return/arg:s {trail}
take out endpoints if open interval
