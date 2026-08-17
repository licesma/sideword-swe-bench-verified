---
style: plain
---

## <module> {doc}
Computing integral bases for number fields. 

## _apply_Dedekind_criterion {doc}

    Apply the "Dedekind criterion" to test whether the order needs to be
    enlarged relative to a given prime *p*.
    

## nilradical_mod_p {doc}

    Compute the nilradical mod *p* for a given order *H*, and prime *p*.

    Explanation
    ===========

    This is the ideal $I$ in $H/pH$ consisting of all elements some positive
    power of which is zero in this quotient ring, i.e. is a multiple of *p*.

    Parameters
    ==========

    H : :py:class:`~.Submodule`
        The given order.
    p : int
        The rational prime.
    q : int, optional
        If known, the smallest power of *p* that is $>=$ the dimension of *H*.
        If not provided, we compute it here.

    Returns
    =======

    :py:class:`~.Module` representing the nilradical mod *p* in *H*.

    References
    ==========

    .. [1] Cohen, H. *A Course in Computational Algebraic Number Theory*.
    (See Lemma 6.1.6.)

    

## _second_enlargement {doc}

    Perform the second enlargement in the Round Two algorithm.
    

## round_two#if:T.domain == QQ/try/except:CoercionFailed/pass {trail}
Let the error be raised by the next clause.

## round_two#assign:_, F {lead}
D must be 0 or 1 mod 4 (see Cohen Sec 4.4), which ensures we can write
it in the form D = D_0 * F**2, where D_0 is 1 or a fundamental discriminant.

## round_two#while:F/assign:p, e {lead}
Next prime:

## round_two#while:F/assign:U {lead}
For a given prime p, the first enlargement of the order spanned by
the current basis can be done in a simple way:

## round_two#while:F/assign:H {lead}
TODO:
 Theory says only first m columns of the U//p*H term below are needed.
 Could be slightly more efficient to use only those. Maybe `Submodule`
 class should support a slice operator?

## round_two#while:F/assign:q {lead}
A second, and possibly more, enlargements for p will be needed.
These enlargements require a more involved procedure.

## round_two#if:nilrad is not None and isinstance(radicals, dict) {lead}
Note: We do not store all nilradicals mod p, only the very last. This is
because, unless computed against the entire integral basis, it might not
be accurate. (In other words, if H was not already equal to ZK when we
passed it to `_second_enlargement`, then we can't trust the nilradical
so computed.) Example: if T(x) = x ** 3 + 15 * x ** 2 - 9 * x + 13, then
F is divisible by 2, 3, and 7, and the nilradical mod 2 as computed above
will not be accurate for the full, maximal order ZK.

## round_two#assign:ZK._starts_with_unity {lead}
Pre-set expensive boolean properties which we already know to be true:
