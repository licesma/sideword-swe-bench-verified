---
style: plain
---

## _iszero {doc}
Returns True if x is zero.

## _compare_sequence {doc}
Compares the elements of a list/tuple `a`
    and a list/tuple `b`.  `_compare_sequence((1,2), [1, 2])`
    is True, whereas `(1,2) == [1, 2]` is False

## _compare_sequence#if:type(a) is type(b)/return {lead}
if they are the same type, compare directly

## _compare_sequence#return {lead}
there is no overhead for calling `tuple` on a
tuple

## DenseMatrix.__getitem__#if:isinstance(key, tuple)/try/except:(TypeError, IndexError)/if:isinstance(i, slice)/assign:i {lead}
XXX remove list() when PY2 support is dropped

## DenseMatrix.__getitem__#if:isinstance(key, tuple)/try/except:(TypeError, IndexError)/if:isinstance(j, slice)/assign:j {lead}
XXX remove list() when PY2 support is dropped

## DenseMatrix.__getitem__#if:isinstance(key, tuple)/else/if:isinstance(key, slice) {lead}
row-wise decomposition of matrix

## DenseMatrix._cholesky {doc}
Helper function of cholesky.
        Without the error checks.
        To be used privately.
        Implements the Cholesky-Banachiewicz algorithm.
        Returns L such that L*L.H == self if hermitian flag is True,
        or L*L.T == self if hermitian is False.
        

## DenseMatrix._diagonal_solve {doc}
Helper function of function diagonal_solve,
        without the error checks, to be used privately.
        

## DenseMatrix._eval_add#assign:mat {lead}
we assume both arguments are dense matrices since
sparse matrices have a higher priority

## DenseMatrix._eval_matrix_mul#assign:self_rows, self_cols {lead}
cache attributes for faster access

## DenseMatrix._eval_matrix_mul#assign:new_mat {lead}
preallocate the array

## DenseMatrix._eval_matrix_mul#if:self.cols != 0 and other.rows != 0 {lead}
if we multiply an n x 0 with a 0 x m, the
expected behavior is to produce an n x m matrix of zeros

## DenseMatrix._eval_matrix_mul#if:self.cols != 0 and other.rows != 0/assign:mat {lead}
cache self._mat and other._mat for performance

## DenseMatrix._eval_matrix_mul#if:self.cols != 0 and other.rows != 0/for:i in range(len(new_mat))/try/except:(TypeError, SympifyError)/assign:vec {lead}
Block matrices don't work with `sum` or `Add` (ISSUE #11599)
They don't work with `sum` because `sum` tries to add `0`
initially, and for a matrix, that is a mix of a scalar and
a matrix, which raises a TypeError. Fall back to a
block-matrix-safe way to multiply if the `sum` fails.

## DenseMatrix._eval_inverse {doc}
Return the matrix inverse using the method indicated (default
        is Gauss elimination).

        kwargs
        ======

        method : ('GE', 'LU', or 'ADJ')
        iszerofunc
        try_block_diag

        Notes
        =====

        According to the ``method`` keyword, it calls the appropriate method:

          GE .... inverse_GE(); default
          LU .... inverse_LU()
          ADJ ... inverse_ADJ()

        According to the ``try_block_diag`` keyword, it will try to form block
        diagonal matrices using the method get_diag_blocks(), invert these
        individually, and then reconstruct the full inverse matrix.

        Note, the GE and LU methods may require the matrix to be simplified
        before it is inverted in order to properly detect zeros during
        pivoting. In difficult cases a custom zero detection function can
        be provided by setting the ``iszerosfunc`` argument to a function that
        should return True if its argument is zero. The ADJ routine computes
        the determinant and uses that to detect singular matrices in addition
        to testing for zeros on the diagonal.

        See Also
        ========

        inverse_LU
        inverse_GE
        inverse_ADJ
        

## DenseMatrix._eval_inverse#if:method == "GE"/else/raise:ValueError {lead}
make sure to add an invertibility check (as in inverse_LU)
if a new method is added.

## DenseMatrix._LDLdecomposition {doc}
Helper function of LDLdecomposition.
        Without the error checks.
        To be used privately.
        Returns L and D such that L*D*L.H == self if hermitian flag is True,
        or L*D*L.T == self if hermitian is False.
        

## DenseMatrix._LDLdecomposition#assign:D {lead}
https://en.wikipedia.org/wiki/Cholesky_decomposition#LDL_decomposition_2

## DenseMatrix._lower_triangular_solve {doc}
Helper function of function lower_triangular_solve.
        Without the error checks.
        To be used privately.
        

## DenseMatrix._upper_triangular_solve {doc}
Helper function of function upper_triangular_solve.
        Without the error checks, to be used privately. 

## DenseMatrix.as_immutable {doc}
Returns an Immutable version of this Matrix
        

## _force_mutable {doc}
Return a matrix as a Matrix, otherwise return x.

## MutableDenseMatrix._new#if:kwargs.get('copy', True) is False {lead}
if the `copy` flag is set to False, the input
was rows, cols, [list].  It should be used directly
without creating a copy.

## MutableDenseMatrix._new#if:kwargs.get('copy', True) is False/else/assign:flat_list/arg:flat_list {trail}
create a shallow copy

## MutableDenseMatrix.fill {doc}
Fill the matrix with the scalar value.

        See Also
        ========

        zeros
        ones
        

## MutableDenseMatrix.simplify {doc}
Applies simplify to the elements of a matrix in place.

        This is a shortcut for M.applyfunc(lambda x: simplify(x, ratio, measure))

        See Also
        ========

        sympy.simplify.simplify.simplify
        

## MutableDenseMatrix.zip_row_op {post}
Utility functions

## list2numpy {lead}
\##########
Numpy Utility Functions:
list2numpy, matrix2numpy, symmarray, rot_axis[123]
\##########

## list2numpy {doc}
Converts python list of SymPy expressions to a NumPy array.

    See Also
    ========

    matrix2numpy
    

## matrix2numpy {doc}
Converts SymPy's matrix to a NumPy array.

    See Also
    ========

    list2numpy
    

## casoratian {lead}
\##############
Functions
\##############

## eye {doc}
Create square identity matrix n x n

    See Also
    ========

    diag
    zeros
    ones
    

## diag#assign:kw {lead}
Extract any setting so we don't duplicate keywords sent
as named parameters:

## diag#assign:strict/arg:'strict' {trail}
lists will be converted to Matrices

## GramSchmidt {doc}
Apply the Gram-Schmidt process to a set of vectors.

    Parameters
    ==========

    vlist : List of Matrix
        Vectors to be orthogonalized for.

    orthonormal : Bool, optional
        If true, return an orthonormal basis.

    Returns
    =======

    vlist : List of Matrix
        Orthogonalized vectors

    Notes
    =====

    This routine is mostly duplicate from ``Matrix.orthogonalize``,
    except for some difference that this always raises error when
    linearly dependent vectors are found, and the keyword ``normalize``
    has been named as ``orthonormal`` in this function.

    See Also
    ========

    .matrices.MatrixSubspaces.orthogonalize

    References
    ==========

    .. [1] https://en.wikipedia.org/wiki/Gram%E2%80%93Schmidt_process
    

## hessian#if:isinstance(varlist, MatrixBase) {lead}
f is the expression representing a function f, return regular matrix

## hessian#if:not getattr(f, 'diff')/raise:ValueError {lead}
check differentiability

## hessian#for:k, g in enumerate(constraints)/if:not getattr(g, 'diff')/raise:ValueError {lead}
check differentiability

## ones {doc}
Returns a matrix of ones with ``rows`` rows and ``cols`` columns;
    if ``cols`` is omitted a square matrix will be returned.

    See Also
    ========

    zeros
    eye
    diag
    

## randMatrix#assign:prng {lead}
Note that ``Random()`` is equivalent to ``Random(None)``

## randMatrix#if:r != c {lead}
Symmetric case

## wronskian {doc}

    Compute Wronskian for [] of functions

    ::

                         | f1       f2        ...   fn      |
                         | f1'      f2'       ...   fn'     |
                         |  .        .        .      .      |
        W(f1, ..., fn) = |  .        .         .     .      |
                         |  .        .          .    .      |
                         |  (n)      (n)            (n)     |
                         | D   (f1) D   (f2)  ...  D   (fn) |

    see: https://en.wikipedia.org/wiki/Wronskian

    See Also
    ========

    sympy.matrices.mutable.Matrix.jacobian
    hessian
    

## zeros {doc}
Returns a matrix of zeros with ``rows`` rows and ``cols`` columns;
    if ``cols`` is omitted a square matrix will be returned.

    See Also
    ========

    ones
    eye
    diag
    
