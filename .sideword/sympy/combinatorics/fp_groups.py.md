---
style: plain
---

## <module> {doc}
Finitely Presented Groups and its algorithms. 

## vfp_group#decorator:public {lead}
Does not work. Both symbols and pollute are undefined. Never tested.

## _parse_relators {doc}
Parse the passed relators.

## FpGroup {lead}
\##############################################################################
                          FINITELY PRESENTED GROUPS                         #
\##############################################################################

## FpGroup {doc}

    The FpGroup would take a FreeGroup and a list/tuple of relators, the
    relators would be specified in such a way that each of them be equal to the
    identity of the provided free group.

    

## FpGroup._coset_table {lead}
CosetTable instance on identity subgroup

## FpGroup._is_standardized {lead}
returns whether coset table on identity subgroup
has been standardized

## FpGroup.make_confluent {doc}

        Try to make the group's rewriting system confluent

        

## FpGroup.reduce {doc}

        Return the reduced form of `word` in `self` according to the group's
        rewriting system. If it's confluent, the reduced form is the unique normal
        form of the word in the group.

        

## FpGroup.equals {doc}

        Compare `word1` and `word2` for equality in the group
        using the group's rewriting system. If the system is
        confluent, the returned answer is necessarily correct.
        (If it is not, `False` could be returned in some cases
        where in fact `word1 == word2`)

        

## FpGroup.coset_enumeration {doc}

        Return an instance of ``coset table``, when Todd-Coxeter algorithm is
        run over the ``self`` with ``H`` as subgroup, using ``strategy``
        argument as strategy. The returned coset table is compressed but not
        standardized.

        An instance of `CosetTable` for `fp_grp` can be passed as the keyword
        argument `draft` in which case the coset enumeration will start with
        that instance and attempt to complete it.

        When `incomplete` is `True` and the function is unable to complete for
        some reason, the partially complete table will be returned.

        

## FpGroup.standardize_coset_table {doc}

        Standardized the coset table ``self`` and makes the internal variable
        ``_is_standardized`` equal to ``True``.

        

## FpGroup.coset_table {doc}

        Return the mathematical coset table of ``self`` in ``H``.

        

## FpGroup._is_infinite {doc}

        Test if the group is infinite. Return `True` if the test succeeds
        and `None` otherwise

        

## FpGroup._is_infinite#assign:abelian_rels {lead}
Abelianisation test: check is the abelianisation is infinite

## FpGroup._finite_index_subgroup {doc}

        Find the elements of `self` that generate a finite index subgroup
        and, if found, return the list of elements and the coset table of `self` by
        the subgroup, otherwise return `(None, None)`

        

## FpGroup.index#if:H == [] {lead}
TODO: use |G:H| = |G|/|H| (currently H can't be made into a group)
when we know |G| and |H|

## FpGroup._to_perm_group {lead}
==============================================================================
                      PERMUTATION GROUP METHODS
==============================================================================

## FpGroup._to_perm_group {doc}

        Return an isomorphic permutation group and the isomorphism.
        The implementation is dependent on coset enumeration so
        will only terminate for finite groups.

        

## FpGroup._perm_group_list {doc}

        Given the name of a `PermutationGroup` method (returning a subgroup
        or a list of subgroups) and (optionally) additional arguments it takes,
        return a list or a list of lists containing the generators of this (or
        these) subgroups in terms of the generators of `self`.

        

## FpGroup.derived_series {doc}

        Return the list of lists containing the generators
        of the subgroups in the derived series of `self`.

        

## FpGroup.lower_central_series {doc}

        Return the list of lists containing the generators
        of the subgroups in the lower central series of `self`.

        

## FpGroup.center {doc}

        Return the list of generators of the center of `self`.

        

## FpGroup.derived_subgroup {doc}

        Return the list of generators of the derived subgroup of `self`.

        

## FpGroup.centralizer {doc}

        Return the list of generators of the centralizer of `other`
        (a list of elements of `self`) in `self`.

        

## FpGroup.normal_closure {doc}

        Return the list of generators of the normal closure of `other`
        (a list of elements of `self`) in `self`.

        

## FpGroup._perm_property {doc}

        Given an attribute of a `PermutationGroup`, return
        its value for a permutation group isomorphic to `self`.

        

## FpGroup.is_abelian {doc}

        Check if `self` is abelian.

        

## FpGroup.is_nilpotent {doc}

        Check if `self` is nilpotent.

        

## FpGroup.is_solvable {doc}

        Check if `self` is solvable.

        

## FpGroup.elements {doc}

        List the elements of `self`.

        

## FpGroup.is_cyclic {doc}

        Return ``True`` if group is Cyclic.

        

## FpGroup.abelian_invariants {doc}

        Return Abelian Invariants of a group.
        

## FpGroup.composition_series {doc}

        Return subnormal series of maximum length for a group.
        

## FpSubgroup {doc}

    The class implementing a subgroup of an FpGroup or a FreeGroup
    (only finite index subgroups are supported at this point). This
    is to be used if one wishes to check if an element of the original
    group belongs to the subgroup

    

## FpSubgroup._min_words {trail}
for use in __contains__

## FpSubgroup.__contains__._process {lead}
make _min_words - a list of subwords such that
g is in the subgroup if and only if it can be
partitioned into these subwords. Infinite families of
subwords are presented by tuples, e.g. (r, w)
stands for the family of subwords r*w**n*r**-1

## FpSubgroup.__contains__._process#assign:p, r {lead}
this is to be used before adding new words
into _min_words; if the word w is not cyclically
reduced, it will generate an infinite family of
subwords so should be written as a tuple;
if it is, w**-1 should be added to the list
as well

## FpSubgroup.__contains__#if:isinstance(self.parent, FreeGroup)/if:self._min_words is None/assign:gens {lead}
make the initial list

## FpSubgroup.__contains__#if:isinstance(self.parent, FreeGroup)/if:self._min_words is None/for:w1 in gens/for:w2 in gens/if:w1 == w2 or (not isinstance(w1, tuple) and w1**-1 == w2) {lead}
if w1 and w2 are equal or are inverses, continue

## FpSubgroup.__contains__#if:isinstance(self.parent, FreeGroup)/if:self._min_words is None/for:w1 in gens/for:w2 in gens/if:isinstance(w1, tuple)~1 {lead}
if the start of one word is the inverse of the
end of the other, their multiple should be added
to _min_words because of cancellation

## FpSubgroup.__contains__#if:isinstance(self.parent, FreeGroup)/if:self._min_words is None/for:w1 in gens/for:w2 in gens/if:isinstance(w1, tuple)~1/assign:s1, s2 {lead}
start, end

## FpSubgroup.__contains__#if:isinstance(self.parent, FreeGroup)/if:self._min_words is None/for:w1 in gens/for:w2 in gens/if:isinstance(w2, tuple)~1/assign:r1, r2 {lead}
start, end

## FpSubgroup.__contains__#if:isinstance(self.parent, FreeGroup)/if:self._min_words is None/for:w1 in gens/for:w2 in gens/assign:p1, p2 {lead}
p1 and p2 are w1 and w2 or, in case when
w1 or w2 is an infinite family, a representative

## FpSubgroup.__contains__#if:isinstance(self.parent, FreeGroup)/if:self._min_words is None/for:w1 in gens/for:w2 in gens/if:r1**-1 == s2 and not (p1*p2).is_identity {lead}
add the product of the words to the list is necessary

## FpSubgroup.__contains__._is_subword#assign:w, r {lead}
check if w is a word in _min_words or one of
the infinite families in it

## FpSubgroup.__contains__#if:isinstance(self.parent, FreeGroup)/assign:known {lead}
store the solution of words for which the result of
_word_break (below) is known

## FpSubgroup.__contains__._word_break#if:len(w) == 0 {lead}
check if w can be written as a product of words
in min_words

## FpSubgroup.order#return {lead}
This is valid because `len(self.C.table)` (the index of the subgroup)
will always be finite - otherwise coset enumeration doesn't terminate

## low_index_subgroups {lead}
\##############################################################################
                          LOW INDEX SUBGROUPS                               #
\##############################################################################

## low_index_subgroups#assign:len_short_rel {lead}
length chosen for the length of the short relators

## low_index_subgroups#assign:R2 {lead}
elements of R2 only checked at the last step for complete
coset tables

## low_index_subgroups#assign:R1 {lead}
elements of R1 are used in inner parts of the process to prune
branches of the search tree,

## descendant_subgroups#if:C.is_complete()/for:w, alpha in product(R2, C.omega) {lead}
if C is complete then it only needs to test
whether the relators in R2 are satisfied

## descendant_subgroups#if:C.is_complete()/call:S.append {lead}
relators in R2 are satisfied, append the table to list

## descendant_subgroups#if:C.is_complete()/else/for:alpha, x in product(range(len(C.table)), C.A) {lead}
find the first undefined entry in Coset Table

## descendant_subgroups#if:C.is_complete()/else/for:alpha, x in product(range(len(C.table)), C.A)/if:C.table[alpha][A_dict[x]] is None/assign:undefined_coset, undefined_gen {lead}
this is "x" in pseudo-code (using "y" makes it clear)

## descendant_subgroups#if:C.is_complete()/else/assign:reach {lead}
for filling up the undefine entry we try all possible values
of beta in Omega or beta = n where beta^(undefined_gen^-1) is undefined

## try_descendant {doc}

    Solves the problem of trying out each individual possibility
    for `\alpha^x.

    

## first_in_class#assign:lamda {lead}
lamda is the largest numbered point in Omega_c_alpha which is currently defined

## first_in_class#assign:nu {lead}
for alpha in Omega_c, nu[alpha] is the point in Omega_c_alpha corresponding to alpha

## first_in_class#assign:mu {lead}
for alpha in Omega_c_alpha, mu[alpha] is the point in Omega_c corresponding to alpha

## first_in_class#assign:next_alpha {lead}
mutually nu and mu are the mutually-inverse equivalence maps between
Omega_c_alpha and Omega_c

## first_in_class#for:alpha in range(1, n) {lead}
For each 0!=alpha in [0 .. nc-1], we start by constructing the equivalent
standardized coset table C_alpha corresponding to H_alpha

## first_in_class#for:alpha in range(1, n)/for:beta in range(lamda+1) {lead}
reset nu to "None" after previous value of alpha

## first_in_class#for:alpha in range(1, n)/for:w in Y {lead}
we only want to reject our current table in favour of a preceding
table in the ordering in which 1 is replaced by alpha, if the subgroup
G_alpha corresponding to this preceding table definitely contains the
given subgroup

## first_in_class#for:alpha in range(1, n)/for:w in Y/if:C.table[alpha][C.A_dict[w]] != alpha {lead}
TODO: this should support input of a list of general words
not just the words which are in "A" (i.e gen and gen^-1)

## first_in_class#for:alpha in range(1, n)/for:w in Y/if:C.table[alpha][C.A_dict[w]] != alpha/assign:next_alpha {lead}
continue with alpha

## first_in_class#for:alpha in range(1, n)/assign:mu[0] {lead}
try alpha as the new point 0 in Omega_C_alpha

## first_in_class#for:alpha in range(1, n)/assign:lamda {lead}
compare corresponding entries in C and C_alpha

## first_in_class#for:alpha in range(1, n)/for:beta in range(n)/for:x in C.A/if:gamma is None or delta is None {lead}
if either of the entries is undefined,
we move with next alpha

## first_in_class#for:alpha in range(1, n)/for:beta in range(n)/for:x in C.A/if:gamma is None or delta is None/assign:next_alpha {lead}
continue with alpha

## first_in_class#for:alpha in range(1, n)/for:beta in range(n)/for:x in C.A/if:nu[delta] is None/assign:lamda {lead}
delta becomes the next point in Omega_C_alpha

## first_in_class#for:alpha in range(1, n)/for:beta in range(n)/for:x in C.A/if:nu[delta] > gamma/assign:next_alpha {lead}
continue with alpha

## simplify_presentation {lead}
========================================================================
                   Simplifying Presentation
========================================================================

## simplify_presentation {doc}

    For an instance of `FpGroup`, return a simplified isomorphic copy of
    the group (e.g. remove redundant generators or relators). Alternatively,
    a list of generators and relators can be passed in which case the
    simplified lists will be returned.

    By default, the generators of the group are unchanged. If you would
    like to remove redundant generators, set the keyword argument
    `change_gens = True`.

    

## _simplify_relators {doc}
Relies upon ``_simplification_technique_1`` for its functioning. 

## elimination_technique_1 {lead}
Pg 350, section 2.5.1 from [2]

## elimination_technique_1#call:rels.sort {lead}
the shorter relators are examined first so that generators selected for
elimination will have shorter strings as equivalent

## elimination_technique_1#for:rel in rels {lead}
examine each relator in relator list for any generator occurring exactly
once

## elimination_technique_1#for:rel in rels/assign:contained_gens~1 {lead}
don't look for a redundant generator in a relator which
depends on previously found ones

## elimination_technique_1#assign:rels~3 {lead}
eliminate the redundant generators from remaining relators

## _simplification_technique_1#assign:exps {lead}
dictionary with "gen: n" where gen^n is one of the relators

## _simplification_technique_1#for:i in range(len(rels))~2 {lead}
decrease some of the exponents in relators, making use of the single
syllable relators

## _simplification_technique_1#for:i in range(len(rels))~2/for:g in rel.contains_generators() {lead}
if rels[i] contains g**n where abs(n) is greater than half of the power p
of g in exps, g**n can be replaced by g**(n-p) (or g**(p-n) if n<0)

## define_schreier_generators {lead~1}
\##############################################################################
                          SUBGROUP PRESENTATIONS                            #
\##############################################################################

## define_schreier_generators {lead~2}
Pg 175 [1]

## define_schreier_generators {doc}

    Parameters
    ==========

    C -- Coset table.
    homomorphism -- When set to True, return a dictionary containing the images
                     of the presentation generators in the original group.
    

## define_schreier_generators#if:homomorphism~1/assign:_gens {lead}
`_gens` stores the elements of the parent group to
to which the schreier generators correspond to.

## define_schreier_generators#if:homomorphism~1/assign:tau {lead}
compute the schreier Traversal

## define_schreier_generators#for:i, j in product(range(len(C.P)), range(len(C.A))) {lead}
replace all elements of P by, free group elements

## define_schreier_generators#for:i, j in product(range(len(C.P)), range(len(C.A)))/if:C.P[i][j] == "<identity>" {lead}
if equals "<identity>", replace by identity element

## reidemeister_relators#assign:rels~2 {lead}
remove all the order 1 generators from relators

## reidemeister_relators#for:i in range(len(rels)) {lead}
replace order 1 generators by identity element in reidemeister relators

## reidemeister_relators#assign:i {lead}
Tietze transformation 1 i.e TT_1
remove cyclic conjugate elements from relators

## elimination_technique_2 {lead}
Pg 350, section 2.5.2 from [2]
