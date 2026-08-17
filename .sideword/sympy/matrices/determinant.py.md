---
style: plain
---

## _find_reasonable_pivot {doc}
 Find the lowest index of an item in ``col`` that is
    suitable for a pivot.  If ``col`` consists only of
    Floats, the pivot with the largest norm is returned.
    Otherwise, the first element where ``iszerofunc`` returns
    False is used.  If ``iszerofunc`` does not return false,
    items are simplified and retested until a suitable
    pivot is found.

    Returns a 4-tuple
        (pivot_offset, pivot_val, assumed_nonzero, newly_determined)
    where pivot_offset is the index of the pivot, pivot_val is
    the (possibly simplified) value of the pivot, assumed_nonzero
    is True if an assumption that the pivot was non-zero
    was made without being proved, and newly_determined are
    elements that were simplified during the process of pivot
    finding.

## _find_reasonable_pivot#if:all(isinstance(x, (Float, Integer)) for x in col) and any( isinstance(x, Float) for x in col) {lead}
a column that contains a mix of floats and integers
but at least one float is considered a numerical
column, and so we do partial pivoting

## _find_reasonable_pivot#if:all(isinstance(x, (Float, Integer)) for x in col) and any( isinstance(x, Float) for x in col)/if:iszerofunc(max_value)/if:max_value != 0 {lead}
just because iszerofunc returned True, doesn't
mean the value is numerically zero.  Make sure
to replace all entries with numerical zeros

## _find_reasonable_pivot#assign:possible_zeros {lead}
PASS 1 (iszerofunc directly)

## _find_reasonable_pivot#for:i, x in enumerate(col)~1/if:is_zero == False {lead}
is someone wrote a custom iszerofunc, it may return
BooleanFalse or BooleanTrue instead of True or False,
so use == for comparison instead of `is`

## _find_reasonable_pivot#for:i, x in enumerate(col)~1/if:is_zero == False/return {lead}
we found something that is definitely not zero

## _find_reasonable_pivot#if:all(possible_zeros)~1 {lead}
by this point, we've found no certain non-zeros

## _find_reasonable_pivot#if:all(possible_zeros)~1/return {lead}
if everything is definitely zero, we have
no pivot

## _find_reasonable_pivot#for:i, x in enumerate(col)~2 {lead}
PASS 2 (iszerofunc after simplify)
we haven't found any for-sure non-zeros, so
go through the elements iszerofunc couldn't
make a determination about and opportunistically
simplify to see if we find something

## _find_reasonable_pivot#if:all(possible_zeros)~2 {lead}
after simplifying, some things that were recognized
as zeros might be zeros

## _find_reasonable_pivot#if:all(possible_zeros)~2/return {lead}
if everything is definitely zero, we have
no pivot

## _find_reasonable_pivot#for:i, x in enumerate(col)~3 {lead}
PASS 3 (.equals(0))
some expressions fail to simplify to zero, but
``.equals(0)`` evaluates to True.  As a last-ditch
attempt, apply ``.equals`` to these expressions

## _find_reasonable_pivot#for:i, x in enumerate(col)~3/if:x.equals(S.Zero)/assign:possible_zeros[i] {lead}
``.iszero`` may return False with
an implicit assumption (e.g., ``x.equals(0)``
when ``x`` is a symbol), so only treat it
as proved when ``.equals(0)`` returns True

## _find_reasonable_pivot#assign:i {lead}
at this point there is nothing that could definitely
be a pivot.  To maintain compatibility with existing
behavior, we'll assume that an illdetermined thing is
non-zero.  We should probably raise a warning in this case

## _find_reasonable_pivot_naive {doc}

    Helper that computes the pivot value and location from a
    sequence of contiguous matrix column elements. As a side effect
    of the pivot search, this function may simplify some of the elements
    of the input column. A list of these simplified entries and their
    indices are also returned.
    This function mimics the behavior of _find_reasonable_pivot(),
    but does less work trying to determine if an indeterminate candidate
    pivot simplifies to zero. This more naive approach can be much faster,
    with the trade-off that it may erroneously return a pivot that is zero.

    ``col`` is a sequence of contiguous column entries to be searched for
    a suitable pivot.
    ``iszerofunc`` is a callable that returns a Boolean that indicates
    if its input is zero, or None if no such determination can be made.
    ``simpfunc`` is a callable that simplifies its input. It must return
    its input if it does not simplify its input. Passing in
    ``simpfunc=None`` indicates that the pivot search should not attempt
    to simplify any candidate pivots.

    Returns a 4-tuple:
    (pivot_offset, pivot_val, assumed_nonzero, newly_determined)
    ``pivot_offset`` is the sequence index of the pivot.
    ``pivot_val`` is the value of the pivot.
    pivot_val and col[pivot_index] are equivalent, but will be different
    when col[pivot_index] was simplified during the pivot search.
    ``assumed_nonzero`` is a boolean indicating if the pivot cannot be
    guaranteed to be zero. If assumed_nonzero is true, then the pivot
    may or may not be non-zero. If assumed_nonzero is false, then
    the pivot is non-zero.
    ``newly_determined`` is a list of index-value pairs of pivot candidates
    that were simplified during the pivot search.
    

## _find_reasonable_pivot_naive#assign:indeterminates {lead}
indeterminates holds the index-value pairs of each pivot candidate
that is neither zero or non-zero, as determined by iszerofunc().
If iszerofunc() indicates that a candidate pivot is guaranteed
non-zero, or that every candidate pivot is zero then the contents
of indeterminates are unused.
Otherwise, the only viable candidate pivots are symbolic.
In this case, indeterminates will have at least one entry,
and all but the first entry are ignored when simpfunc is None.

## _find_reasonable_pivot_naive#for:i, col_val in enumerate(col)/if:col_val_is_zero == False/return {lead}
This pivot candidate is non-zero.

## _find_reasonable_pivot_naive#for:i, col_val in enumerate(col)/if:col_val_is_zero == False/elif:col_val_is_zero is None/call:indeterminates.append {lead}
The candidate pivot's comparison with zero
is indeterminate.

## _find_reasonable_pivot_naive#if:len(indeterminates) == 0/return {lead}
All candidate pivots are guaranteed to be zero, i.e. there is
no pivot.

## _find_reasonable_pivot_naive#if:simpfunc is None/return {lead}
Caller did not pass in a simplification function that might
determine if an indeterminate pivot candidate is guaranteed
to be nonzero, so assume the first indeterminate candidate
is non-zero.

## _find_reasonable_pivot_naive#assign:newly_determined {lead}
newly_determined holds index-value pairs of candidate pivots
that were simplified during the search for a non-zero pivot.

## _find_reasonable_pivot_naive#for:i, col_val in indeterminates/if:id(col_val) != id(tmp_col_val)/call:newly_determined.append {lead}
simpfunc() simplified this candidate pivot.

## _find_reasonable_pivot_naive#for:i, col_val in indeterminates/if:id(col_val) != id(tmp_col_val)/if:iszerofunc(tmp_col_val) == False/return {lead}
Candidate pivot simplified to a guaranteed non-zero value.

## _berkowitz_toeplitz_matrix {lead}
This functions is a candidate for caching if it gets implemented for matrices.

## _berkowitz_toeplitz_matrix {doc}
Return (A,T) where T the Toeplitz matrix used in the Berkowitz algorithm
    corresponding to ``M`` and A is the first principal submatrix.
    

## _berkowitz_toeplitz_matrix#if:M.rows == 0 and M.cols == 0 {lead}
the 0 x 0 case is trivial

## _berkowitz_toeplitz_matrix#assign:a, R {lead}

Partition M = [ a_11  R ]
                 [ C     A ]


## _berkowitz_toeplitz_matrix#assign:diags~1 {lead~1}

The Toeplitz matrix looks like

 [ 1                                     ]
 [ -a         1                          ]
 [ -RC       -a        1                 ]
 [ -RAC     -RC       -a       1         ]
 [ -RA**2C -RAC      -RC      -a       1 ]
 etc.

## _berkowitz_toeplitz_matrix#assign:diags~1 {lead~2}
Compute the diagonal entries.
Because multiplying matrix times vector is so much
more efficient than matrix times matrix, recursively
compute -R * A**n * C.

## _berkowitz_vector {lead}
This functions is a candidate for caching if it gets implemented for matrices.

## _berkowitz_vector {doc}
 Run the Berkowitz algorithm and return a vector whose entries
        are the coefficients of the characteristic polynomial of ``M``.

        Given N x N matrix, efficiently compute
        coefficients of characteristic polynomials of ``M``
        without division in the ground domain.

        This method is particularly useful for computing determinant,
        principal minors and characteristic polynomial when ``M``
        has complicated coefficients e.g. polynomials. Semi-direct
        usage of this algorithm is also important in computing
        efficiently sub-resultant PRS.

        Assuming that M is a square matrix of dimension N x N and
        I is N x N identity matrix, then the Berkowitz vector is
        an N x 1 vector whose entries are coefficients of the
        polynomial

                        charpoly(M) = det(t*I - M)

        As a consequence, all polynomials generated by Berkowitz
        algorithm are monic.

        For more information on the implemented algorithm refer to:

        [1] S.J. Berkowitz, On computing the determinant in small
            parallel time using a small number of processors, ACM,
            Information Processing Letters 18, 1984, pp. 147-150

        [2] M. Keber, Division-Free computation of sub-resultants
            using Bezout matrices, Tech. Report MPI-I-2006-1-006,
            Saarbrucken, 2006
    

## _berkowitz_vector#if:M.rows == 0 and M.cols == 0 {lead}
handle the trivial cases

## _charpoly {lead}
This functions is a candidate for caching if it gets implemented for matrices.

## _det {lead}
This functions is a candidate for caching if it gets implemented for matrices.

## _det#assign:method {lead}
sanitize `method`

## _det#if:n == M.cols {trail}
square check is done in individual method functions

## _det#for:b in M.strongly_connected_components()/if:method == "domain-ge" {trail}
uses DomainMatrix to evalute determinant

## _det_bareiss {lead}
This functions is a candidate for caching if it gets implemented for matrices.

## _det_bareiss {doc}
Compute matrix determinant using Bareiss' fraction-free
    algorithm which is an extension of the well known Gaussian
    elimination method. This approach is best suited for dense
    symbolic matrices and will result in a determinant with
    minimal number of fractions. It means that less term
    rewriting is needed on resulting formulae.

    Parameters
    ==========

    iszerofunc : function, optional
        The function to use to determine zeros when doing an LU decomposition.
        Defaults to ``lambda x: x.is_zero``.

    TODO: Implement algorithm for sparse matrices (SFF),
    http://www.eecis.udel.edu/~saunders/papers/sffge/it5.ps.
    

## _det_bareiss.bareiss {lead}
Recursively implemented Bareiss' algorithm as per Deanna Richelle Leggett's
thesis http://www.math.usm.edu/perry/Research/Thesis_DRL.pdf

## _det_bareiss.bareiss#assign:pivot_pos, pivot_val, _, _ {lead}
find a pivot and extract the remaining matrix
With the default iszerofunc, _find_reasonable_pivot slows down
the computation by the factor of 2.5 in one test.
Relevant issues: #10279 and #13877.

## _det_bareiss.bareiss#assign:sign {lead}
if we have a valid pivot, we'll do a "row swap", so keep the
sign of the det

## _det_bareiss.bareiss#assign:rows {lead}
we want every row but the pivot row and every column

## _det_bareiss#if:M.rows == 0/return {post}
sympy/matrices/tests/test_matrices.py contains a test that
suggests that the determinant of a 0 x 0 matrix is one, by
convention.

## _det_berkowitz {doc}
 Use the Berkowitz algorithm to compute the determinant.

## _det_berkowitz#if:M.rows == 0/return {post}
sympy/matrices/tests/test_matrices.py contains a test that
suggests that the determinant of a 0 x 0 matrix is one, by
convention.

## _det_LU {lead}
This functions is a candidate for caching if it gets implemented for matrices.

## _det_LU {doc}
 Computes the determinant of a matrix from its LU decomposition.
    This function uses the LU decomposition computed by
    LUDecomposition_Simple().

    The keyword arguments iszerofunc and simpfunc are passed to
    LUDecomposition_Simple().
    iszerofunc is a callable that returns a boolean indicating if its
    input is zero, or None if it cannot make the determination.
    simpfunc is a callable that simplifies its input.
    The default is simpfunc=None, which indicate that the pivot search
    algorithm should not attempt to simplify any candidate pivots.
    If simpfunc fails to simplify its input, then it must return its input
    instead of a copy.

    Parameters
    ==========

    iszerofunc : function, optional
        The function to use to determine zeros when doing an LU decomposition.
        Defaults to ``lambda x: x.is_zero``.

    simpfunc : function, optional
        The simplification function to use when looking for zeros for pivots.
    

## _det_LU#if:M.rows == 0/return {post}
sympy/matrices/tests/test_matrices.py contains a test that
suggests that the determinant of a 0 x 0 matrix is one, by
convention.

## _det_LU#assign:lu, row_swaps {post}
P*A = L*U => det(A) = det(L)*det(U)/det(P) = det(P)*det(U).
Lower triangular factor L encoded in lu has unit diagonal => det(L) = 1.
P is a permutation matrix => det(P) in {-1, 1} => 1/det(P) = det(P).
LUdecomposition_Simple() returns a list of row exchange index pairs, rather
than a permutation matrix, but det(P) = (-1)**len(row_swaps).

## _det_LU#if:iszerofunc(lu[lu.rows-1, lu.rows-1]) {lead}
Avoid forming the potentially time consuming  product of U's diagonal entries
if the product is zero.
Bottom right entry of U is 0 => det(A) = 0.
It may be impossible to determine if this entry of U is zero when it is symbolic.

## _det_LU#assign:det {lead}
Compute det(P)

## _det_LU#for:k in range(lu.rows) {lead}
Compute det(U) by calculating the product of U's diagonal entries.
The upper triangular portion of lu is the upper triangular portion of the
U factor in the LU decomposition.

## _det_LU#return {lead}
return det(P)*det(U)
