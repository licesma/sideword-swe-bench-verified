---
style: plain
---

## Set {doc}

    The base class for any kind of set.

    This is not meant to be used directly as a container of items. It does not
    behave like the builtin ``set``; see :class:`FiniteSet` for that.

    Real intervals are represented by the :class:`Interval` class and unions of
    sets by the :class:`Union` class. The empty set is represented by the
    :class:`EmptySet` class and available as a singleton as ``S.EmptySet``.
    

## Set._infimum_key {doc}

        Return infimum (if possible) else S.Infinity.
        

## Set.intersection {doc}

        Alias for :meth:`intersect()`
        

## Set.isdisjoint {doc}

        Alias for :meth:`is_disjoint()`
        

## Set._complement#if:isinstance(other, ProductSet) {lead}
this behaves as other - self

## Set._complement#param:self {post}
For each set consider it or it's complement
We need at least one of the sets to be complemented
Consider all 2^n combinations.
We can conveniently represent these options easily using a
ProductSet

## Set._complement#if:isinstance(other, ProductSet)/assign:switch_sets {lead}
XXX: this doesn't work if the dimensions of the sets isn't same.
A - B is essentially same as A if B has a different
dimensionality than A

## Set._complement#if:isinstance(other, ProductSet)/return {lead}
Union of all combinations but this one

## Set._complement#if:isinstance(other, ProductSet)/elif:isinstance(other, FiniteSet)/return {lead}
ignore those that are contained in self

## Set.issubset {doc}

        Alias for :meth:`is_subset()`
        

## Set.issuperset {doc}

        Alias for :meth:`is_superset()`
        

## Set.is_open#return {lead}
We can't confidently claim that an intersection exists

## ProductSet._contains#try/except:TypeError {trail}
maybe element isn't an iterable

## ProductSet.__iter__ {doc}

        A method which implements is_iterable property method.
        If self.is_iterable returns True (both constituent sets are iterable),
        then return the Cartesian Product. Otherwise, raise TypeError.
        

## Interval.__new__#if:not all(i.is_real is not False or i in inftys for i in (start, end)) {lead}
Only allow real intervals (use symbols with 'is_real=True').

## Interval.__new__#if:(end < start) == True {lead}
evaluate if possible

## Interval.__new__#if:start == S.NegativeInfinity {lead}
Make sure infinite interval end points are open.

## Interval.open {doc}
Return an interval including neither boundary.

## Interval.Lopen {doc}
Return an interval not including the left boundary.

## Interval.Ropen {doc}
Return an interval not including the right boundary.

## Interval.is_left_unbounded {doc}
Return ``True`` if the left endpoint is negative infinity. 

## Interval.is_right_unbounded {doc}
Return ``True`` if the right endpoint is positive infinity. 

## Interval.as_relational {doc}
Rewrite an interval in terms of inequalities and logic operators.

## Union.__new__#assign:args~1 {lead}
flatten inputs to merge intersections and iterables

## Union.__new__#if:evaluate {lead}
Reduce sets using known rules

## Union._complement#return {lead}
DeMorgan's Law

## Union._inf#import:sympy.functions.elementary.miscellaneous {lead}
We use Min so that sup is meaningful in combination with symbolic
interval end points.

## Union._sup#import:sympy.functions.elementary.miscellaneous {lead}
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

## Union.__iter__.roundrobin {lead}
roundrobin recipe taken from itertools documentation:
https://docs.python.org/2/library/itertools.html#recipes

## Union.__iter__.roundrobin {doc}
roundrobin('ABC', 'D', 'EF') --> A D E B F C

## Union.__iter__.roundrobin#assign:pending {lead}
Recipe credited to George Sakkis

## Intersection.__new__#assign:args~1 {lead}
flatten inputs to merge intersections and iterables

## Intersection.__new__#if:evaluate {lead}
Reduce sets using known rules

## Intersection._handle_finite_sets#for:x in s/if:c/else/pass {trail}
drop arg

## Intersection._handle_finite_sets#if:unk/while:fs_args/if:all(i == j for i, j in zip_longest( symbolic_s_list, (x for x in v if x.has(Symbol))))/for:x in non_symbolic_s {lead}
all the symbolic elements of `v` are the same
as in `s` so remove the non-symbol containing
expressions from `unk`, since they cannot be
contained

## Intersection._handle_finite_sets#if:unk/while:fs_args/if:all(i == j for i, j in zip_longest( symbolic_s_list, (x for x in v if x.has(Symbol))))/else/assign:contained {lead}
if only a subset of elements in `s` are
contained in `v` then remove them from `v`
and add this as a new arg

## Intersection._handle_finite_sets#if:unk/while:fs_args/if:all(i == j for i, j in zip_longest( symbolic_s_list, (x for x in v if x.has(Symbol))))/else/if:contained != symbolic_s_list/else/pass {trail}
for coverage

## Intersection._handle_finite_sets#if:unk/if:not other_sets/return {trail}
b/c we use evaluate=False below

## Intersection.as_relational {doc}
Rewrite an Intersection in terms of equalities and logic operators

## Complement.reduce {doc}

        Simplify a :class:`Complement`.

        

## FiniteSet._complement#if:isinstance(other, Interval)/if:other == S.Reals and nums != []/assign:syms {post}
Reals cannot contain elements other than numbers and symbols.

## FiniteSet._complement#if:isinstance(other, Interval)/if:other == S.Reals and nums != []/assign:intervals~1 {trail}
Build up a list of intervals between the elements

## FiniteSet._complement#if:isinstance(other, Interval)/if:other == S.Reals and nums != []/for:a, b in zip(nums[:-1], nums[1:])/call:intervals.append/arg:Interval(a, b, True, True)/arg:a {trail}
both open

## FiniteSet._contains#for:e in self._elements/assign:t {lead}
override global evaluation so we can use Eq to do
do the evaluation

## FiniteSet.as_relational {doc}
Rewrite a FiniteSet in terms of equalities and logic operators. 

## imageset#if:isinstance(args[0], (Symbol, tuple)) and len(args) > 2/else/if:isinstance(f, Lambda)/elif:isinstance(f, FunctionClass) or func_name(f) == '<lambda>' {lead}
like cos

## imageset#if:isinstance(args[0], (Symbol, tuple)) and len(args) > 2/else/if:isinstance(f, Lambda)/elif:isinstance(f, FunctionClass) or func_name(f) == '<lambda>'/if:len(set_list) == 1 {lead}
TODO: should we support a way to sympify `lambda`?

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

    Simplify a :class:`Union` using known rules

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

## simplify_union#while:new_args/for:s in args/for:t in args - set((s,))/if:new_set is not None {lead}
This returns None if s does not know how to intersect
with t. Returns the newly intersected set otherwise

## simplify_intersection {doc}

    Simplify an intersection using known rules

    We first start with global rules like
    'if any empty sets return empty set' and 'distribute any unions'

    Then we iterate through all pairs and ask the constituent sets if they
    can simplify themselves with any other constituent
    

## simplify_intersection#if:not args {lead}
===== Global Rules =====

## simplify_intersection#if:any(s.is_EmptySet for s in args) {lead}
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

## simplify_intersection#while:new_args/for:s in args/for:t in args - set((s,))/assign:new_set/arg:s {post}
This returns None if s does not know how to intersect
with t. Returns the newly intersected set otherwise

## _handle_finite_sets#assign:fs_args, other {lead}
Handle finite sets:
