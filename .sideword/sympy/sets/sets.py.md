---
style: plain
---

## Set {doc}

    The base class for any kind of set.

    Explanation
    ===========

    This is not meant to be used directly as a container of items. It does not
    behave like the builtin ``set``; see :class:`FiniteSet` for that.

    Real intervals are represented by the :class:`Interval` class and unions of
    sets by the :class:`Union` class. The empty set is represented by the
    :class:`EmptySet` class and available as a singleton as ``S.EmptySet``.
    

## Set._infimum_key {doc}

        Return infimum (if possible) else S.Infinity.
        

## Set._infimum_key#try/assign:infimum~2 {trail}
issue #18505

## Set.intersection {doc}

        Alias for :meth:`intersect()`
        

## Set.isdisjoint {doc}

        Alias for :meth:`is_disjoint()`
        

## Set._complement#if:isinstance(self, ProductSet) and isinstance(other, ProductSet) {lead}
this behaves as other - self

## Set._complement#if:isinstance(self, ProductSet) and isinstance(other, ProductSet)/if:len(self.sets) != len(other.sets) {lead}
If self and other are disjoint then other - self == self

## Set._complement#if:isinstance(self, ProductSet) and isinstance(other, ProductSet)/assign:overlaps {lead}
There can be other ways to represent this but this gives:
(A x B) - (C x D) = ((A - C) x B) U (A x (B - D))

## Set._complement#if:isinstance(self, ProductSet) and isinstance(other, ProductSet)/elif:isinstance(other, FiniteSet)/return {lead}
ignore those that are contained in self

## Set.is_subset#if:self == other {lead}
Handle the trivial cases

## Set.is_subset#assign:ret~1 {lead}
Dispatch on subclass rules

## Set.is_subset#import:sympy.sets.handlers.issubset {lead}
Use pairwise rules from multiple dispatch

## Set.is_subset#if:self.intersect(other) == self {lead}
Fall back on computing the intersection
XXX: We shouldn't do this. A query like this should be handled
without evaluating new Set objects. It should be the other way round
so that the intersect method uses is_subset for evaluation.

## Set._eval_is_subset {doc}
Returns a fuzzy bool for whether self is a subset of other.

## Set._eval_is_superset {doc}
Returns a fuzzy bool for whether self is a subset of other.

## Set.issubset {lead}
This should be deprecated:

## Set.issubset {doc}

        Alias for :meth:`is_subset()`
        

## Set.issuperset {lead}
This should be deprecated:

## Set.issuperset {doc}

        Alias for :meth:`is_superset()`
        

## Set.__contains__#if:b is None/raise:TypeError {lead}
x in y must evaluate to T or F; to entertain a None
result with Set use y.contains(x)

## ProductSet.__new__#if:len(sets) == 0 {lead}
Nullary product of sets is *not* the empty set

## ProductSet.__iter__ {doc}

        A method which implements is_iterable property method.
        If self.is_iterable returns True (both constituent sets are iterable),
        then return the Cartesian Product. Otherwise, raise TypeError.
        

## Interval.__new__#if:fuzzy_not(fuzzy_and(i.is_extended_real for i in (start, end, end-start))) {lead}
Only allow real intervals

## Interval.__new__#if:is_lt(end, start) {lead}
evaluate if possible

## Interval.__new__#if:start is S.NegativeInfinity {lead}
Make sure infinite interval end points are open.

## Interval.open {doc}
Return an interval including neither boundary.

## Interval.Lopen {doc}
Return an interval not including the left boundary.

## Interval.Ropen {doc}
Return an interval not including the right boundary.

## Interval.is_empty#if:self.left_open or self.right_open/assign:cond {trail}
One/both bounds open

## Interval.is_empty#if:self.left_open or self.right_open/else/assign:cond {trail}
Both bounds closed

## Interval._contains#if:not isinstance(other, Expr) or other is S.NaN or other.is_real is False or other.has(S.ComplexInfinity)/return {lead}
if an expression has zoo it will be zoo or nan
and neither of those is real

## Interval.as_relational {doc}
Rewrite an interval in terms of inequalities and logic operators.

## Interval.is_left_unbounded {doc}
Return ``True`` if the left endpoint is negative infinity. 

## Interval.is_right_unbounded {doc}
Return ``True`` if the right endpoint is positive infinity. 

## Union.__new__#assign:args~1 {lead}
flatten inputs to merge intersections and iterables

## Union.__new__#if:evaluate {lead}
Reduce sets using known rules

## Union._complement#return {lead}
DeMorgan's Law

## Union._inf#return {lead}
We use Min so that sup is meaningful in combination with symbolic
interval end points.

## Union._sup#return {lead}
We use Max so that sup is meaningful in combination with symbolic
end points.

## Union._measure#param:self {post}
Measure of a union is the sum of the measures of the sets minus
the sum of their pairwise intersections plus the sum of their
triple-wise intersections minus ... etc...

## Union._measure#assign:sets {lead~1}
Sets is a collection of intersections and a set of elementary
sets which made up those intersections (called "sos" for set of sets)
An example element might of this list might be:
   ( {A,B,C}, A.intersect(B).intersect(C) )

## Union._measure#assign:sets {lead~2}
Start with just elementary sets (  ({A}, A), ({B}, B), ... )
Then get and subtract (  ({A,B}, (A int B), ... ) while non-zero

## Union._measure#while:sets/assign:measure {lead}
Add up the measure of these sets and add or subtract it to total

## Union._measure#while:sets/assign:sets~1 {lead}
For each intersection in sets, compute the intersection with every
other set not already part of the intersection.

## Union._measure#while:sets/assign:sets~2 {lead}
Clear out sets with no measure

## Union._measure#while:sets/assign:sos_list {lead}
Clear out duplicates

## Union._measure#while:sets/assign:parity {lead}
Flip Parity - next time subtract/add if we added/subtracted here

## Union._boundary.boundary_of_set {doc}
 The boundary of set i minus interior of all other sets 

## Union.as_relational {doc}
Rewrite a Union in terms of equalities and logic operators. 

## Union.as_relational#if:len(self.args) == 2 and all(isinstance(i, Interval) for i in self.args)/assign:a, b {lead}
optimization to give 3 args as (x > 1) & (x < 5) & Ne(x, 3)
instead of as 4, ((1 <= x) & (x < 3)) | ((x <= 5) & (3 < x))

## Intersection.__new__#assign:args~1 {lead}
flatten inputs to merge intersections and iterables

## Intersection.__new__#if:evaluate {lead}
Reduce sets using known rules

## Intersection._handle_finite_sets {doc}
Simplify intersection of one or more FiniteSets and other sets

## Intersection._handle_finite_sets#assign:fs_args, others {lead}
First separate the FiniteSets from the others

## Intersection._handle_finite_sets#if:not fs_args {lead}
Let the caller handle intersection of non-FiniteSets

## Intersection._handle_finite_sets#assign:fs_sets {lead}
Convert to Python sets and build the set of all elements

## Intersection._handle_finite_sets#assign:definite {lead}
Extract elements that are definitely in or definitely not in the
intersection. Here we check contains for all of args.

## Intersection._handle_finite_sets#assign:fs_elements {lead}
At this point all elements in all of fs_sets are possibly in the
intersection. In some cases this is because they are definitely in
the intersection of the finite sets but it's not clear if they are
members of others. We might have {m, n}, {m}, and Reals where we
don't know if m or n is real. We want to remove n here but it is
possibly in because it might be equal to m. So what we do now is
extract the elements that are definitely in the remaining finite
sets iteratively until we end up with {n}, {}. At that point if we
get any empty set all remaining elements are discarded.

## Intersection._handle_finite_sets#assign:fs_symsets {lead}
Need fuzzy containment testing

## Intersection._handle_finite_sets#while:fs_elements/for:e in fs_elements/if:infs is not None/for:n, s in enumerate(fs_sets)/if:e in s {lead}
Update Python set and FiniteSet

## Intersection._handle_finite_sets#while:fs_elements/for:e in fs_elements/else {lead}
If we completed the for loop without removing anything we are
done so quit the outer while loop

## Intersection._handle_finite_sets#if:not all(fs_sets) {lead}
If any of the sets of remainder elements is empty then we discard
all of them for the intersection.

## Intersection._handle_finite_sets#if:definite {lead}
Here we fold back the definitely included elements into each fs.
Since they are definitely included they must have been members of
each FiniteSet to begin with. We could instead fold these in with a
Union at the end to get e.g. {3}|({x}&{y}) rather than {3,x}&{3,y}.

## Intersection._handle_finite_sets#assign:all_elements~2 {lead}
Any set in others is redundant if it contains all the elements that
are in the finite sets so we don't need it in the Intersection

## Intersection._handle_finite_sets#if:others/if:rest is S.EmptySet {lead}
XXX: Maybe this shortcut should be at the beginning. For large
FiniteSets it could much more efficient to process the other
sets first...

## Intersection._handle_finite_sets#if:others/if:rest.is_Intersection {lead}
Flatten the Intersection

## Intersection.as_relational {doc}
Rewrite an Intersection in terms of equalities and logic operators

## Complement.reduce {doc}

        Simplify a :class:`Complement`.

        

## Complement.as_relational {doc}
Rewrite a complement in terms of equalities and logic
        operators

## FiniteSet.__new__#assign:dargs {lead}
keep the form of the first canonical arg

## FiniteSet.__new__#for:i in reversed(list(ordered(args)))/if:i.is_Symbol/else/try/except:TypeError/assign:dargs[i] {lead}
e.g. i = class without args like `Interval`

## FiniteSet._complement#if:isinstance(other, Interval)/assign:nums, syms {lead}
Splitting in sub-intervals is only done for S.Reals;
other cases that need splitting will first pass through
Set._complement().

## FiniteSet._complement#if:isinstance(other, Interval)/for:m in self.args/if:m.is_number and m.is_real/elif:m.is_real == False/pass {trail}
drop non-reals

## FiniteSet._complement#if:isinstance(other, Interval)/for:m in self.args/if:m.is_number and m.is_real/else/call:syms.append/arg:m {trail}
various symbolic expressions

## FiniteSet._complement#if:isinstance(other, Interval)/if:other == S.Reals and nums != []/assign:intervals~1 {trail}
Build up a list of intervals between the elements

## FiniteSet._complement#if:isinstance(other, Interval)/if:other == S.Reals and nums != []/for:a, b in zip(nums[:-1], nums[1:])/call:intervals.append/arg:Interval(a, b, True, True)/arg:a {trail}
both open

## FiniteSet._complement#if:isinstance(other, Interval)/if:other == S.Reals and nums != []/elif:nums == [] {trail}
no splitting necessary or possible:

## FiniteSet._contains#if:other in self._args_set/else/return {lead}
evaluate=True is needed to override evaluate=False context;
we need Eq to do the evaluation

## FiniteSet.as_relational {doc}
Rewrite a FiniteSet in terms of equalities and logic operators. 

## FiniteSet._eval_rewrite_as_PowerSet {doc}
Rewriting method for a finite set to a power set.

## SymmetricDifference.as_relational {doc}
Rewrite a symmetric_difference in terms of equalities and
        logic operators

## DisjointUnion._eval_rewrite_as_Union {doc}

        Rewrites the disjoint union as the union of (``set`` x {``i``})
        where ``set`` is the element in ``sets`` at index = ``i``
        

## imageset#if:len(set_list) == 1/try/assign:r {lead}
TypeError if arg count != set dimensions

## imageset#if:len(set_list) == 1/if:isinstance(set, ImageSet)/if:len(set.lamda.variables) == 1 and len(f.variables) == 1 {lead}
XXX: Maybe this should just be:
f2 = set.lambda
fun = Lambda(f2.signature, f(*f2.expr))
return imageset(fun, *set.base_sets)

## is_function_invertible_in_set {doc}

    Checks whether function ``func`` is invertible when the domain is
    restricted to set ``setv``.
    

## is_function_invertible_in_set#if:func in (exp, log) {lead}
Functions known to always be invertible:

## is_function_invertible_in_set#if:(fdiff > 0) == True or (fdiff < 0) == True {lead}
monotonous functions:
TODO: check subsets (`func` in `setv`)

## is_function_invertible_in_set#return {lead}
TODO: support more

## simplify_union {doc}

    Simplify a :class:`Union` using known rules.

    Explanation
    ===========

    We first start with global rules like 'Merge all FiniteSets'

    Then we iterate through all pairs and ask the constituent sets if they
    can simplify themselves with any other constituent.  This process depends
    on ``union_sets(a, b)`` functions.
    

## simplify_union#if:not args {lead}
===== Global Rules =====

## simplify_union#assign:finite_sets {lead}
Merge all finite sets

## simplify_union#assign:args {lead}
===== Pair-wise Rules =====
Here we depend on rules built into the constituent sets

## simplify_union#while:new_args/for:s in args/for:t in args - {s}/if:new_set is not None {lead}
This returns None if s does not know how to intersect
with t. Returns the newly intersected set otherwise

## simplify_intersection {doc}

    Simplify an intersection using known rules.

    Explanation
    ===========

    We first start with global rules like
    'if any empty sets return empty set' and 'distribute any unions'

    Then we iterate through all pairs and ask the constituent sets if they
    can simplify themselves with any other constituent
    

## simplify_intersection#if:not args {lead}
===== Global Rules =====

## simplify_intersection#if:S.EmptySet in args {lead}
If any EmptySets return EmptySet

## simplify_intersection#assign:rv {lead}
Handle Finite sets

## simplify_intersection#for:s in args~1 {lead}
If any of the sets are unions, return a Union of Intersections

## simplify_intersection#assign:args {lead~1}
At this stage we are guaranteed not to have any
EmptySets, FiniteSets, or Unions in the intersection

## simplify_intersection#assign:args {lead~2}
===== Pair-wise Rules =====
Here we depend on rules built into the constituent sets

## simplify_intersection#while:new_args/for:s in args/for:t in args - {s}/assign:new_set/arg:s {post}
This returns None if s does not know how to intersect
with t. Returns the newly intersected set otherwise

## _handle_finite_sets#assign:fs_args, other {lead}
Handle finite sets:
