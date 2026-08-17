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
    

## ImageSet.base_set#assign:sets {lead}
XXX: Maybe deprecate this? It is poorly defined in handling
the multivariate case...

## ImageSet._check_sig#if:sig_i.is_symbol/elif:isinstance(set_i, ProductSet)/return {lead}
Recurse through the signature for nested tuples:

## ImageSet._check_sig#if:sig_i.is_symbol/else/return {lead}
XXX: Need a better way of checking whether a set is a set of
Tuples or not. For example a FiniteSet can contain Tuples
but so can an ImageSet or a ConditionSet. Others like
Integers, Reals etc can not contain Tuples. We could just
list the possibilities here... Current code for e.g.
_contains probably only works for ProductSet.

## ImageSet._check_sig#if:sig_i.is_symbol/else/return {trail}
Give the benefit of the doubt

## ImageSet._contains.get_symsetmap {doc}
Attempt to get a map of symbols to base_sets

## ImageSet._contains.get_symsetmap#for:sig, base_set in queue/if:sig.is_symbol/elif:base_set.is_ProductSet/call:queue.extend {lead}
Recurse

## ImageSet._contains.get_symsetmap#for:sig, base_set in queue/if:sig.is_symbol/else/return {lead}
If we get here then we have something like sig = (x, y) and
base_set = {(1, 2), (3, 4)}. For now we give up.

## ImageSet._contains.get_equations {doc}
Find the equations relating symbols in expr and candidate.

## ImageSet._contains#assign:other {lead}
Get the basic objects together:

## ImageSet._contains#assign:rep {lead}
Use dummy symbols for ImageSet parameters so they don't match
anything in other

## ImageSet._contains#assign:equations {lead}
Map the parts of other to those in the Lambda expr

## ImageSet._contains#for:eq in get_equations(expr, other)/if:eq is False {lead}
Unsatisfiable equation?

## ImageSet._contains#assign:symsetmap {lead}
Map the symbols in the signature to the corresponding domains

## ImageSet._contains#if:symsetmap is None/return {lead}
Can't factor the base sets to a ProductSet

## ImageSet._contains#assign:symss {lead}
Which of the variables in the Lambda signature need to be solved for?

## ImageSet._contains#assign:variables~4 {lead}
Use internal multivariate solveset

## Range.__new__#assign:slc {lead}
expand range

## Range.__new__#if:any(i.has(Symbol) for i in (start, stop, step))/if:n.is_Rational/if:dif == 0/else {trail}
(x, x + 5, 2) or (x, 3*x, x)

## Range.__new__#if:any(i.has(Symbol) for i in (start, stop, step))/if:n.is_Rational/if:dif == 0/else/if:dif.is_Rational {trail}
(x, x + 5, 2)

## Range.__new__#if:any(i.has(Symbol) for i in (start, stop, step))/if:n.is_Rational/if:dif == 0/else/if:dif.is_Rational/else {trail}
(x, 3*x, x)

## Range.__new__#if:any(i.has(Symbol) for i in (start, stop, step))/if:n.is_Rational/else/assign:end {trail}
other methods like sup and reversed must fail

## Range.__new__#if:any(i.has(Symbol) for i in (start, stop, step))/else/if:n <= 0/elif:oostep/assign:step {trail}
make it canonical

## Range._contains#if:self.start.is_finite/else {trail}
both infinite; step is +/- 1 (enforced by __new__)

## Range._contains#if:res == S.Zero/elif:res.is_Integer {trail}
off sequence

## Range._contains#if:res == S.Zero/else {trail}
symbolic/unsimplified residue modulo step

## Range.__iter__#assign:n {trail}
validate

## Range.is_iterable#assign:dif {lead}
Check that size can be determined, used by __iter__

## Range.__bool__#assign:b {lead}
this only distinguishes between definite null range
and non-null/unknown null; getting True doesn't mean
that it actually is not null

## Range.__getitem__#assign:ambiguous {lead}
if we had to take every other element in the following
oo, ..., 6, 4, 2, 0
we might get oo, ..., 4, 0 or oo, ..., 6, 2

## Range.__getitem__#if:isinstance(i, slice)/if:self.size.is_finite {trail}
validates, too

## Range.__getitem__#if:isinstance(i, slice)/if:self.size.is_finite/else {trail}
infinite Range

## Range.__getitem__#if:isinstance(i, slice)/if:self.size.is_finite/else/if:self.start.is_infinite and self.stop.is_infinite {lead}
---------------------
handle infinite Range
  i.e. Range(-oo, oo) or Range(oo, -oo, -1)
--------------------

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

## Range.__getitem__#if:isinstance(i, slice)/else/assign:n {trail}
must be known for any other index

## Range.as_relational {doc}
Rewrite a Range in terms of equalities and logic operators. 

## Range.as_relational#if:self.start.is_infinite/assert:not self.stop.is_infinite {trail}
by instantiation

## normalize_theta_set#if:theta.is_Interval/if:interval_len >= 2*S.Pi {lead}
one complete circle

## ComplexRegion._contains#if:not isinstance(other, Expr) and not isinstance(other, Tuple) {lead}
If the other is not an Expression, and neither a Tuple

## ComplexRegion._contains#if:not self.polar {lead}
self in rectangular form

## ComplexRegion._contains#if:not self.polar/elif:self.polar {lead}
self in polar form

## ComplexRegion._contains#if:not self.polar/elif:self.polar/if:other.is_zero/return {lead}
ignore undefined complex argument

## ComplexRegion._contains#if:not self.polar/elif:self.polar/if:theta.is_real and theta.is_number/assign:theta {lead}
angles in psets are normalized to [0, 2pi)

## CartesianComplexRegion.__new__#if:all(_a.is_FiniteSet for _a in sets.args) and (len(sets.args) == 2)/assign:complex_num {lead~1}
** ProductSet of FiniteSets in the Complex Plane. **
For Cases like ComplexRegion({2, 4}*{3}), It
would return {2 + 3*I, 4 + 3*I}

## CartesianComplexRegion.__new__#if:all(_a.is_FiniteSet for _a in sets.args) and (len(sets.args) == 2)/assign:complex_num {lead~2}
FIXME: This should probably be handled with something like:
return ImageSet(Lambda((x, y), x+I*y), sets).rewrite(FiniteSet)

## PolarComplexRegion.__new__#if:not sets.is_ProductSet {lead}
sets is Union of ProductSets

## PolarComplexRegion.__new__#if:not sets.is_ProductSet/else {lead}
sets is ProductSets

## PolarComplexRegion.__new__#for:k, v in enumerate(new_sets) {lead}
Normalize input theta

## Complexes.sets#decorator:property {lead}
Override property from superclass since Complexes has no args
