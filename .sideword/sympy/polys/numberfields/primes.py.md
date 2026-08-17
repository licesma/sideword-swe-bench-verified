---
style: plain
---

## <module> {doc}
Prime ideals in number fields. 

## _check_formal_conditions_for_maximal_order {doc}

    Several functions in this module accept an argument which is to be a
    :py:class:`~.Submodule` representing the maximal order in a number field,
    such as returned by the :py:func:`~sympy.polys.numberfields.basis.round_two`
    algorithm.

    We do not attempt to check that the given ``Submodule`` actually represents
    a maximal order, but we do check a basic set of formal conditions that the
    ``Submodule`` must satisfy, at a minimum. The purpose is to catch an
    obviously ill-formed argument.
    

## PrimeIdeal {doc}

    A prime ideal in a ring of algebraic integers.
    

## PrimeIdeal.__init__ {doc}

        Parameters
        ==========

        ZK : :py:class:`~.Submodule`
            The maximal order where this ideal lives.
        p : int
            The rational prime this ideal divides.
        alpha : :py:class:`~.PowerBasisElement`
            Such that the ideal is equal to ``p*ZK + alpha*ZK``.
        f : int
            The inertia degree.
        e : int, ``None``, optional
            The ramification index, if already known. If ``None``, we will
            compute it here.

        

## PrimeIdeal.is_inert {doc}

        Say whether the rational prime we divide is inert, i.e. stays prime in
        our ring of integers.
        

## PrimeIdeal.as_submodule#assign:M._starts_with_unity {lead}
Pre-set expensive boolean properties whose value we already know:

## PrimeIdeal.__add__ {doc}

        Convert to a :py:class:`~.Submodule` and add to another
        :py:class:`~.Submodule`.

        See Also
        ========

        as_submodule

        

## PrimeIdeal.__mul__ {doc}

        Convert to a :py:class:`~.Submodule` and multiply by another
        :py:class:`~.Submodule` or a rational number.

        See Also
        ========

        as_submodule

        

## PrimeIdeal.test_factor {doc}

        Compute a test factor for this prime ideal.

        Explanation
        ===========

        Write $\mathfrak{p}$ for this prime ideal, $p$ for the rational prime
        it divides. Then, for computing $\mathfrak{p}$-adic valuations it is
        useful to have a number $\beta \in \mathbb{Z}_K$ such that
        $p/\mathfrak{p} = p \mathbb{Z}_K + \beta \mathbb{Z}_K$.

        Essentially, this is the same as the number $\Psi$ (or the "reagent")
        from Kummer's 1847 paper (*Ueber die Zerlegung...*, Crelle vol. 35) in
        which ideal divisors were invented.
        

## PrimeIdeal.valuation {doc}

        Compute the $\mathfrak{p}$-adic valuation of integral ideal I at this
        prime ideal.

        Parameters
        ==========

        I : :py:class:`~.Submodule`

        See Also
        ========

        prime_valuation

        

## PrimeIdeal.reduce_element {doc}

        Reduce a :py:class:`~.PowerBasisElement` to a "small representative"
        modulo this prime ideal.

        Parameters
        ==========

        elt : :py:class:`~.PowerBasisElement`
            The element to be reduced.

        Returns
        =======

        :py:class:`~.PowerBasisElement`
            The reduced element.

        See Also
        ========

        reduce_ANP
        reduce_alg_num
        .Submodule.reduce_element

        

## PrimeIdeal.reduce_ANP {doc}

        Reduce an :py:class:`~.ANP` to a "small representative" modulo this
        prime ideal.

        Parameters
        ==========

        elt : :py:class:`~.ANP`
            The element to be reduced.

        Returns
        =======

        :py:class:`~.ANP`
            The reduced element.

        See Also
        ========

        reduce_element
        reduce_alg_num
        .Submodule.reduce_element

        

## PrimeIdeal.reduce_alg_num {doc}

        Reduce an :py:class:`~.AlgebraicNumber` to a "small representative"
        modulo this prime ideal.

        Parameters
        ==========

        elt : :py:class:`~.AlgebraicNumber`
            The element to be reduced.

        Returns
        =======

        :py:class:`~.AlgebraicNumber`
            The reduced element.

        See Also
        ========

        reduce_element
        reduce_ANP
        .Submodule.reduce_element

        

## _compute_test_factor {doc}

    Compute the test factor for a :py:class:`~.PrimeIdeal` $\mathfrak{p}$.

    Parameters
    ==========

    p : int
        The rational prime $\mathfrak{p}$ divides

    gens : list of :py:class:`PowerBasisElement`
        A complete set of generators for $\mathfrak{p}$ over *ZK*, EXCEPT that
        an element equivalent to rational *p* can and should be omitted (since
        it has no effect except to waste time).

    ZK : :py:class:`~.Submodule`
        The maximal order where the prime ideal $\mathfrak{p}$ lives.

    Returns
    =======

    :py:class:`~.PowerBasisElement`

    References
    ==========

    .. [1] Cohen, H. *A Course in Computational Algebraic Number Theory.*
    (See Proposition 4.8.15.)

    

## _compute_test_factor#assign:x {lead}
A nonzero element of the nullspace of B will represent a
lin comb over the omegas which (i) is not a multiple of p
(since it is nonzero over FF(p)), while (ii) is such that
its product with each g in gens _is_ a multiple of p (since
B represents multiplication by these generators). Theory
predicts that such an element must exist, so nullspace should
be non-trivial.

## prime_valuation#assign:A~2 {lead}
Although A must have integer entries, given that I is an integral ideal,
as a DomainMatrix it will still be over QQ, so we convert back:

## prime_valuation#while:True/assign:A~1 {lead}
Entering the loop, the cols of A represent lin combs of omegas.
Turn them into lin combs of thetas:

## prime_valuation#while:True/for:j in range(n) {lead}
And then one column at a time...

## prime_valuation#while:True/for:j in range(n)/assign:c~3 {lead}
...turn back into lin combs of omegas, after multiplying by beta:

## prime_valuation#while:True/if:need_complete_test {lead}
As noted above, domain converts to QQ even when division goes evenly.
So must convert back, even when we don't "need_complete_test".

## prime_valuation#while:True/if:need_complete_test/try {lead}
In this case, having a non-integer entry is actually just our
halting condition.

## prime_valuation#while:True/if:need_complete_test/else/assign:A {lead}
In this case theory says we should not have any non-integer entries.

## _two_elt_rep {doc}

    Given a set of *ZK*-generators of a prime ideal, compute a set of just two
    *ZK*-generators for the same ideal, one of which is *p* itself.

    Parameters
    ==========

    gens : list of :py:class:`PowerBasisElement`
        Generators for the prime ideal over *ZK*, the ring of integers of the
        field $K$.

    ZK : :py:class:`~.Submodule`
        The maximal order in $K$.

    p : int
        The rational prime divided by the prime ideal.

    f : int, optional
        The inertia degree of the prime ideal, if known.

    Np : int, optional
        The norm $p^f$ of the prime ideal, if known.
        NOTE: There is no reason to supply both *f* and *Np*. Either one will
        save us from having to compute the norm *Np* ourselves. If both are known,
        *Np* is preferred since it saves one exponentiation.

    Returns
    =======

    :py:class:`~.PowerBasisElement` representing a single algebraic integer
    alpha such that the prime ideal is equal to ``p*ZK + alpha*ZK``.

    References
    ==========

    .. [1] Cohen, H. *A Course in Computational Algebraic Number Theory.*
    (See Algorithm 4.7.10.)

    

## _two_elt_rep#if:all((g % p).equiv(0) for g in gens) {lead}
Detect the special cases in which either (a) all generators are multiples
of p, or (b) there are no generators (so `all` is vacuously true):

## _two_elt_rep#assign:beta~1 {trail}
note: we omit omega[0] == 1

## _two_elt_rep#for:c in search/assign:n {lead}
Note: It may be tempting to reduce alpha mod p here, to try to work
with smaller numbers, but must not do that, as it can result in an
infinite loop! E.g. try factoring 2 in Q(sqrt(-7)).

## _two_elt_rep#for:c in search/if:n % p != 0/return {lead}
Now can reduce alpha mod p.

## _prime_decomp_easy_case {doc}

    Compute the decomposition of rational prime *p* in the ring of integers
    *ZK* (given as a :py:class:`~.Submodule`), in the "easy case", i.e. the
    case where *p* does not divide the index of $\theta$ in *ZK*, where
    $\theta$ is the generator of the ``PowerBasis`` of which *ZK* is a
    ``Submodule``.
    

## _prime_decomp_compute_kernel {doc}

    Parameters
    ==========

    I : :py:class:`~.Module`
        An ideal of ``ZK/pZK``.
    p : int
        The rational prime being factored.
    ZK : :py:class:`~.Submodule`
        The maximal order.

    Returns
    =======

    Pair ``(N, G)``, where:

        ``N`` is a :py:class:`~.Module` representing the kernel of the map
        ``a |--> a**p - a`` on ``(O/pO)/I``, guaranteed to be a module with
        unity.

        ``G`` is a :py:class:`~.Module` representing a basis for the separable
        algebra ``A = O/I`` (see Cohen).

    

## _prime_decomp_compute_kernel#if:r == 0 {lead}
Want to take the Fp-basis given by the columns of I, adjoin (1, 0, ..., 0)
(which we know is not already in there since I is a basis for a prime ideal)
and then supplement this with additional columns to make an invertible n x n
matrix. This will then represent a full basis for ZK, whose first r columns
are pullbacks of the basis for I.

## _prime_decomp_compute_kernel#call:G.compute_mult_tab {lead}
Must compute G's multiplication table _before_ discarding the first r
columns. (See Step 9 in Alg 6.2.9 in Cohen, where the betas are actually
needed in order to represent each product of gammas. However, once we've
found the representations, then we can ignore the betas.)

## _prime_decomp_maximal_ideal {doc}

    We have reached the case where we have a maximal (hence prime) ideal *I*,
    which we know because the quotient ``O/I`` is a field.

    Parameters
    ==========

    I : :py:class:`~.Module`
        An ideal of ``O/pO``.
    p : int
        The rational prime being factored.
    ZK : :py:class:`~.Submodule`
        The maximal order.

    Returns
    =======

    :py:class:`~.PrimeIdeal` instance representing this prime

    

## _prime_decomp_split_ideal {doc}

    Perform the step in the prime decomposition algorithm where we have determined
    the the quotient ``ZK/I`` is _not_ a field, and we want to perform a non-trivial
    factorization of *I* by locating an idempotent element of ``ZK/I``.
    

## _prime_decomp_split_ideal#assign:alpha {lead}
Since ZK/I is not a field, the kernel computed in the previous step contains
more than just the prime field Fp, and our basis N for the nullspace therefore
contains at least a second column (which represents an element outside Fp).
Let alpha be such an element:

## _prime_decomp_split_ideal#assign:lc, fl {lead}
TODO (future work):
 We don't actually need full factorization, so might use a faster method
 to just break off a single non-constant factor m1?

## _prime_decomp_split_ideal#assert:g == 1 {lead}
Sanity check: theory says m is squarefree, so m1, m2 should be coprime:
