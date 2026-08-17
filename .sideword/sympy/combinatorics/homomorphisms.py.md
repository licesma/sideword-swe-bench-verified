---
style: plain
---

## GroupHomomorphism {doc}

    A class representing group homomorphisms. Instantiate using `homomorphism()`.

    References
    ==========

    .. [1] Holt, D., Eick, B. and O'Brien, E. (2005). Handbook of computational group theory.

    

## GroupHomomorphism._invs {doc}

        Return a dictionary with `{gen: inverse}` where `gen` is a rewriting
        generator of `codomain` (e.g. strong generator for permutation groups)
        and `inverse` is an element of its preimage

        

## GroupHomomorphism.invert {doc}

        Return an element of the preimage of ``g`` or of each element
        of ``g`` if ``g`` is a list.

        Explanation
        ===========

        If the codomain is an FpGroup, the inverse for equal
        elements might not always be the same unless the FpGroup's
        rewriting system is confluent. However, making a system
        confluent can be time-consuming. If it's important, try
        `self.codomain.make_confluent()` first.

        

## GroupHomomorphism.invert#if:isinstance(g, (Permutation, FreeGroupElement))/for:i in range(len(gens)) {lead}
the following can't be "for s in gens:"
because that would be equivalent to
"for s in gens.array_form:" when g is
a FreeGroupElement. On the other hand,
when you call gens by index, the generator
(or inverse) at position i is returned.

## GroupHomomorphism.kernel {doc}

        Compute the kernel of `self`.

        

## GroupHomomorphism.image {doc}

        Compute the image of `self`.

        

## GroupHomomorphism._apply {doc}

        Apply `self` to `elem`.

        

## GroupHomomorphism.is_injective {doc}

        Check if the homomorphism is injective

        

## GroupHomomorphism.is_surjective {doc}

        Check if the homomorphism is surjective

        

## GroupHomomorphism.is_isomorphism {doc}

        Check if `self` is an isomorphism.

        

## GroupHomomorphism.is_trivial {doc}

        Check is `self` is a trivial homomorphism, i.e. all elements
        are mapped to the identity.

        

## GroupHomomorphism.compose {doc}

        Return the composition of `self` and `other`, i.e.
        the homomorphism phi such that for all g in the domain
        of `other`, phi(g) = self(other(g))

        

## GroupHomomorphism.restrict_to {doc}

        Return the restriction of the homomorphism to the subgroup `H`
        of the domain.

        

## GroupHomomorphism.invert_subgroup {doc}

        Return the subgroup of the domain that is the inverse image
        of the subgroup ``H`` of the homomorphism image

        

## homomorphism {doc}

    Create (if possible) a group homomorphism from the group ``domain``
    to the group ``codomain`` defined by the images of the domain's
    generators ``gens``. ``gens`` and ``images`` can be either lists or tuples
    of equal sizes. If ``gens`` is a proper subset of the group's generators,
    the unspecified generators will be mapped to the identity. If the
    images are not specified, a trivial homomorphism will be created.

    If the given images of the generators do not define a homomorphism,
    an exception is raised.

    If ``check`` is ``False``, do not check whether the given images actually
    define a homomorphism.

    

## _check_homomorphism._image#if:r.is_identity/else/while:i < len(r) {lead}
i is the index for r and j is for
r_arr. r_arr[j] is the tuple (sym, p)
where sym is the generator symbol
and p is the power to which it is
raised while r[i] is a generator
(not just its symbol) or the inverse of
a generator - hence the need for
both indices

## _check_homomorphism#for:r in rels/if:isinstance(codomain, FpGroup)/if:s is None/assign:success {lead}
only try to make the rewriting system
confluent when it can't determine the
truth of equality otherwise

## orbit_homomorphism {doc}

    Return the homomorphism induced by the action of the permutation
    group ``group`` on the set ``omega`` that is closed under the action.

    

## block_homomorphism {doc}

    Return the homomorphism induced by the action of the permutation
    group ``group`` on the block system ``blocks``. The latter should be
    of the same form as returned by the ``minimal_block`` method for
    permutation groups, namely a list of length ``group.degree`` where
    the i-th entry is a representative of the block i belongs to.

    

## block_homomorphism#assign:m {lead}
number the blocks; m is the total number,
b is such that b[i] is the number of the block i belongs to,
p is the list of length m such that p[i] is the representative
of the i-th block

## block_homomorphism#assign:identity {lead}
the list corresponding to the identity permutation in codomain

## group_isomorphism#if:isinstance(G, FpGroup) and isinstance(H, FpGroup)/if:G.generators == H.generators and (G.relators).sort() == (H.relators).sort() {lead}
Two infinite FpGroups with the same generators are isomorphic
when the relators are same but are ordered differently.

## group_isomorphism#assign:_H {lead}
 `_H` is the permutation group isomorphic to `H`.

## group_isomorphism#if:not isomorphism~1/assign:n {lead}
Two groups of the same cyclic numbered order
are isomorphic to each other.

## group_isomorphism#assign:gens {lead}
Match the generators of `G` with subsets of `_H`

## group_isomorphism#for:subset in itertools.permutations(_H, len(gens))/if:_check_homomorphism(G, _H, _images)/if:T.is_isomorphism()/if:not isomorphism {lead}
It is a valid isomorphism

## is_isomorphic {doc}

    Check if the groups are isomorphic to each other

    Parameters
    ==========

    G : A finite ``FpGroup`` or a ``PermutationGroup``
        First group.

    H : A finite ``FpGroup`` or a ``PermutationGroup``
        Second group.

    Returns
    =======

    boolean
    
