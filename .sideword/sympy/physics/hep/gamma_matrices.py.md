---
style: plain
---

## LorentzIndex {lead}
DiracSpinorIndex = TensorIndexType('DiracSpinorIndex', dim=4, dummy_name="S")

## extract_type_tens {doc}

    Extract from a ``TensExpr`` all tensors with `component`.

    Returns two tensor expressions:

    * the first contains all ``Tensor`` of having `component`.
    * the second contains all remaining.


    

## extract_type_tens#assign:new_expr {lead}
Collect all gamma matrices of the same dimension

## simplify_gpgp._simplify_gpgp#while:hit/for:i, ai in enumerate(a[:-1])/if:len(a) == 2/assign:tx {trail}
eye(4)

## simplify_gpgp._simplify_gpgp#if:tv/return {lead}
t = t.replace(lambda x: x.is_Matrix, lambda x: 1)

## simplify_gpgp#while:1 {lead}
this would be better off with pattern matching

## _trace_single_line._trace_single_line1#assign:hit {lead}
gamma matirices are in a[i:j]

## _trace_single_line._trace_single_line1#if:numG % 2 == 1/elif:numG > 4/assign:a {lead}
find the open matrix indices and connect them:

## _gamma_trace1#assign:gctr {trail}
FIXME specific for d=4

## _gamma_trace1#if:n%2 == 1/return {lead}
return TensMul.from_data(S.Zero, [], [], [])

## kahane_simplify#assign:free {post}
spinor_free = [_ for _ in expression.free_in_args if _[1] != 0]

## kahane_simplify#assign:dum~1 {lead}
if len(spinor_free) == 2:
    spinor_free.sort(key=lambda x: x[2])
    assert spinor_free[0][1] == 1 and spinor_free[-1][1] == 2
    assert spinor_free[0][2] == 0
elif spinor_free:
    raise ValueError('spinor indices do not match')

## kahane_simplify#if:len(dum) == 0 {trail}
or GammaMatrixHead:

## kahane_simplify#if:len(dum) == 0/return {lead}
no contractions in `expression`, just return it.

## kahane_simplify#assign:first_dum_pos {lead}
find the `first_dum_pos`, i.e. the position of the first contracted
gamma matrix, Kahane's algorithm as described in his paper requires the
gamma matrix expression to start with a contracted gamma matrix, this is
a workaround which ignores possible initial free indices, and re-adds
them later.

## kahane_simplify#assign:total_number {lead}
for p1, p2, a1, a2 in expression.dum_in_args:
    if p1 != 0 or p2 != 0:
        # only Lorentz indices, skip Dirac indices:
        continue
    first_dum_pos = min(p1, p2)
    break

## kahane_simplify#assign:index_is_free {lead}
`index_is_free` is a list of booleans, to identify index position
and whether that index is free or dummy.

## kahane_simplify#assign:links {lead}
`links` is a dictionary containing the graph described in Kahane's paper,
to every key correspond one or two values, representing the linked indices.
All values in `links` are integers, negative numbers are used in the case
where it is necessary to insert gamma matrices between free indices, in
order to make Kahane's algorithm work (see paper).

## kahane_simplify#assign:cum_sign {lead}
`cum_sign` is a step variable to mark the sign of every index, see paper.

## kahane_simplify#assign:cum_sign_list {lead}
`cum_sign_list` keeps storage for all `cum_sign` (every index).

## kahane_simplify#assign:resulting_coeff~1 {lead}
multiply `resulting_coeff` by the coefficient parameter, the rest
of the algorithm ignores a scalar coefficient.

## kahane_simplify#assign:resulting_indices {lead}
initialize a list of lists of indices. The outer list will contain all
additive tensor expressions, while the inner list will contain the
free indices (rearranged according to the algorithm).

## kahane_simplify#assign:connected_components {lead}
start to count the `connected_components`, which together with the number
of contractions, determines a -1 or +1 factor to be multiplied.

## kahane_simplify#for:i, is_free in enumerate(index_is_free) {lead}
First loop: here we fill `cum_sign_list`, and draw the links
among consecutive indices (they are stored in `links`). Links among
non-consecutive indices will be drawn later.

## kahane_simplify#for:i, is_free in enumerate(index_is_free)/if:i < first_dum_pos {lead}
if `expression` starts with free indices, they are ignored here;
they are later added as they are to the beginning of all
`resulting_indices` list of lists of indices.

## kahane_simplify#for:i, is_free in enumerate(index_is_free)/if:is_free/if:block_free_count > 1 {lead}
if previous index was free as well, draw an arch in `links`.

## kahane_simplify#for:i, is_free in enumerate(index_is_free)/if:is_free/else/assign:cum_sign {lead}
Change the sign of the index (`cum_sign`) if the number of free
indices preceding it is even.

## kahane_simplify#for:i, is_free in enumerate(index_is_free)/if:is_free/else/if:block_free_count == 0 and i != first_dum_pos/if:cum_sign == -1 {lead}
check if there are two consecutive dummy indices:
in this case create virtual indices with negative position,
these "virtual" indices represent the insertion of two
gamma^0 matrices to separate consecutive dummy indices, as
Kahane's algorithm requires dummy indices to be separated by
free indices. The product of two gamma^0 matrices is unity,
so the new expression being examined is the same as the
original one.

## kahane_simplify#for:i in dum {lead}
The previous loop has only created links between consecutive free indices,
it is necessary to properly create links among dummy (contracted) indices,
according to the rules described in Kahane's paper. There is only one exception
to Kahane's rules: the negative indices, which handle the case of some
consecutive free indices (Kahane's paper just describes dummy indices
separated by free indices, hinting that free indices can be added without
altering the expression result).

## kahane_simplify#for:i in dum/assign:pos1 {lead}
get the positions of the two contracted indices:

## kahane_simplify#for:i in dum/call:links[pos1].append {lead}
create Kahane's upper links, i.e. the upper arcs between dummy
(i.e. contracted) indices:

## kahane_simplify#for:i in dum/assign:linkpos1 {lead~1}
create Kahane's lower links, this corresponds to the arcs below
the line described in the paper:

## kahane_simplify#for:i in dum/assign:linkpos1 {lead~2}
first we move `pos1` and `pos2` according to the sign of the indices:

## kahane_simplify#for:i in dum/if:linkpos1 >= total_number {lead~1}
otherwise, perform some checks before creating the lower arcs:

## kahane_simplify#for:i in dum/if:linkpos1 >= total_number {lead~2}
make sure we are not exceeding the total number of indices:

## kahane_simplify#for:i in dum/if:linkpos1 < first_dum_pos {lead}
make sure we are not below the first dummy index in `expression`:

## kahane_simplify#for:i in dum/if:(-1-linkpos1) in links {lead}
check if the previous loop created "virtual" indices between dummy
indices, in such a case relink `linkpos1` and `linkpos2`:

## kahane_simplify#for:i in dum/if:linkpos1 >= 0 and not index_is_free[linkpos1] {lead}
move only if not next to free index:

## kahane_simplify#for:i in dum/if:linkpos2 not in links[linkpos1] {lead}
create the lower arcs:

## kahane_simplify#assign:pointer {lead}
This loop starts from the `first_dum_pos` index (first dummy index)
walks through the graph deleting the visited indices from `links`,
it adds a gamma matrix for every free index in encounters, while it
completely ignores dummy indices and virtual indices.

## kahane_simplify#while:links {lead~1}
The following loop removes the remaining connected components in `links`.
If there are free indices inside a connected component, it gives a
contribution to the resulting expression given by the factor
`gamma_a gamma_b ... gamma_z + gamma_z ... gamma_b gamma_a`, in Kahanes's
paper represented as  {gamma_a, gamma_b, ... , gamma_z},
virtual indices are ignored. The variable `connected_components` is
increased by one for every connected component this loop encounters.

## kahane_simplify#while:links {lead~2}
If the connected component has virtual and dummy indices only
(no free indices), it contributes to `resulting_indices` by a factor of two.
The multiplication by two is a result of the
factor {gamma^0, gamma^0} = 2 I, as it appears in Kahane's paper.
Note: curly brackets are meant as in the paper, as a generalized
multi-element anticommutator!

## kahane_simplify#while:links/assign:prepend_indices {lead}
the inner loop erases the visited indices from `links`, and it adds
all free indices to `prepend_indices` list, virtual indices are
ignored.

## kahane_simplify#while:links/if:len(prepend_indices) == 0 {lead}
if `prepend_indices` is void, it means there are no free indices
in the loop (and it can be shown that there must be a virtual index),
loops of virtual indices only contribute by a factor of two:

## kahane_simplify#while:links/if:len(prepend_indices) == 0/else {lead}
otherwise, add the free indices in `prepend_indices` to
the `resulting_indices`:

## kahane_simplify#assign:resulting_coeff~2 {lead}
sign correction, as described in Kahane's paper:

## kahane_simplify#assign:resulting_coeff~3 {lead}
power of two factor, as described in Kahane's paper:

## kahane_simplify#for:i in range(0, first_dum_pos) {lead}
If `first_dum_pos` is not zero, it means that there are trailing free gamma
matrices in front of `expression`, so multiply by them:
