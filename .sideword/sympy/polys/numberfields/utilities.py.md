---
style: plain
---

## <module> {doc}
Utilities for algebraic number theory. 

## is_rat {doc}

    Test whether an argument is of an acceptable type to be used as a rational
    number.

    Explanation
    ===========

    Returns ``True`` on any argument of type ``int``, :ref:`ZZ`, or :ref:`QQ`.

    See Also
    ========

    is_int

    

## is_rat#return {lead}
``c in QQ`` is too accepting (e.g. ``3.14 in QQ`` is ``True``),
``QQ.of_type(c)`` is too demanding (e.g. ``QQ.of_type(3)`` is ``False``).

Meanwhile, if gmpy2 is installed then ``ZZ.of_type()`` accepts only
``mpz``, not ``int``, so we need another clause to ensure ``int`` is
accepted.

## is_int {doc}

    Test whether an argument is of an acceptable type to be used as an integer.

    Explanation
    ===========

    Returns ``True`` on any argument of type ``int`` or :ref:`ZZ`.

    See Also
    ========

    is_rat

    

## is_int#return {lead}
If gmpy2 is installed then ``ZZ.of_type()`` accepts only
``mpz``, not ``int``, so we need another clause to ensure ``int`` is
accepted.

## get_num_denom {doc}

    Given any argument on which :py:func:`~.is_rat` is ``True``, return the
    numerator and denominator of this number.

    See Also
    ========

    is_rat

    

## extract_fundamental_discriminant#assign:num_3_mod_4 {lead}
First pass: just make d squarefree, and a/d a perfect square.
We'll count primes (and units! i.e. -1) that are 3 mod 4 and present in d.

## extract_fundamental_discriminant#assign:even {lead}
Second pass: if d is cong. to 2 or 3 mod 4, then we must steal away
another factor of 4 from f**2 and give it to d.

## AlgIntPowers.__init__ {doc}

        Parameters
        ==========

        T : :py:class:`~.Poly`
            The monic irreducible polynomial over :ref:`ZZ` defining the
            algebraic integer.

        modulus : int, None, optional
            If not ``None``, all representations will be reduced w.r.t. this.

        

## supplement_a_subspace#assign:Maug {lead}
Let In be the n x n identity matrix.
Form the augmented matrix [M | In] and compute RREF.

## supplement_a_subspace#assign:A {lead}
Let J be the n x r matrix equal to the first r columns of In.
Since M is of rank r, RREF reduces [M | In] to [J | A], where A is the product of
elementary matrices Ei corresp. to the row ops performed by RREF. Since the Ei are
invertible, so is A. Let B = A^(-1).

## supplement_a_subspace#return {lead}
Then B is the desired matrix. It is invertible, since B^(-1) == A.
And A * [M | In] == [J | A]
 => A * M == J
 => M == B * J == the first r columns of B.
