---
style: plain
---

## <module>#import:sympy.core.compatibility~1 {lead}
this is the logical location of these functions

## is_palindromic#return {lead}
if length is odd, middle element will be ignored

## unflatten {doc}
Group ``iter`` into tuples of length ``n``. Raise an error if
    the length of ``iter`` is not a multiple of ``n``.
    

## _iproduct2 {doc}
Cartesian product of two possibly infinite iterables

## interactive_traversal {doc}
Traverse a tree asking a user which branch to choose. 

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
    

## numbered_symbols#if:cls is None/import:sympy {lead}
We can't just make the default cls=Symbol because it isn't
imported yet.

## take {doc}
Return ``n`` items from ``iter`` iterator. 

## dict_merge {doc}
Merge dictionaries into a single dictionary. 

## strongly_connected_components#assign:V, E {lead}
Map from a vertex to its neighbours

## strongly_connected_components#assign:lowlink {lead}
Non-recursive Tarjan's algorithm:

## strongly_connected_components.finish#if:lowlink[v1] == indices[v1] {lead}
Finished a component?

## strongly_connected_components#for:v in V/while:callstack/if:v2 is nomore {lead}
Finished children of v1?

## strongly_connected_components#for:v in V/while:callstack/if:v2 is nomore/elif:v2 not in indices {lead}
Recurse on v2

## strongly_connected_components#return {lead}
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

## _partition#if:m is None/elif:type(vector) is int {trail}
entered as m, vector

## multiset_partitions#if:type(multiset) is int {lead}
This function looks at the supplied input and dispatches to
several special-case routines as they apply.

## multiset_partitions#if:type(multiset) is int/for:nc, q in _set_partitions(n) {lead}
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
    https://docs.python.org/2/library/itertools.html#recipes

    roundrobin('ABC', 'D', 'EF') --> A D E B F C

    Recipe credited to George Sakkis
    
