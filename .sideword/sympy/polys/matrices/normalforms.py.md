---
style: plain
---

## <module> {doc}
Functions returning normal forms of matrices

## smith_normal_form {lead}
TODO (future work):
 There are faster algorithms for Smith and Hermite normal forms, which
 we should implement. See e.g. the Kannan-Bachem algorithm:
 <https://www.researchgate.net/publication/220617516_Polynomial_Algorithms_for_Computing_the_Smith_and_Hermite_Normal_Forms_of_an_Integer_Matrix>

## add_columns#for:k in range(len(m)) {lead}
replace m[:, i] by a*m[:, i] + b*m[:, j]
and m[:, j] by c*m[:, i] + d*m[:, j]

## invariant_factors {doc}

    Return the tuple of abelian invariants for a matrix `m`
    (as in the Smith-Normal form)

    References
    ==========

    [1] https://en.wikipedia.org/wiki/Smith_normal_form#Algorithm
    [2] http://sierra.nmsu.edu/morandi/notes/SmithNormalForm.pdf

    

## invariant_factors.add_rows#for:k in range(cols) {lead}
replace m[i, :] by a*m[i, :] + b*m[j, :]
and m[j, :] by c*m[i, :] + d*m[j, :]

## invariant_factors.clear_column#if:m[0][0] == 0 {lead}
make m[1:, 0] zero by row and column operations

## invariant_factors.clear_row#if:m[0][0] == 0 {lead}
make m[0, 1:] zero by row and column operations

## invariant_factors#assign:ind {lead}
permute the rows and columns until m[0,0] is non-zero if possible

## invariant_factors#while:any(m[0][i] != 0 for i in range(1,cols)) or any(m[i][0] != 0 for i in range(1,rows)) {lead}
make the first row and column except m[0,0] zero

## invariant_factors#if:m[0][0]/for:i in range(len(result)-1) {lead}
in case m[0] doesn't divide the invariants of the rest of the matrix

## _gcdex {doc}

    This supports the functions that compute Hermite Normal Form.

    Explanation
    ===========

    Let x, y be the coefficients returned by the extended Euclidean
    Algorithm, so that x*a + y*b = g. In the algorithms for computing HNF,
    it is critical that x, y not only satisfy the condition of being small
    in magnitude -- namely that |x| <= |b|/g, |y| <- |a|/g -- but also that
    y == 0 when a | b.

    

## _hermite_normal_form {doc}

    Compute the Hermite Normal Form of DomainMatrix *A* over :ref:`ZZ`.

    Parameters
    ==========

    A : :py:class:`~.DomainMatrix` over domain :ref:`ZZ`.

    Returns
    =======

    :py:class:`~.DomainMatrix`
        The HNF of matrix *A*.

    Raises
    ======

    DMDomainError
        If the domain of the matrix is not :ref:`ZZ`.

    References
    ==========

    .. [1] Cohen, H. *A Course in Computational Algebraic Number Theory.*
       (See Algorithm 2.4.5.)

    

## _hermite_normal_form#assign:m, n {lead}
We work one row at a time, starting from the bottom row, and working our
way up.

## _hermite_normal_form#assign:k {lead}
Our goal is to put pivot entries in the rightmost columns.
Invariant: Before processing each row, k should be the index of the
leftmost column in which we have so far put a pivot.

## _hermite_normal_form#for:i in range(m - 1, -1, -1)/if:k == 0/break {lead}
This case can arise when n < m and we've already found n pivots.
We don't need to consider any more rows, because this is already
the maximum possible number of pivots.

## _hermite_normal_form#for:i in range(m - 1, -1, -1)/for:j in range(k - 1, -1, -1) {lead}
k now points to the column in which we want to put a pivot.
We want zeros in all entries to the left of the pivot column.

## _hermite_normal_form#for:i in range(m - 1, -1, -1)/for:j in range(k - 1, -1, -1)/if:A[i][j] != 0/assign:u, v, d {lead}
Replace cols j, k by lin combs of these cols such that, in row i,
col j has 0, while col k has the gcd of their row i entries. Note
that this ensures a nonzero entry in col k.

## _hermite_normal_form#for:i in range(m - 1, -1, -1)/if:b < 0 {lead}
Do not want the pivot entry to be negative.

## _hermite_normal_form#for:i in range(m - 1, -1, -1)/if:b == 0 {lead}
The pivot entry will be 0 iff the row was 0 from the pivot col all the
way to the left. In this case, we are still working on the same pivot
col for the next row. Therefore:

## _hermite_normal_form#for:i in range(m - 1, -1, -1)/if:b == 0/else {lead}
If the pivot entry is nonzero, then we want to reduce all entries to its
right in the sense of the division algorithm, i.e. make them all remainders
w.r.t. the pivot as divisor.

## _hermite_normal_form#return {lead}
Finally, the HNF consists of those columns of A in which we succeeded in making
a nonzero pivot.

## _hermite_normal_form_modulo_D {doc}

    Perform the mod *D* Hermite Normal Form reduction algorithm on
    :py:class:`~.DomainMatrix` *A*.

    Explanation
    ===========

    If *A* is an $m \times n$ matrix of rank $m$, having Hermite Normal Form
    $W$, and if *D* is any positive integer known in advance to be a multiple
    of $\det(W)$, then the HNF of *A* can be computed by an algorithm that
    works mod *D* in order to prevent coefficient explosion.

    Parameters
    ==========

    A : :py:class:`~.DomainMatrix` over :ref:`ZZ`
        $m \times n$ matrix, having rank $m$.
    D : :ref:`ZZ`
        Positive integer, known to be a multiple of the determinant of the
        HNF of *A*.

    Returns
    =======

    :py:class:`~.DomainMatrix`
        The HNF of matrix *A*.

    Raises
    ======

    DMDomainError
        If the domain of the matrix is not :ref:`ZZ`, or
        if *D* is given but is not in :ref:`ZZ`.

    DMShapeError
        If the matrix has more rows than columns.

    References
    ==========

    .. [1] Cohen, H. *A Course in Computational Algebraic Number Theory.*
       (See Algorithm 2.4.8.)

    

## _hermite_normal_form_modulo_D.add_columns_mod_R#for:k in range(len(m)) {lead}
replace m[:, i] by (a*m[:, i] + b*m[:, j]) % R
and m[:, j] by (c*m[:, i] + d*m[:, j]) % R
