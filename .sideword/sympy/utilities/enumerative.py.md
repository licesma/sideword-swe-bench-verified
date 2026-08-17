---
style: plain
---

## <module> {doc}

Algorithms and classes to support enumerative combinatorics.

Currently just multiset partitions, but more could be added.

Terminology (following Knuth, algorithm 7.1.2.5M TAOCP)
*multiset* aaabbcccc has a *partition* aaabc | bccc

The submultisets, aaabc and bccc of the partition are called
*parts*, or sometimes *vectors*.  (Knuth notes that multiset
partitions can be thought of as partitions of vectors of integers,
where the ith element of the vector gives the multiplicity of
element i.)

The values a, b and c are *components* of the multiset.  These
correspond to elements of a set, but in a multiset can be present
with a multiplicity greater than 1.

The algorithm deserves some explanation.

Think of the part aaabc from the multiset above.  If we impose an
ordering on the components of the multiset, we can represent a part
with a vector, in which the value of the first element of the vector
corresponds to the multiplicity of the first component in that
part. Thus, aaabc can be represented by the vector [3, 1, 1].  We
can also define an ordering on parts, based on the lexicographic
ordering of the vector (leftmost vector element, i.e., the element
with the smallest component number, is the most significant), so
that [3, 1, 1] > [3, 1, 0] and [3, 1, 1] > [2, 1, 4].  The ordering
on parts can be extended to an ordering on partitions: First, sort
the parts in each partition, left-to-right in decreasing order. Then
partition A is greater than partition B if A's leftmost/greatest
part is greater than B's leftmost part.  If the leftmost parts are
equal, compare the second parts, and so on.

In this ordering, the greatest partition of a given multiset has only
one part.  The least partition is the one in which the components
are spread out, one per part.

The enumeration algorithms in this file yield the partitions of the
argument multiset in decreasing order.  The main data structure is a
stack of parts, corresponding to the current partition.  An
important invariant is that the parts on the stack are themselves in
decreasing order.  This data structure is decremented to find the
next smaller partition.  Most often, decrementing the partition will
only involve adjustments to the smallest parts at the top of the
stack, much as adjacent integers *usually* differ only in their last
few digits.

Knuth's algorithm uses two main operations on parts:

Decrement - change the part so that it is smaller in the
  (vector) lexicographic order, but reduced by the smallest amount possible.
  For example, if the multiset has vector [5,
  3, 1], and the bottom/greatest part is [4, 2, 1], this part would
  decrement to [4, 2, 0], while [4, 0, 0] would decrement to [3, 3,
  1].  A singleton part is never decremented -- [1, 0, 0] is not
  decremented to [0, 3, 1].  Instead, the decrement operator needs
  to fail for this case.  In Knuth's pseudocode, the decrement
  operator is step m5.

Spread unallocated multiplicity - Once a part has been decremented,
  it cannot be the rightmost part in the partition.  There is some
  multiplicity that has not been allocated, and new parts must be
  created above it in the stack to use up this multiplicity.  To
  maintain the invariant that the parts on the stack are in
  decreasing order, these new parts must be less than or equal to
  the decremented part.
  For example, if the multiset is [5, 3, 1], and its most
  significant part has just been decremented to [5, 3, 0], the
  spread operation will add a new part so that the stack becomes
  [[5, 3, 0], [0, 0, 1]].  If the most significant part (for the
  same multiset) has been decremented to [2, 0, 0] the stack becomes
  [[2, 0, 0], [2, 0, 0], [1, 3, 1]].  In the pseudocode, the spread
  operation for one part is step m2.  The complete spread operation
  is a loop of steps m2 and m3.

In order to facilitate the spread operation, Knuth stores, for each
component of each part, not just the multiplicity of that component
in the part, but also the total multiplicity available for this
component in this part or any lesser part above it on the stack.

One added twist is that Knuth does not represent the part vectors as
arrays. Instead, he uses a sparse representation, in which a
component of a part is represented as a component number (c), plus
the multiplicity of the component in that part (v) as well as the
total multiplicity available for that component (u).  This saves
time that would be spent skipping over zeros.



## PartComponent {doc}
Internal class used in support of the multiset partitions
    enumerators and the associated visitor functions.

    Represents one component of one part of the current partition.

    A stack of these, plus an auxiliary frame array, f, represents a
    partition of the multiset.

    Knuth's pseudocode makes c, u, and v separate arrays.
    

## PartComponent.c {trail}
Component number

## PartComponent.u {trail}
The as yet unpartitioned amount in component c

## PartComponent.u {post}
*before* it is allocated by this triple

## PartComponent.v {trail}
Amount of c component in the current part

## PartComponent.v {post}
(v<=u).  An invariant of the representation is
that the next higher triple for this component
(if there is one) will have a value of u-v in
its u attribute.

## PartComponent.__repr__ {doc}
for debug/algorithm animation purposes

## PartComponent.__eq__ {doc}
Define  value oriented equality, which is useful for testers

## PartComponent.__ne__ {doc}
Defined for consistency with __eq__

## multiset_partitions_taocp {lead~1}
This function tries to be a faithful implementation of algorithm
7.1.2.5M in Volume 4A, Combinatoral Algorithms, Part 1, of The Art
of Computer Programming, by Donald Knuth.  This includes using
(mostly) the same variable names, etc.  This makes for rather
low-level Python.

## multiset_partitions_taocp {lead~2}
Changes from Knuth's pseudocode include
- use PartComponent struct/object instead of 3 arrays
- make the function a generator
- map (with some difficulty) the GOTOs to Python control structures.
- Knuth uses 1-based numbering for components, this code is 0-based
- renamed variable l to lpart.
- flag variable x takes on values True/False instead of 1/0


## multiset_partitions_taocp#assign:m {lead}
Important variables.
m is the number of components, i.e., number of distinct elements

## multiset_partitions_taocp#assign:n {lead}
n is the cardinality, total number of elements whether or not distinct

## multiset_partitions_taocp#assign:pstack {lead~1}
The main data structure, f segments pstack into parts.  See
list_visitor() for example code indicating how this internal
state corresponds to a partition.

## multiset_partitions_taocp#assign:pstack {lead~2}
Note: allocation of space for stack is conservative.  Knuth's
exercise 7.2.1.5.68 gives some indication of how to tighten this
bound, but this is not implemented.

## multiset_partitions_taocp#for:j in range(m) {lead}
Step M1 in Knuth (Initialize)
Initial state - entire multiset in one part.

## multiset_partitions_taocp#assign:f[0] {lead}
Other variables

## multiset_partitions_taocp#assign:b {trail}
in general, current stack frame is from a to b - 1

## multiset_partitions_taocp#while:True/while:True~1/assign:j {lead}
Step M2 (Subtract v from u)

## multiset_partitions_taocp#while:True/while:True~1/while:j < b/if:pstack[k].u == 0/else {trail}
x is True

## multiset_partitions_taocp#while:True/while:True~1/while:j < b/assign:j {post}
Note: x is True iff v has changed

## multiset_partitions_taocp#while:True/while:True~1/if:k > b {lead}
Step M3 (Push if nonzero.)

## multiset_partitions_taocp#while:True/while:True~1/if:k > b/assign:f[lpart + 1] {post}
Return to M2

## multiset_partitions_taocp#while:True/while:True~1/if:k > b/else/break {trail}
Continue to M4

## multiset_partitions_taocp#while:True/assign:state {lead}
M4  Visit a partition

## multiset_partitions_taocp#while:True/while:True~2 {lead}
M5 (Decrease v)

## multiset_partitions_taocp#while:True/while:True~2/if:j == a and pstack[j].v == 1/if:lpart == 0 {lead}
M6 (Backtrack)

## multiset_partitions_taocp#while:True/while:True~2/if:j == a and pstack[j].v == 1/assign:a {post}
Return to M5

## multiset_partitions_taocp#while:True/while:True~2/if:j == a and pstack[j].v == 1/else/break {trail}
GOTO M2

## factoring_visitor {lead}
--------------- Visitor functions for multiset partitions ---------------
A visitor takes the partition state generated by
multiset_partitions_taocp or other enumerator, and produces useful
output (such as the actual partition).

## MultisetPartitionTraverser.k1 {lead}
TRACING variables.  These are useful for gathering
statistics on the algorithm itself, but have no particular
benefit to a user of the code.

## MultisetPartitionTraverser.dp_stack {lead}
dp_stack is list of lists of (part_key, start_count) pairs

## MultisetPartitionTraverser.__init__#if:not hasattr(self, 'dp_map') {lead~1}
dp_map is map part_key-> count, where count represents the
number of multiset which are descendants of a part with this
key, **or any of its decrements**

## MultisetPartitionTraverser.__init__#if:not hasattr(self, 'dp_map') {lead~2}
Thus, when we find a part in the map, we add its count
value to the running total, cut off the enumeration, and
backtrack

## MultisetPartitionTraverser.db_trace {doc}
Useful for understanding/debugging the algorithms.  Not
        generally activated in end-user code.

## MultisetPartitionTraverser.db_trace#if:self.debug/raise:RuntimeError {lead}
XXX: animation_visitor is undefined... Clearly this does not
work and was not tested. Previous code in comments below.

## MultisetPartitionTraverser.db_trace#if:self.debug/raise:RuntimeError {post}
letters = 'abcdefghijklmnopqrstuvwxyz'
state = [self.f, self.lpart, self.pstack]
print("DBG:", msg,
     ["".join(part) for part in list_visitor(state, letters)],
     animation_visitor(state))

## MultisetPartitionTraverser._initialize_enumeration {lead}

Helper methods for enumeration


## MultisetPartitionTraverser._initialize_enumeration {doc}
Allocates and initializes the partition stack.

        This is called from the enumeration/counting routines, so
        there is no need to call it separately.

## MultisetPartitionTraverser._initialize_enumeration#assign:cardinality {lead}
cardinality is the total number of elements, whether or not distinct

## MultisetPartitionTraverser._initialize_enumeration#assign:self.pstack {lead}
pstack is the partition stack, which is segmented by
f into parts.

## MultisetPartitionTraverser._initialize_enumeration#for:j in range(num_components) {lead}
Initial state - entire multiset in one part.

## MultisetPartitionTraverser.decrement_part {lead}
The decrement_part() method corresponds to step M5 in Knuth's
algorithm.  This is the base version for enum_all().  Modified
versions of this method are needed if we want to restrict
sizes of the partitions produced.

## MultisetPartitionTraverser.decrement_part {doc}
Decrements part (a subrange of pstack), if possible, returning
        True iff the part was successfully decremented.

        If you think of the v values in the part as a multi-digit
        integer (least significant digit on the right) this is
        basically decrementing that integer, but with the extra
        constraint that the leftmost digit cannot be decremented to 0.

        Parameters
        ==========

        part
           The part, represented as a list of PartComponent objects,
           which is to be decremented.

        

## MultisetPartitionTraverser.decrement_part#for:j in range(plen - 1, -1, -1)/if:j == 0 and part[j].v > 1 or j > 0 and part[j].v > 0/assign:part[j].v {lead}
found val to decrement

## MultisetPartitionTraverser.decrement_part#for:j in range(plen - 1, -1, -1)/if:j == 0 and part[j].v > 1 or j > 0 and part[j].v > 0/for:k in range(j + 1, plen) {lead}
Reset trailing parts back to maximum

## MultisetPartitionTraverser.decrement_part_small {lead}
Version to allow number of parts to be bounded from above.
Corresponds to (a modified) step M5.

## MultisetPartitionTraverser.decrement_part_small {doc}
Decrements part (a subrange of pstack), if possible, returning
        True iff the part was successfully decremented.

        Parameters
        ==========

        part
            part to be decremented (topmost part on the stack)

        ub
            the maximum number of parts allowed in a partition
            returned by the calling traversal.

        Notes
        =====

        The goal of this modification of the ordinary decrement method
        is to fail (meaning that the subtree rooted at this part is to
        be skipped) when it can be proved that this part can only have
        child partitions which are larger than allowed by ``ub``. If a
        decision is made to fail, it must be accurate, otherwise the
        enumeration will miss some partitions.  But, it is OK not to
        capture all the possible failures -- if a part is passed that
        should not be, the resulting too-large partitions are filtered
        by the enumeration one level up.  However, as is usual in
        constrained enumerations, failing early is advantageous.

        The tests used by this method catch the most common cases,
        although this implementation is by no means the last word on
        this problem.  The tests include:

        1) ``lpart`` must be less than ``ub`` by at least 2.  This is because
           once a part has been decremented, the partition
           will gain at least one child in the spread step.

        2) If the leading component of the part is about to be
           decremented, check for how many parts will be added in
           order to use up the unallocated multiplicity in that
           leading component, and fail if this number is greater than
           allowed by ``ub``.  (See code for the exact expression.)  This
           test is given in the answer to Knuth's problem 7.2.1.5.69.

        3) If there is *exactly* enough room to expand the leading
           component by the above test, check the next component (if
           it exists) once decrementing has finished.  If this has
           ``v == 0``, this next component will push the expansion over the
           limit by 1, so fail.
        

## MultisetPartitionTraverser.decrement_part_small#if:self.lpart >= ub - 1/assign:self.p1 {trail}
increment to keep track of usefulness of tests

## MultisetPartitionTraverser.decrement_part_small#for:j in range(plen - 1, -1, -1)/if:j == 0 and (part[0].v - 1)*(ub - self.lpart) < part[0].u {lead}
Knuth's mod, (answer to problem 7.2.1.5.69)

## MultisetPartitionTraverser.decrement_part_small#for:j in range(plen - 1, -1, -1)/if:j == 0 and part[j].v > 1 or j > 0 and part[j].v > 0/assign:part[j].v {lead}
found val to decrement

## MultisetPartitionTraverser.decrement_part_small#for:j in range(plen - 1, -1, -1)/if:j == 0 and part[j].v > 1 or j > 0 and part[j].v > 0/for:k in range(j + 1, plen) {lead}
Reset trailing parts back to maximum

## MultisetPartitionTraverser.decrement_part_small#for:j in range(plen - 1, -1, -1)/if:j == 0 and part[j].v > 1 or j > 0 and part[j].v > 0/if:plen > 1 and part[1].v == 0 and (part[0].u - part[0].v) == ((ub - self.lpart - 1) * part[0].v) {lead}
Have now decremented part, but are we doomed to
failure when it is expanded?  Check one oddball case
that turns out to be surprisingly common - exactly
enough room to expand the leading component, but no
room for the second component, which has v=0.

## MultisetPartitionTraverser.decrement_part_large {doc}
Decrements part, while respecting size constraint.

        A part can have no children which are of sufficient size (as
        indicated by ``lb``) unless that part has sufficient
        unallocated multiplicity.  When enforcing the size constraint,
        this method will decrement the part (if necessary) by an
        amount needed to ensure sufficient unallocated multiplicity.

        Returns True iff the part was successfully decremented.

        Parameters
        ==========

        part
            part to be decremented (topmost part on the stack)

        amt
            Can only take values 0 or 1.  A value of 1 means that the
            part must be decremented, and then the size constraint is
            enforced.  A value of 0 means just to enforce the ``lb``
            size constraint.

        lb
            The partitions produced by the calling enumeration must
            have more parts than this value.

        

## MultisetPartitionTraverser.decrement_part_large#if:amt == 1/if:not self.decrement_part(part) {lead}
In this case we always need to increment, *before*
enforcing the "sufficient unallocated multiplicity"
constraint.  Easiest for this is just to call the
regular decrement method.

## MultisetPartitionTraverser.decrement_part_large#assign:min_unalloc {lead}
Next, perform any needed additional decrementing to respect
"sufficient unallocated multiplicity" (or fail if this is
not possible).

## MultisetPartitionTraverser.decrement_part_large#for:i in range(len(part) - 1, -1, -1)/if:i == 0/if:part[0].v > deficit/else/return {trail}
This shouldn't happen, due to above check

## MultisetPartitionTraverser.decrement_part_range {doc}
Decrements part (a subrange of pstack), if possible, returning
        True iff the part was successfully decremented.

        Parameters
        ==========

         part
            part to be decremented (topmost part on the stack)

        ub
            the maximum number of parts allowed in a partition
            returned by the calling traversal.

        lb
            The partitions produced by the calling enumeration must
            have more parts than this value.

        Notes
        =====

        Combines the constraints of _small and _large decrement
        methods.  If returns success, part has been decremented at
        least once, but perhaps by quite a bit more if needed to meet
        the lb constraint.
        

## MultisetPartitionTraverser.decrement_part_range#return {lead}
Constraint in the range case is just enforcing both the
constraints from _small and _large cases.  Note the 0 as the
second argument to the _large call -- this is the signal to
decrement only as needed to for constraint enforcement.  The
short circuiting and left-to-right order of the 'and'
operator is important for this to work correctly.

## MultisetPartitionTraverser.spread_part_multiplicity {doc}
Returns True if a new part has been created, and
        adjusts pstack, f and lpart as needed.

        Notes
        =====

        Spreads unallocated multiplicity from the current top part
        into a new part created above the current on the stack.  This
        new part is constrained to be less than or equal to the old in
        terms of the part ordering.

        This call does nothing (and returns False) if the current top
        part has no unallocated multiplicity.

        

## MultisetPartitionTraverser.spread_part_multiplicity#assign:j {trail}
base of current top part

## MultisetPartitionTraverser.spread_part_multiplicity#assign:k {trail}
ub of current; potential base of next

## MultisetPartitionTraverser.spread_part_multiplicity#assign:base {trail}
save for later comparison

## MultisetPartitionTraverser.spread_part_multiplicity#assign:changed {trail}
Set to true when the new part (so far) is

## MultisetPartitionTraverser.spread_part_multiplicity#assign:changed {post}
strictly less than (as opposed to less than
or equal) to the old.

## MultisetPartitionTraverser.spread_part_multiplicity#for:j in range(self.f[self.lpart], self.f[self.lpart + 1])/if:self.pstack[k].u == 0/else/if:changed {trail}
Put all available multiplicity in this part

## MultisetPartitionTraverser.spread_part_multiplicity#for:j in range(self.f[self.lpart], self.f[self.lpart + 1])/if:self.pstack[k].u == 0/else/if:changed/else {trail}
Still maintaining ordering constraint

## MultisetPartitionTraverser.spread_part_multiplicity#if:k > base/assign:self.lpart {lead}
Adjust for the new part on stack

## MultisetPartitionTraverser.top_part {doc}
Return current top part on the stack, as a slice of pstack.

        

## MultisetPartitionTraverser.enum_all {lead}
Same interface and functionality as multiset_partitions_taocp(),
but some might find this refactored version easier to follow.

## MultisetPartitionTraverser.enum_all#while:True/assign:state {lead}
M4  Visit a partition

## MultisetPartitionTraverser.enum_all#while:True/while:not self.decrement_part(self.top_part()) {lead}
M5 (Decrease v)

## MultisetPartitionTraverser.enum_all#while:True/while:not self.decrement_part(self.top_part())/if:self.lpart == 0 {lead}
M6 (Backtrack)

## MultisetPartitionTraverser.enum_small#assign:self.discarded {lead}
Keep track of iterations which do not yield a partition.
Clearly, we would like to keep this number small.

## MultisetPartitionTraverser.enum_small#while:True/while:self.spread_part_multiplicity()/else/assign:state {lead}
M4  Visit a partition

## MultisetPartitionTraverser.enum_small#while:True/while:not self.decrement_part_small(self.top_part(), ub) {lead}
M5 (Decrease v)

## MultisetPartitionTraverser.enum_small#while:True/while:not self.decrement_part_small(self.top_part(), ub)/if:self.lpart == 0 {lead}
M6 (Backtrack)

## MultisetPartitionTraverser.enum_large#while:True/while:self.spread_part_multiplicity()/if:not self.decrement_part_large(self.top_part(), 0, lb)/assign:self.discarded {lead}
Failure here should be rare/impossible

## MultisetPartitionTraverser.enum_large#while:True/if:good_partition {lead}
M4  Visit a partition

## MultisetPartitionTraverser.enum_large#while:True/while:not self.decrement_part_large(self.top_part(), 1, lb) {lead}
M5 (Decrease v)

## MultisetPartitionTraverser.enum_large#while:True/while:not self.decrement_part_large(self.top_part(), 1, lb)/if:self.lpart == 0 {lead}
M6 (Backtrack)

## MultisetPartitionTraverser.enum_range#assign:self.discarded {lead}
combine the constraints of the _large and _small
enumerations.

## MultisetPartitionTraverser.enum_range#while:True/while:self.spread_part_multiplicity()/if:not self.decrement_part_large(self.top_part(), 0, lb)/call:self.db_trace {lead}
Failure here - possible in range case?

## MultisetPartitionTraverser.enum_range#while:True/if:good_partition {lead}
M4  Visit a partition

## MultisetPartitionTraverser.enum_range#while:True/while:not self.decrement_part_range(self.top_part(), lb, ub) {lead}
M5 (Decrease v)

## MultisetPartitionTraverser.enum_range#while:True/while:not self.decrement_part_range(self.top_part(), lb, ub)/if:self.lpart == 0 {lead}
M6 (Backtrack)

## MultisetPartitionTraverser.count_partitions_slow {doc}
Returns the number of partitions of a multiset whose elements
        have the multiplicities given in ``multiplicities``.

        Primarily for comparison purposes.  It follows the same path as
        enumerate, and counts, rather than generates, the partitions.

        See Also
        ========

        count_partitions
            Has the same calling interface, but is much faster.

        

## MultisetPartitionTraverser.pcount {lead}
number of partitions so far in the enumeration

## MultisetPartitionTraverser.count_partitions_slow#while:True/assign:self.pcount {lead}
M4  Visit (count) a partition

## MultisetPartitionTraverser.count_partitions_slow#while:True/while:not self.decrement_part(self.top_part()) {lead}
M5 (Decrease v)

## MultisetPartitionTraverser.count_partitions_slow#while:True/while:not self.decrement_part(self.top_part())/if:self.lpart == 0 {lead}
M6 (Backtrack)

## MultisetPartitionTraverser.count_partitions#assign:self.pcount {lead}
number of partitions so far in the enumeration

## MultisetPartitionTraverser.count_partitions#assign:self.dp_stack {lead}
dp_stack is list of lists of (part_key, start_count) pairs

## MultisetPartitionTraverser.count_partitions#while:True/while:self.spread_part_multiplicity()/assign:pkey/arg:self.top_part() {post}
Already have a cached value for the count of the
subtree rooted at this part.  Add it to the
running counter, and break out of the spread
loop.  The -1 below is to compensate for the
leaf that this code path would otherwise find,
and which gets incremented for below.

## MultisetPartitionTraverser.count_partitions#while:True/assign:self.pcount {lead}
M4  count a leaf partition

## MultisetPartitionTraverser.count_partitions#while:True/while:not self.decrement_part(self.top_part()) {lead}
M5 (Decrease v)

## MultisetPartitionTraverser.count_partitions#while:True/while:not self.decrement_part(self.top_part())/for:key, oldcount in self.dp_stack.pop() {lead}
M6 (Backtrack)

## MultisetPartitionTraverser.count_partitions#while:True/assign:pkey {lead}
At this point have successfully decremented the part on
the stack and it does not appear in the cache.  It needs
to be added to the list at the top of dp_stack

## part_key {doc}
Helper for MultisetPartitionTraverser.count_partitions that
    creates a key for ``part``, that only includes information which can
    affect the count for that part.  (Any irrelevant information just
    reduces the effectiveness of dynamic programming.)

    Notes
    =====

    This member function is a candidate for future exploration. There
    are likely symmetries that can be exploited to coalesce some
    ``part_key`` values, and thereby save space and improve
    performance.

    

## part_key#assign:rval {lead}
The component number is irrelevant for counting partitions, so
leave it out of the memo key.
