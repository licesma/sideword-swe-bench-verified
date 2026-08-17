---
style: plain
---

## _free_group_cache {lead}
\#############################################################################
                         FREE GROUP                                        #
\#############################################################################

## FreeGroup {doc}

    Free group with finite or infinite number of generators. Its input API
    is that of a str, Symbol/Expr or a sequence of one of
    these types (which may be empty)

    See Also
    ========

    sympy.polys.rings.PolyRing

    References
    ==========

    .. [1] http://www.gap-system.org/Manuals/doc/ref/chap37.html

    .. [2] https://en.wikipedia.org/wiki/Free_group

    

## FreeGroup.__new__#if:obj is None/assign:obj.dtype {lead}
dtype method is used to create new instances of FreeGroupElement

## FreeGroup.__contains__ {doc}
Return True if ``i`` is contained in FreeGroup.

## FreeGroup.__eq__ {doc}
No ``FreeGroup`` is equal to any "other" ``FreeGroup``.
        

## FreeGroup.elements#if:self.rank == 0/return {lead}
A set containing Identity element of `FreeGroup` self is returned

## FreeGroup.rank {doc}

        In group theory, the `rank` of a group `G`, denoted `G.rank`,
        can refer to the smallest cardinality of a generating set
        for G, that is

        \operatorname{rank}(G)=\min\{ |X|: X\subseteq G, \left\langle X\right\rangle =G\}.

        

## FreeGroup.identity {doc}
Returns the identity element of free group.

## FreeGroup.center {doc}
Returns the center of the free group `self`.

## FreeGroupElement {lead}
\###########################################################################
                         FreeGroupElement                                #
\###########################################################################

## FreeGroupElement {doc}
Used to create elements of FreeGroup. It can not be used directly to
    create a free group element. It is called by the `dtype` method of the
    `FreeGroup` class.

    

## FreeGroupElement.letter_form_elm {doc}

        

## FreeGroupElement.ext_rep {doc}
This is called the External Representation of ``FreeGroupElement``
        

## FreeGroupElement.__pow__#return {lead}
this method can be improved instead of just returning the
multiplication of elements

## FreeGroupElement.commutator {doc}

        Return the commutator of `self` and `x`: ``~x*~self*x*self``

        

## FreeGroupElement.eliminate_words {doc}

        Replace each subword from the dictionary `words` by words[subword].
        If words is a list, replace the words by the identity.

        

## FreeGroupElement.__lt__#if:l < m {lead}
implement lenlex order

## FreeGroupElement.is_independent {doc}


        See Also
        ========

        is_dependent

        

## FreeGroupElement.substituted_word {doc}

        Returns the associative word obtained by replacing the subword of
        `self` that begins at position `from_i` and ends at position `to_j - 1`
        by the associative word `by`. `from_i` and `to_j` must be positive
        integers, indexing is done with origin 0. In other words,
        `w.substituted_word(w, from_i, to_j, by)` is the product of the three
        words: `w.subword(0, from_i)`, `by`, and
        `w.subword(to_j len(w))`.

        See Also
        ========

        eliminate_word

        

## FreeGroupElement.substituted_word#if:from_i == 0 and to_j == lw {lead~1}
otherwise there are four possibilities

## FreeGroupElement.substituted_word#if:from_i == 0 and to_j == lw {lead~2}
first if from=1 and to=lw then

## FreeGroupElement.substituted_word#if:from_i == 0 and to_j == lw/elif:from_i == 0 {trail}
second if from_i=1 (and to_j < lw) then

## FreeGroupElement.substituted_word#if:from_i == 0 and to_j == lw/elif:to_j == lw {trail}
third if to_j=1 (and from_i > 1) then

## FreeGroupElement.substituted_word#if:from_i == 0 and to_j == lw/else {trail}
finally

## FreeGroupElement.power_of#if:l == 1/assign:gens {lead}
self has to be a power of one generator

## FreeGroupElement.power_of#assign:reduced, r1 {lead}
if self is not cyclically reduced and it is a power of other,
other isn't cyclically reduced and the parts removed during
their reduction must be equal

## letter_form_to_array_form {doc}

    This method converts a list given with possible repetitions of elements in
    it. It returns a new list such that repetitions of consecutive elements is
    removed and replace with a tuple element of size two such that the first
    index contains `value` and the second index contains the number of
    consecutive repetitions of `value`.

    

## zero_mul_simp {doc}
Used to combine two reduced words.
