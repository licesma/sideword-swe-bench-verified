---
style: plain
---

## PermutationGroup.__new__ {doc}
The default constructor. Accepts Cycle and Permutation forms.
        Removes duplicates unless ``dups`` keyword is ``False``.
        

## PermutationGroup.__new__#assign:obj._base {lead}
these attributes are assigned after running schreier_sims

## PermutationGroup.__new__#assign:obj._random_gens {lead}
these attributes are assigned after running _random_pr_init

## PermutationGroup.__new__#assign:obj._fp_presentation {lead}
finite presentation of the group as an instance of `FpGroup`

## PermutationGroup.__eq__#if:set_self_gens == set_other_gens {lead}
before reaching the general case there are also certain
optimisation and obvious cases requiring less or no actual
computation.

## PermutationGroup.__eq__#for:gen1 in set_self_gens {lead}
in the most general case it will check that each generator of
one group belongs to the other PermutationGroup and vice-versa

## PermutationGroup._random_pr_init {doc}
Initialize random generators for the product replacement algorithm.

        Explanation
        ===========

        The implementation uses a modification of the original product
        replacement algorithm due to Leedham-Green, as described in [1],
        pp. 69-71; also, see [2], pp. 27-29 for a detailed theoretical
        analysis of the original product replacement algorithm, and [4].

        The product replacement algorithm is used for producing random,
        uniformly distributed elements of a group `G` with a set of generators
        `S`. For the initialization ``_random_pr_init``, a list ``R`` of
        `\max\{r, |S|\}` group generators is created as the attribute
        ``G._random_gens``, repeating elements of `S` if necessary, and the
        identity element of `G` is appended to ``R`` - we shall refer to this
        last element as the accumulator. Then the function ``random_pr()``
        is called ``n`` times, randomizing the list ``R`` while preserving
        the generation of `G` by ``R``. The function ``random_pr()`` itself
        takes two random elements ``g, h`` among all elements of ``R`` but
        the accumulator and replaces ``g`` with a randomly chosen element
        from `\{gh, g(~h), hg, (~h)g\}`. Then the accumulator is multiplied
        by whatever ``g`` was replaced by. The new value of the accumulator is
        then returned by ``random_pr()``.

        The elements returned will eventually (for ``n`` large enough) become
        uniformly distributed across `G` ([5]). For practical purposes however,
        the values ``n = 50, r = 11`` are suggested in [1].

        Notes
        =====

        THIS FUNCTION HAS SIDE EFFECTS: it changes the attribute
        self._random_gens

        See Also
        ========

        random_pr

        

## PermutationGroup._random_pr_init#if:_random_prec_n is None {lead}
handle randomized input for testing purposes

## PermutationGroup._union_find_merge {doc}
Merges two classes in a union-find data structure.

        Explanation
        ===========

        Used in the implementation of Atkinson's algorithm as suggested in [1],
        pp. 83-87. The class merging process uses union by rank as an
        optimization. ([7])

        Notes
        =====

        THIS FUNCTION HAS SIDE EFFECTS: the list of class representatives,
        ``parents``, the list of class sizes, ``ranks``, and the list of
        elements that are not representatives, ``not_rep``, are changed due to
        class merging.

        See Also
        ========

        minimal_block, _union_find_rep

        References
        ==========

        .. [1] Holt, D., Eick, B., O'Brien, E.
               "Handbook of computational group theory"

        .. [7] http://www.algorithmist.com/index.php/Union_Find

        

## PermutationGroup._union_find_merge#if:rep_first != rep_second/if:ranks[rep_first] >= ranks[rep_second] {lead}
union by rank

## PermutationGroup._union_find_rep {doc}
Find representative of a class in a union-find data structure.

        Explanation
        ===========

        Used in the implementation of Atkinson's algorithm as suggested in [1],
        pp. 83-87. After the representative of the class to which ``num``
        belongs is found, path compression is performed as an optimization
        ([7]).

        Notes
        =====

        THIS FUNCTION HAS SIDE EFFECTS: the list of class representatives,
        ``parents``, is altered due to path compression.

        See Also
        ========

        minimal_block, _union_find_merge

        References
        ==========

        .. [1] Holt, D., Eick, B., O'Brien, E.
               "Handbook of computational group theory"

        .. [7] http://www.algorithmist.com/index.php/Union_Find

        

## PermutationGroup._union_find_rep#assign:temp, parent {lead}
path compression

## PermutationGroup.baseswap#assign:transversals, basic_orbits, strong_gens_distr {lead}
construct the basic orbits, generators for the stabilizer chain
and transversal elements from whatever was provided

## PermutationGroup.baseswap#assign:size {lead}
size of orbit of base[pos] under the stabilizer we seek to insert
in the stabilizer chain at position pos + 1

## PermutationGroup.baseswap#if:pos + 2 > base_len - 1 {lead}
initialize the wanted stabilizer by a subgroup

## PermutationGroup.baseswap#if:randomized is True {lead}
randomized version

## PermutationGroup.baseswap#if:randomized is True/while:len(_orbit(degree, T, base[pos])) != size {lead}
add random elements of the stabilizer until they generate it

## PermutationGroup.baseswap#if:randomized is True/else {lead}
deterministic version

## PermutationGroup.baseswap#if:randomized is True/else/while:len(_orbit(degree, T, base[pos])) != size {lead}
add elements of the stabilizer until they generate it by
ruling out member of the basic orbit of base[pos] along the way

## PermutationGroup.baseswap#if:randomized is True/else/while:len(_orbit(degree, T, base[pos])) != size/assign:temp/arg:base[pos + 1] {trail}
(~x)(base[pos + 1])

## PermutationGroup.baseswap#assign:strong_gens_new_distr {lead}
build the new base and strong generating set

## PermutationGroup.basic_stabilizers#if:not base {trail}
e.g. if self is trivial

## PermutationGroup.coset_transversal {doc}
Return a transversal of the right cosets of self by its subgroup H
        using the second method described in [1], Subsection 4.6.7

        

## PermutationGroup.coset_transversal#call:self._schreier_sims/arg:base {trail}
make G.base an extension of H.base

## PermutationGroup.coset_transversal#for:l, t in enumerate(transversals) {lead}
transversals is a list of dictionaries. Get rid of the keys
so that it is a list of lists and sort each list in
the increasing order of base[l]^x

## PermutationGroup.coset_transversal#if:len(g_stabs) > len(h_stabs) {lead}
T^(l) should be a right transversal of H^(l) in G^(l) for
1<=l<=len(base). While H^(l) is the trivial group, T^(l)
contains all the elements of G^(l) so we might just as well
start with l = len(h_stabs)-1

## PermutationGroup._coset_representative {doc}
Return the representative of Hg from the transversal that
        would be computed by ``self.coset_transversal(H)``.

        

## PermutationGroup._coset_representative#if:not(self.base[:len(H.base)] == H.base) {lead}
The base of self must be an extension of H.base.

## PermutationGroup.coset_table {doc}
Return the standardised (right) coset table of self in H as
        a list of lists.
        

## PermutationGroup.coset_table#param:self {post}
Maybe this should be made to return an instance of CosetTable
from fp_groups.py but the class would need to be changed first
to be compatible with PermutationGroups

## PermutationGroup.coset_table#assign:A~2 {lead}
standardize (this is the same as the algorithm used in coset_table)
If CosetTable is made compatible with PermutationGroups, this
should be replaced by table.standardize()

## PermutationGroup.centralizer.test#return {lead}
using the definition of transversal,
base[l]^g = rep^(tr_el*g);
if g belongs to the centralizer, then
base[l]^g = (rep^g)^tr_el

## PermutationGroup.coset_factor#if:len(g) != self._degree/raise:ValueError {lead}
this could either adjust the size or return [] immediately
but we don't choose between the two and just signal a possible
error

## PermutationGroup.generator_product {doc}

        Return a list of strong generators `[s1, ..., sn]`
        s.t `g = sn*...*s1`. If `original=True`, make the list
        contain only the original group generators

        

## PermutationGroup.coset_unrank {doc}
unrank using Schreier-Sims representation

        coset_unrank is the inverse operation of coset_rank
        if 0 <= rank < order; otherwise it returns None.

        

## PermutationGroup.identity {doc}

        Return the identity element of the permutation group.

        

## PermutationGroup.generate_dimino#for:i in range(len(gens))/assign:D {lead}
D elements of the subgroup G_i generated by gens[:i]

## PermutationGroup.generate_dimino#for:i in range(len(gens))/while:N/for:a in A/for:g in gens[:i + 1]/if:tuple(ag) not in set_element_list/for:d in D {lead}
produce G_i*g

## PermutationGroup.generate_schreier_sims#assign:stg {lead}
stg stack of group elements

## PermutationGroup.generate_schreier_sims#while:1/if:pos[h] >= posmax[h] {lead}
backtrack when finished iterating over coset

## PermutationGroup._eval_is_alt_sym_naive {doc}
A naive test using the group order.

## PermutationGroup._eval_is_alt_sym_monte_carlo {doc}
A test using monte-carlo algorithm.

        Parameters
        ==========

        eps : float, optional
            The criterion for the incorrect ``False`` return.

        perms : list[Permutation], optional
            If explicitly given, it tests over the given candidats
            for testing.

            If ``None``, it randomly computes ``N_eps`` and chooses
            ``N_eps`` sample of the permutation from the group.

        See Also
        ========

        _check_cycles_alt_sym
        

## PermutationGroup.minimal_blocks._number_blocks#assign:n {lead}
number the blocks of a block system
in order and return the number of
blocks and the tuple with the
reordering

## PermutationGroup.minimal_blocks#for:orb in orbits/if:x != 0/assign:rep {lead}
a representative block (containing 0)

## PermutationGroup.minimal_blocks#for:orb in orbits/if:x != 0/assign:minimal {lead}
check if the system is minimal with
respect to the already discovere ones

## PermutationGroup.minimal_blocks#for:orb in orbits/if:x != 0/for:i, r in enumerate(rep_blocks)/if:len(r) > len(rep) and rep.issubset(r)/assign:blocks_remove_mask[i] {lead}
i-th block system is not minimal

## PermutationGroup.minimal_blocks#for:orb in orbits/if:x != 0/for:i, r in enumerate(rep_blocks)/if:len(r) > len(rep) and rep.issubset(r)/elif:len(r) < len(rep) and r.issubset(rep)/assign:minimal {lead}
the system being checked is not minimal

## PermutationGroup.minimal_blocks#for:orb in orbits/if:x != 0/assign:blocks {lead}
remove non-minimal representative blocks

## PermutationGroup.is_transitive#if:self._is_transitive {trail}
strict or not, if True then True

## PermutationGroup.is_transitive#if:strict/if:self._is_transitive is not None {trail}
we only store strict=True

## PermutationGroup.minimal_block#assign:parents {lead}
initialize the list of equivalence class representatives

## PermutationGroup.minimal_block#if:k > self.max_div {lead}
the block size must divide the degree of the group

## PermutationGroup.minimal_block#while:i < len_not_rep/for:gen in gens/assign:delta {lead}
find has side effects: performs path compression on the list
of representatives

## PermutationGroup.minimal_block#while:i < len_not_rep/for:gen in gens/assign:temp {lead}
union has side effects: performs union by rank on the list
of representatives

## PermutationGroup.minimal_block#for:i in range(n)/call:self._union_find_rep {lead}
force path compression to get the final state of the equivalence
relation

## PermutationGroup.minimal_block#assign:new_reps {lead}
rewrite result so that block representatives are minimal

## PermutationGroup.conjugacy_class#assign:new_class {lead}
Ref: "Computing the conjugacy classes of finite groups"; Butler, G.
Groups '93 Galway/St Andrews; edited by Campbell, C. M.

## PermutationGroup.orbit_rep#while:k != -1/assign:beta/arg:beta {trail}
beta = (~gens[k])(beta)

## PermutationGroup._distinct_primes_lemma {doc}
Subroutine to test if there is only one cyclic group for the
        order.

## PermutationGroup.make_perm#assign:result {lead}
start with the identity permutation

## PermutationGroup.random {doc}
Return a random group element
        

## PermutationGroup.random_pr {doc}
Return a random group element using product replacement.

        Explanation
        ===========

        For the details of the product replacement algorithm, see
        ``_random_pr_init`` In ``random_pr`` the actual 'product replacement'
        is performed. Notice that if the attribute ``_random_gens``
        is empty, it needs to be initialized by ``_random_pr_init``.

        See Also
        ========

        _random_pr_init

        

## PermutationGroup.random_pr#if:_random_prec is None {lead}
handle randomized input for testing purposes

## PermutationGroup.random_stab {doc}
Random element from the stabilizer of ``alpha``.

        The schreier vector for ``alpha`` is an optional argument used
        for speeding up repeated calls. The algorithm is described in [1], p.81

        See Also
        ========

        random_pr, orbit_rep

        

## PermutationGroup._schreier_sims#for:i, slp in enumerate(slps) {lead}
rewrite the indices stored in slps in terms of strong_gens

## PermutationGroup.schreier_sims_incremental#if:len(gens) == 1 and gens[0].is_Identity {lead}
handle the trivial group

## PermutationGroup.schreier_sims_incremental#assign:_base, _gens {lead}
prevent side effects

## PermutationGroup.schreier_sims_incremental#assign:_gens {lead}
remove the identity as a generator

## PermutationGroup.schreier_sims_incremental#for:gen in _gens {lead}
make sure no generator fixes all base points

## PermutationGroup.schreier_sims_incremental#for:gen in _gens/if:all(x == gen._array_form[x] for x in _base)/for:new in id_af/else/assert:None {trail}
can this ever happen?

## PermutationGroup.schreier_sims_incremental#assign:strong_gens_distr {lead}
distribute generators according to basic stabilizers

## PermutationGroup.schreier_sims_incremental#assign:orbs {lead}
initialize the basic stabilizers, basic orbits and basic transversals

## PermutationGroup.schreier_sims_incremental#assign:i {lead}
main loop: amend the stabilizer chain until we have generators
for all stabilizers

## PermutationGroup.schreier_sims_incremental#while:i >= 0/assign:continue_i {lead}
this flag is used to continue with the main loop from inside
a nested loop

## PermutationGroup.schreier_sims_incremental#while:i >= 0/assign:db {lead}
test the generators for being a strong generating set

## PermutationGroup.schreier_sims_incremental#while:i >= 0/for:beta, u_beta in list(transversals[i].items())/for:j, gen in enumerate(strong_gens_distr[i])/if:g1 != u1/assign:y {lead}
test if the schreier generator is in the i+1-th
would-be basic stabilizer

## PermutationGroup.schreier_sims_incremental#while:i >= 0/for:beta, u_beta in list(transversals[i].items())/for:j, gen in enumerate(strong_gens_distr[i])/if:g1 != u1/if:j <= base_len/assign:y {lead}
new strong generator h at level j

## PermutationGroup.schreier_sims_incremental#while:i >= 0/for:beta, u_beta in list(transversals[i].items())/for:j, gen in enumerate(strong_gens_distr[i])/if:g1 != u1/if:j <= base_len/elif:h/assign:y {lead}
h fixes all base points

## PermutationGroup.schreier_sims_incremental#while:i >= 0/for:beta, u_beta in list(transversals[i].items())/for:j, gen in enumerate(strong_gens_distr[i])/if:g1 != u1/if:y is False/assign:h {lead}
if a new strong generator is found, update the
data structures and start over

## PermutationGroup.schreier_sims_incremental#while:i >= 0/for:beta, u_beta in list(transversals[i].items())/for:j, gen in enumerate(strong_gens_distr[i])/if:g1 != u1/if:y is False/assign:continue_i {lead}
continue main loop using the flag

## PermutationGroup.schreier_sims_incremental#if:slp_dict/for:k, slp in strong_gens_slp {lead}
create the list of the strong generators strong_gens and
rewrite the indices of strong_gens_slp in terms of the
elements of strong_gens

## PermutationGroup.schreier_sims_incremental#if:slp_dict/for:g in _gens {lead}
add the original generators

## PermutationGroup.schreier_sims_random#for:gen in gens {lead}
make sure no generator fixes all base points

## PermutationGroup.schreier_sims_random#assign:strong_gens_distr {lead}
distribute generators according to basic stabilizers

## PermutationGroup.schreier_sims_random#assign:transversals {lead}
initialize the basic stabilizers, basic transversals and basic orbits

## PermutationGroup.schreier_sims_random#assign:c {lead}
initialize the number of consecutive elements sifted

## PermutationGroup.schreier_sims_random#while:c < consec_succ {lead}
start sifting random elements while the number of consecutive sifts
is less than consec_succ

## PermutationGroup.schreier_sims_random#while:c < consec_succ/if:j <= base_len {lead}
determine whether a new base point is needed

## PermutationGroup.schreier_sims_random#while:c < consec_succ/if:y is False {lead}
if the element doesn't sift, amend the strong generators and
associated stabilizers and orbits

## PermutationGroup.schreier_sims_random#assign:strong_gens {lead}
build the strong generating set

## PermutationGroup.subgroup {doc}

           Return the subgroup generated by `gens` which is a list of
           elements of the group
        

## PermutationGroup.subgroup_search.get_reps {lead}
initialize BSGS and basic group properties

## PermutationGroup.subgroup_search.get_reps#return {lead}
get the minimal element in the base ordering

## PermutationGroup.subgroup_search.update_nu#if:temp_index >= len(sorted_orbits[l]) {lead}
this corresponds to the element larger than all points

## PermutationGroup.subgroup_search#call:base_ordering.append~1 {lead}
add an element larger than all points

## PermutationGroup.subgroup_search#call:base_ordering.append~2 {lead}
add an element smaller than all points

## PermutationGroup.subgroup_search#assign:strong_gens_distr {lead}
compute BSGS-related structures

## PermutationGroup.subgroup_search#if:init_subgroup is None {lead}
handle subgroup initialization and tests

## PermutationGroup.subgroup_search#assign:res {lead}
line 1: more initializations.

## PermutationGroup.subgroup_search#assign:res_base {lead}
line 2: set the base for K to the base for G

## PermutationGroup.subgroup_search#assign:res_base, res_strong_gens {lead}
line 3: compute BSGS and related structures for K

## PermutationGroup.subgroup_search#assign:orbit_reps {lead}
initialize orbit representatives

## PermutationGroup.subgroup_search#assign:orbits {lead}
line 4: orbit representatives for f-th basic stabilizer of K

## PermutationGroup.subgroup_search#call:orbit_reps[f].remove {lead}
line 5: remove the base point from the representatives to avoid
getting the identity element as a generator for K

## PermutationGroup.subgroup_search#assign:c {lead}
line 6: more initializations

## PermutationGroup.subgroup_search#assign:mu {lead}
line 7: initializations

## PermutationGroup.subgroup_search#assign:mu[l] {lead}
this corresponds to the element smaller than all points

## PermutationGroup.subgroup_search#assign:computed_words {lead}
initialize computed words

## PermutationGroup.subgroup_search#while:True {lead}
line 8: main loop

## PermutationGroup.subgroup_search#while:True/while:l < base_len - 1 and computed_words[l](base[l]) in orbit_reps[l] and base_ordering[mu[l]] < base_ordering[computed_words[l](base[l])] < base_ordering[nu[l]] and tests[l](computed_words) {lead}
apply all the tests

## PermutationGroup.subgroup_search#while:True/while:l < base_len - 1 and computed_words[l](base[l]) in orbit_reps[l] and base_ordering[mu[l]] < base_ordering[computed_words[l](base[l])] < base_ordering[nu[l]] and tests[l](computed_words)/assign:new_point {lead}
line 11: change the (partial) base of K

## PermutationGroup.subgroup_search#while:True/while:l < base_len - 1 and computed_words[l](base[l]) in orbit_reps[l] and base_ordering[mu[l]] < base_ordering[computed_words[l](base[l])] < base_ordering[nu[l]] and tests[l](computed_words)/assign:orbits {lead}
line 12: calculate minimal orbit representatives for the
l+1-th basic stabilizer

## PermutationGroup.subgroup_search#while:True/while:l < base_len - 1 and computed_words[l](base[l]) in orbit_reps[l] and base_ordering[mu[l]] < base_ordering[computed_words[l](base[l])] < base_ordering[nu[l]] and tests[l](computed_words)/assign:l {lead}
line 13: amend sorted orbits

## PermutationGroup.subgroup_search#while:True/while:l < base_len - 1 and computed_words[l](base[l]) in orbit_reps[l] and base_ordering[mu[l]] < base_ordering[computed_words[l](base[l])] < base_ordering[nu[l]] and tests[l](computed_words)/assign:new_mu {lead}
lines 14 and 15: update variables used minimality tests

## PermutationGroup.subgroup_search#while:True/while:l < base_len - 1 and computed_words[l](base[l]) in orbit_reps[l] and base_ordering[mu[l]] < base_ordering[computed_words[l](base[l])] < base_ordering[nu[l]] and tests[l](computed_words)/assign:c[l] {lead}
line 16: determine the new transversal element

## PermutationGroup.subgroup_search#while:True/while:l < base_len - 1 and computed_words[l](base[l]) in orbit_reps[l] and base_ordering[mu[l]] < base_ordering[computed_words[l](base[l])] < base_ordering[nu[l]] and tests[l](computed_words)/assign:computed_words[l] {lead}
update computed words

## PermutationGroup.subgroup_search#while:True/assign:g {lead}
lines 17 & 18: apply the tests to the group element found

## PermutationGroup.subgroup_search#while:True/if:l == base_len - 1 and base_ordering[mu[l]] < base_ordering[temp_point] < base_ordering[nu[l]] and temp_point in orbit_reps[l] and tests[l](computed_words) and prop(g)/call:res_generators.append {lead}
line 19: reset the base of K

## PermutationGroup.subgroup_search#while:True/if:l == base_len - 1 and base_ordering[mu[l]] < base_ordering[temp_point] < base_ordering[nu[l]] and temp_point in orbit_reps[l] and tests[l](computed_words) and prop(g)/call:res_strong_gens.append {lead}
line 20: recalculate basic orbits (and transversals)

## PermutationGroup.subgroup_search#while:True/if:l == base_len - 1 and base_ordering[mu[l]] < base_ordering[temp_point] < base_ordering[nu[l]] and temp_point in orbit_reps[l] and tests[l](computed_words) and prop(g)/assign:orbit_reps[f] {lead}
line 21: recalculate orbit representatives
line 22: reset the search depth

## PermutationGroup.subgroup_search#while:True/while:l >= 0 and c[l] == len(basic_orbits[l]) - 1 {lead}
line 23: go up the tree until in the first branch not fully
searched

## PermutationGroup.subgroup_search#while:True/if:l == -1 {lead}
line 24: if the entire tree is traversed, return K

## PermutationGroup.subgroup_search#while:True/if:l < f {lead}
lines 25-27: update orbit representatives

## PermutationGroup.subgroup_search#while:True/if:l < f/assign:f {lead}
line 26

## PermutationGroup.subgroup_search#while:True/if:l < f/assign:temp_orbits {lead}
line 27

## PermutationGroup.subgroup_search#while:True/if:l < f/assign:mu[l] {lead}
line 28: update variables used for minimality testing

## PermutationGroup.subgroup_search#while:True/assign:c[l] {lead}
line 29: set the next element from the current branch and update
accordingly

## PermutationGroup.transitivity_degree#if:self._transitivity_degree is None/for:i in range(n) {lead}
if G is k-transitive, a tuple (a_0,..,a_k)
can be brought to (b_0,...,b_(k-1), b_k)
where b_0,...,b_(k-1) are fixed points;
consider the group G_k which stabilizes b_0,...,b_(k-1)
if G_k is transitive on the subset excluding b_0,...,b_(k-1)
then G is (k+1)-transitive

## PermutationGroup._p_elements_group {doc}

        For an abelian p-group G return the subgroup consisting of
        all elements of order p (and the identity)

        

## PermutationGroup._p_elements_group#for:i in range(len(gens))/assign:x_p {lead}
x_p has order p

## PermutationGroup._p_elements_group#for:i in range(len(gens))/if:x**(x_order/p) not in P/else/assign:g {lead}
replace x by an element of order (x.order()/p)
so that gens still generates G

## PermutationGroup._p_elements_group#for:i in range(len(gens))/if:x**(x_order/p) not in P/else/del:gens[i] {lead}
insert x to gens so that the sorting is preserved

## PermutationGroup._sylow_alt_sym {doc}

        Return a p-Sylow subgroup of a symmetric or an
        alternating group.

        Explanation
        ===========

        The algorithm for this is hinted at in [1], Chapter 4,
        Exercise 4.

        For Sym(n) with n = p^i, the idea is as follows. Partition
        the interval [0..n-1] into p equal parts, each of length p^(i-1):
        [0..p^(i-1)-1], [p^(i-1)..2*p^(i-1)-1]...[(p-1)*p^(i-1)..p^i-1].
        Find a p-Sylow subgroup of Sym(p^(i-1)) (treated as a subgroup
        of ``self``) acting on each of the parts. Call the subgroups
        P_1, P_2...P_p. The generators for the subgroups P_2...P_p
        can be obtained from those of P_1 by applying a "shifting"
        permutation to them, that is, a permutation mapping [0..p^(i-1)-1]
        to the second part (the other parts are obtained by using the shift
        multiple times). The union of this permutation and the generators
        of P_1 is a p-Sylow subgroup of ``self``.

        For n not equal to a power of p, partition
        [0..n-1] in accordance with how n would be written in base p.
        E.g. for p=2 and n=11, 11 = 2^3 + 2^2 + 1 so the partition
        is [[0..7], [8..9], {10}]. To generate a p-Sylow subgroup,
        take the union of the generators for each of the parts.
        For the above example, {(0 1), (0 2)(1 3), (0 4), (1 5)(2 7)}
        from the first part, {(8 9)} from the second part and
        nothing from the third. This gives 4 generators in total, and
        the subgroup they generate is p-Sylow.

        Alternating groups are treated the same except when p=2. In this
        case, (0 1)(s s+1) should be added for an appropriate s (the start
        of a part) for each part in the partitions.

        See Also
        ========

        sylow_subgroup, is_alt_sym

        

## PermutationGroup._sylow_alt_sym#assign:alt {lead}
the case of 2-sylow subgroups of alternating groups
needs special treatment

## PermutationGroup._sylow_alt_sym#assign:coeffs {lead}
find the presentation of n in base p

## PermutationGroup._sylow_alt_sym#for:i in range(1, power+1) {lead}
for a symmetric group, gens[:i] is the generating
set for a p-Sylow subgroup on [0..p**(i-1)-1]. For
alternating groups, the same is given by gens[:2*(i-1)]

## PermutationGroup._sylow_alt_sym#for:i in range(1, power+1)/if:i == 1 and alt/continue {lead}
(0 1) shouldn't be added for alternating groups

## PermutationGroup._sylow_alt_sym#assign:start {lead}
the first point in the current part (see the algorithm
description in the docstring)

## PermutationGroup._sylow_alt_sym#while:power > 0/for:s in range(a) {lead}
make the permutation shifting the start of the first
part ([0..p^i-1] for some i) to the current one

## PermutationGroup._sylow_alt_sym#while:power > 0/for:s in range(a)/if:start > 0/for:i, gen in enumerate(gens[:j])/assign:gen {lead}
shift the generator to the start of the
partition part

## PermutationGroup.sylow_subgroup.is_p_group#assign:m {lead}
check if the order of G is a power of p
and return the power

## PermutationGroup.sylow_subgroup._sylow_reduce#assign:Q~1 {lead}
reduction based on two homomorphisms
mu and nu with trivially intersecting
kernels

## PermutationGroup.sylow_subgroup#assign:orbits {lead}
if there is a non-trivial orbit with size not divisible
by p, the sylow subgroup is contained in its stabilizer
(by orbit-stabilizer theorem)

## PermutationGroup.sylow_subgroup#if:not self.is_transitive()/assign:orbits {lead}
apply _sylow_reduce to orbit actions

## PermutationGroup.sylow_subgroup#if:len(blocks) > 1/assign:mu {lead}
apply _sylow_reduce to block system actions

## PermutationGroup.sylow_subgroup#if:len(blocks) > 1/elif:len(blocks) == 1/if:any(e != 0 for e in block)/assign:mu {lead}
self is imprimitive

## PermutationGroup.sylow_subgroup#assign:g~1 {lead}
find an element of order p

## PermutationGroup._block_verify#assign:p {lead}
p[i] will be the number of the block
delta[i] belongs to

## PermutationGroup._block_verify#assign:B/item:[] {trail}
future list of blocks

## PermutationGroup._block_verify#assign:u {trail}
u[i] in L s.t. alpha^u[i] = B[0][i]

## PermutationGroup._block_verify#assign:m {trail}
number of blocks - 1

## PermutationGroup._block_verify#while:rho <= m/for:g in H_gens/if:sigma < 0/assign:m {lead}
define a new block

## PermutationGroup._block_verify#while:rho <= m/for:g in H_gens/if:sigma < 0/for:gamma in B[rho][1:]/if:p[i_d] < 0/else/assign:s {lead}
B[rho] is not a block

## PermutationGroup._block_verify#while:rho <= m/for:g in H_gens/if:sigma < 0/else/for:h in B[rho][1:]/if:not h^g in B[sigma]/assign:s {lead}
B[rho] is not a block

## PermutationGroup._verify#assign:gammas {lead}
orbit representatives of K_beta

## PermutationGroup._verify#assign:betas {lead}
orbit transversal of K

## PermutationGroup._verify#assign:rels {lead}
compute relators

## PermutationGroup.strong_presentation#assign:gen_syms {lead}
injection from a free group on len(strong_gens)
generators into G

## PermutationGroup.strong_presentation#while:stabs/while:new_gens {lead}
add generators one at a time building up from K to H

## PermutationGroup.strong_presentation#while:stabs/while:new_gens/if:orbit_k == orbit {lead}
split into cases based on the orbit of K_s

## PermutationGroup.strong_presentation#while:stabs/while:new_gens/if:orbit_k == orbit/elif:len(orbit_k) == 1/assign:success, new_rels {lead}
`success` is always true because `strong_gens`
and `base` are already a verified BSGS. Later
this could be changed to start with a randomly
generated (potential) BSGS, and then new elements
would have to be appended to it when `success`
is false.

## PermutationGroup.strong_presentation#while:stabs/while:new_gens/if:orbit_k == orbit/else/assign:check, block {lead}
K.orbit(alpha) should be a block
under the action of K_s on K_s.orbit(alpha)

## PermutationGroup.strong_presentation#while:stabs/while:new_gens/if:orbit_k == orbit/else/if:check/assign:t {lead}
apply _verify to the action of K_s
on the block system; for convenience,
add the blocks as additional points
that K_s should act on

## PermutationGroup.strong_presentation#while:stabs/while:new_gens/if:orbit_k == orbit/else/if:check/assign:m {trail}
number of blocks

## PermutationGroup.strong_presentation#while:stabs/while:new_gens/if:orbit_k == orbit/else/if:check/assign:p {lead}
conjugating with p will shift
permutations in t.image() to
higher numbers, e.g.
p*(0 1)*p = (m m+1)

## PermutationGroup.strong_presentation#while:stabs/while:new_gens/if:orbit_k == orbit/else/if:check/assign:images {lead}
combine generators of K_s with their
action on the block system

## PermutationGroup.presentation {doc}

        Return an `FpGroup` presentation of the group.

        The algorithm is described in [1], Chapter 6.1.

        

## PermutationGroup.presentation#if:len_g == 1/if:order == 1 {lead}
handle the trivial group

## PermutationGroup.presentation#assign:n/arg:C {trail}
subgroup index

## PermutationGroup.presentation#assign:images {lead}
mapping generators of H_p to those of F

## PermutationGroup.presentation#assign:rels {lead}
rewrite relators

## PermutationGroup.presentation#assign:T {lead}
injective homomorphism from G_p into G

## PermutationGroup.presentation#assign:transversal {lead}
initiate the coset transversal

## PermutationGroup.presentation#for:i in range(2*len_h) {lead}
fill in the coset table as much as possible

## PermutationGroup.presentation#while:not C_p.is_complete()/while:C_p.table[beta][x] == C[beta][x] {lead}
find the first undefined entry

## PermutationGroup.presentation#while:not C_p.is_complete()/assign:gen {lead}
define a new relator

## PermutationGroup.presentation#while:not C_p.is_complete()/assign:G_p {lead}
continue coset enumeration

## PermutationGroup.polycyclic_group {doc}

        Return the PolycyclicGroup instance with below parameters:

        Explanation
        ===========

        * ``pc_sequence`` : Polycyclic sequence is formed by collecting all
          the missing generators between the adjacent groups in the
          derived series of given permutation group.

        * ``pc_series`` : Polycyclic series is formed by adding all the missing
          generators of ``der[i+1]`` in ``der[i]``, where ``der`` represents
          the derived series.

        * ``relative_order`` : A list, computed by the ratio of adjacent groups in
          pc_series.

        

## _orbits#while:I/assign:I {lead}
remove all indices that are in this orbit

## SymmetricPermutationGroup {doc}

    The class defining the lazy form of SymmetricGroup.

    deg : int

    

## Coset {doc}
A left coset of a permutation group with respect to an element.

    Parameters
    ==========

    g : Permutation

    H : PermutationGroup

    dir : "+" or "-", If not specified by default it will be "+"
        here ``dir`` specified the type of coset "+" represent the
        right coset and "-" represent the left coset.

    G : PermutationGroup, optional
        The group which contains *H* as its subgroup and *g* as its
        element.

        If not specified, it would automatically become a symmetric
        group ``SymmetricPermutationGroup(g.size)`` and
        ``SymmetricPermutationGroup(H.degree)`` if ``g.size`` and ``H.degree``
        are matching.``SymmetricPermutationGroup`` is a lazy form of SymmetricGroup
        used for representation purpose.

    

## Coset.as_list {doc}

        Return all the elements of coset in the form of list.
        
