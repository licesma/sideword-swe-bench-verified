---
style: plain
---

## <module>#import:itertools~2 {lead}
For backwards compatibility

## <module>#import:sympy.utilities.enumerative {lead}
this is the logical location of these functions

## is_palindromic#return {lead}
if length is odd, middle element will be ignored

## unflatten {doc}
Group ``iter`` into tuples of length ``n``. Raise an error if
    the length of ``iter`` is not a multiple of ``n``.
    

## _iproduct2 {doc}
Cartesian product of two possibly infinite iterables

## variations#if:not repetition/if:len(seq) < n/return/arg:() {trail}
0 length iterator

## variations#if:not repetition/else/if:n == 0/return/arg:((),)/item:() {trail}
yields 1 empty tuple

## filter_symbols {doc}

    Only yield elements from `iterator` that do not occur in `exclude`.

    Parameters
    ==========

    iterator : iterable
        iterator to take elements from

    exclude : iterable
        elements to exclude

    Returns
    =======

    iterator : iterator
        filtered iterator
    

## numbered_symbols {doc}

    Generate an infinite stream of Symbols consisting of a prefix and
    increasing subscripts provided that they do not occur in ``exclude``.

    Parameters
    ==========

    prefix : str, optional
        The prefix to use. By default, this function will generate symbols of
        the form "x0", "x1", etc.

    cls : class, optional
        The class to use. By default, it uses ``Symbol``, but you can also use ``Wild`` or ``Dummy``.

    start : int, optional
        The start number.  By default, it is 0.

    Returns
    =======

    sym : Symbol
        The subscripted symbols.
    

## numbered_symbols#if:cls is None/import:sympy.core {lead}
We can't just make the default cls=Symbol because it isn't
imported yet.

## take {doc}
Return ``n`` items from ``iter`` iterator. 

## dict_merge {doc}
Merge dictionaries into a single dictionary. 

## strongly_connected_components#assign:V, E {lead}
Map from a vertex to its neighbours

## _strongly_connected_components {doc}
More efficient internal routine for strongly_connected_components

## _strongly_connected_components#param:V {post}

Here V is an iterable of vertices and Gmap is a dict mapping each vertex
to a list of neighbours e.g.:

  V = [0, 1, 2, 3]
  Gmap = {0: [2, 3], 1: [0]}

For a large graph these data structures can often be created more
efficiently then those expected by strongly_connected_components() which
in this case would be

  V = [0, 1, 2, 3]
  Gmap = [(0, 2), (0, 3), (1, 0)]

XXX: Maybe this should be the recommended function to use instead...


## _strongly_connected_components#assign:lowlink {lead}
Non-recursive Tarjan's algorithm:

## _strongly_connected_components.finish#if:lowlink[v1] == indices[v1] {lead}
Finished a component?

## _strongly_connected_components#for:v in V/while:callstack/if:v2 is nomore {lead}
Finished children of v1?

## _strongly_connected_components#for:v in V/while:callstack/if:v2 is nomore/elif:v2 not in indices {lead}
Recurse on v2

## _strongly_connected_components#return {lead}
Reverse topological sort order:

## connected_components#assign:V, E {lead}
Duplicate edges both ways so that the graph is effectively undirected
and return the strongly connected components:

## least_rotation#assign:S {trail}
Concatenate string to it self to avoid modular arithmetic

## least_rotation#assign:f {trail}
Failure function

## least_rotation#assign:k {trail}
Least rotation of string found so far

## multiset_combinations#if:g is None/else/assign:N {lead}
not checking counts since g is intended for internal use

## _partition#if:m is None/elif:isinstance(vector, int) {trail}
entered as m, vector

## multiset_partitions#if:isinstance(multiset, int) {lead}
This function looks at the supplied input and dispatches to
several special-case routines as they apply.

## multiset_partitions#if:isinstance(multiset, int)/for:nc, q in _set_partitions(n) {lead}
If m is not None, it can sometimes be faster to use
MultisetPartitionTraverser.enum_range() even for inputs
which are sets.  Since the _set_partitions code is quite
fast, this is only advantageous when the overall set
partitions outnumber those with the desired number of parts
by a large factor.  (At least 60.)  Such a switch is not
currently implemented.

## multiset_partitions#if:not has_variety(multiset)/assign:n {lead}
Only one component, repeated n times.  The resulting
partitions correspond to partitions of integer n.

## multiset_partitions#if:not has_variety(multiset)/else/assign:elements, multiplicities {lead}
Split the information of the multiset into two lists -
one of the elements themselves, and one (of the same length)
giving the number of repeats for the corresponding element.

## multiset_partitions#if:not has_variety(multiset)/else/if:len(elements) < len(multiset)/if:m {lead}
General case - multiset with more than one distinct element
and at least one element repeated more than once.

## multiset_partitions#if:not has_variety(multiset)/else/if:len(elements) < len(multiset)/else/for:nc, q in _set_partitions(n) {lead}
Set partitions case - no repeated elements. Pretty much
same as int argument case above, with same possible, but
currently unimplemented optimization for some cases when
m is not None

## partitions#if:n <= 0 or m is not None and m < 1 or k is not None and k < 1 or m and k and m*k < n/if:size {lead}
the empty set is the only way to handle these inputs
and returning {} to represent it is consistent with
the counting convention, e.g. nT(0) == 1.

## partitions#assign:keys/item:k {trail}
ms.keys(), from largest to smallest

## partitions#while:keys != [1]/if:keys[-1] == 1 {lead}
Reuse any 1's.

## partitions#while:keys != [1]/while:1/assign:i~1 {lead}
Let i be the smallest key larger than 1.  Reuse one
instance of i.

## partitions#while:keys != [1]/while:1/assign:i~2 {lead}
Break the remainder into pieces of size i-1.

## ordered_partitions#if:n < 1 or m is not None and m < 1/yield {lead}
the empty set is the only way to handle these inputs
and returning {} to represent it is consistent with
the counting convention, e.g. nT(0) == 1.

## ordered_partitions#if:m is None/assign:a {lead}
The list `a`'s leading elements contain the partition in which
y is the biggest element and x is either the same as y or the
2nd largest element; v and w are adjacent element indices
to which x and y are being assigned, respectively.

## ordered_partitions#if:m is None/else/for:b in range(1, n//m + 1) {lead}
recursively generate partitions of size m

## uniq.check#if:n is not None and len(seq) != n {lead}
check that size of seq did not change during iteration;
if n == None the object won't support size changing, e.g.
an iterator can't be changed

## generate_bell#if:n == 1/else/while:True/assign:big {lead}
find biggest element with op

## generate_bell#if:n == 1/else/while:True/assign:big/item:None {trail}
idx, value

## generate_bell#if:n == 1/else/while:True/if:i is None/break {trail}
there are no ops left

## generate_bell#if:n == 1/else/while:True/assign:j {lead}
swap it with neighbor in the indicated direction

## generate_bell#if:n == 1/else/while:True/if:j == 0 or j == m or l[j + op[j]] > l[j] {lead}
if it landed at the end or if the neighbor in the same
direction is bigger then turn off op

## generate_bell#if:n == 1/else/while:True/for:i in range(j) {lead}
any element bigger to the left gets +1 op

## generate_bell#if:n == 1/else/while:True/for:i in range(j + 1, n) {lead}
any element bigger to the right gets -1 op

## multiset_derangements#try {lead}
create multiset dictionary of hashable elements or else
remap elements to integers

## multiset_derangements#try/except:TypeError/assign:key {lead}
give each element a canonical integer value

## multiset_derangements#assign:mx/arg:ms.values() {trail}
max repetition of any element

## multiset_derangements#assign:n/arg:s {trail}
the number of elements

## multiset_derangements#if:mx*2 > n {lead~1}
\# special cases

## multiset_derangements#if:mx*2 > n {lead~2}
1) one element has more than half the total cardinality of s: no
derangements are possible.

## multiset_derangements#if:len(ms) == n {lead}
2) all elements appear once: singletons

## multiset_derangements#for:M in ms {lead}
find the first element that is repeated the most to place
in the following two special cases where the selection
is unambiguous: either there are two elements with multiplicity
of mx or else there is only one with multiplicity mx

## multiset_derangements#assign:inonM {trail}
location of non-M

## multiset_derangements#assign:iM {trail}
locations of M

## multiset_derangements#if:2*mx == n {lead}
3) half are the same

## multiset_derangements#if:2*mx == n/for:i in inonM {lead}
M goes into non-M locations

## multiset_derangements#if:2*mx == n/for:p in multiset_permutations([s[i] for i in inonM]) {lead}
permutations of non-M go to M locations

## multiset_derangements#if:2*mx == n/assign:rv[:] {lead}
clean-up (and encourages proper use of routine)

## multiset_derangements#if:n - 2*mx == 1 and len(ms.values()) == n - mx + 1 {lead}
4) single repeat covers all but 1 of the non-repeats:
if there is one repeat then the multiset of the values
of ms would be {mx: 1, 1: n - mx}, i.e. there would
be n - mx + 1 values with the condition that n - 2*mx = 1

## multiset_derangements#if:n - 2*mx == 1 and len(ms.values()) == n - mx + 1/assign:rv[:] {lead}
clean-up (and encourages proper use of routine)

## multiset_derangements.finish_derangements {lead}
\# general case is handled with 3 helpers:
   1) `finish_derangements` will place the last two elements
      which have arbitrary multiplicities, e.g. for multiset
      {c: 3, a: 2, b: 2}, the last two elements are a and b
   2) `iopen` will tell where a given element can be placed
   3) `do` will recursively place elements into subsets of
       valid locations

## multiset_derangements.finish_derangements {doc}
Place the last two elements into the partially completed
        derangement, and yield the results.
        

## multiset_derangements.finish_derangements#assign:a {trail}
penultimate element

## multiset_derangements.finish_derangements#assign:b {trail}
last element to be placed

## multiset_derangements.finish_derangements#assign:forced_a {lead}
split the indexes of the not-already-assigned elemements of rv into
three categories

## multiset_derangements.finish_derangements#assign:forced_a {trail}
positions which must have an a

## multiset_derangements.finish_derangements#assign:forced_b {trail}
positions which must have a b

## multiset_derangements.finish_derangements#assign:open_free {trail}
positions which could take either

## multiset_derangements.finish_derangements#if:len(forced_a) > a_ct or len(forced_b) > b_ct/return {lead}
No derangement possible

## multiset_derangements.finish_derangements#for:a_place in combinations(open_free, a_ct - len(forced_a))/for:i in open_free~1/if:rv[i] is None {trail}
anything not in the subset is set to b

## multiset_derangements.finish_derangements#for:a_place in combinations(open_free, a_ct - len(forced_a))/for:i in open_free~2 {lead}
Clean up/undo the final placements

## multiset_derangements.finish_derangements#for:i in forced_a~2 {lead}
additional cleanup - clear forced_a, forced_b

## multiset_derangements.iopen#return {lead}
return indices at which element v can be placed in rv:
locations which are not already occupied if that location
does not already contain v in the same location of s

## multiset_derangements.do#if:j == 1/yield {lead}
handle the last two elements (regardless of multiplicity)
with a special method

## multiset_derangements.do#if:j == 1/else/assign:M, mx {lead}
place the mx elements of M into a subset of places
into which it can be replaced

## multiset_derangements.do#if:j == 1/else/for:i in combinations(iopen(M), mx)/for:ii in i~1 {lead}
place M

## multiset_derangements.do#if:j == 1/else/for:i in combinations(iopen(M), mx)/yield {lead}
recursively place the next element

## multiset_derangements.do#if:j == 1/else/for:i in combinations(iopen(M), mx)/for:ii in i~2 {lead}
mark positions where M was placed as once again
open for placement of other elements

## multiset_derangements#assign:take {lead}
process elements in order of canonically decreasing multiplicity

## random_derangement.shuffle {doc}
Knuth shuffle

## random_derangement.pick {doc}
shuffle rv and return the first n values
        

## random_derangement#assign:M, mx {lead}
if there are not enough spaces for the most
plentiful element to move to then some of them
will have to stay in place

## random_derangement#if:n == len(ms) {lead}
the normal derangement calculated from here

## random_derangement#if:n == len(ms)/assign:rv {lead}
approx 1/3 will succeed

## random_derangement#if:n == len(ms)/else/assign:rv {lead}
general case

## random_derangement#if:n == len(ms)/else/while:True/while:j > -len(ms) {trail}
do most numerous first

## random_derangement#if:n == len(ms)/else/while:True/while:j > -len(ms)/if:len(opts) < c/break {trail}
try again

## _set_derangements {doc}

    yield derangements of items in ``s`` which are assumed to contain
    no repeated elements
    

## bracelets {doc}
Wrapper to necklaces to return a free (unrestricted) necklace.

## minlex#return {lead}
Convert to tuple, unless we started with a string.

## kbins.partition#if:len(lista) == 1 or bins == 1 {lead}
 EnricoGiampieri's partition generator from
 https://stackoverflow.com/questions/13131491/
 partition-n-items-into-k-bins-in-python-lazily

## roundrobin {doc}
roundrobin recipe taken from itertools documentation:
    https://docs.python.org/3/library/itertools.html#recipes

    roundrobin('ABC', 'D', 'EF') --> A D E B F C

    Recipe credited to George Sakkis
    

## NotIterable {doc}

    Use this as mixin when creating a class which is not supposed to
    return true when iterable() is called on its instances because
    calling list() on the instance, for example, would result in
    an infinite loop.
    
