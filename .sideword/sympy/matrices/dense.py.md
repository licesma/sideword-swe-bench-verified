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

## DenseMatrix.__getitem__#if:isinstance(key, tuple)/else/if:isinstance(key, slice) {lead}
row-wise decomposition of matrix

## DenseMatrix._eval_add#assign:mat {lead}
we assume both arguments are dense matrices since
sparse matrices have a higher priority

## DenseMatrix._eval_matrix_mul#if:self.cols != 0 and other.rows != 0 {lead}
if we multiply an n x 0 with a 0 x m, the
expected behavior is to produce an n x m matrix of zeros

## DenseMatrix._eval_matrix_mul#if:self.cols != 0 and other.rows != 0/for:i in range(new_len)/try/except:(TypeError, SympifyError)/assign:new_mat[i] {lead}
Some matrices don't work with `sum` or `Add`
They don't work with `sum` because `sum` tries to add `0`
Fall back to a safe way to multiply if the `Add` fails.

## DenseMatrix.as_immutable {doc}
Returns an Immutable version of this Matrix
        

## _force_mutable {doc}
Return a matrix as a Matrix, otherwise return x.

## MutableDenseMatrix._new#if:copy is False/if:len(args) != 3 {lead}
The input was rows, cols, [list].
It should be used directly without creating a copy.

## MutableDenseMatrix._new#if:copy is False/else/assign:flat_list/arg:flat_list {trail}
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

    sympy.matrices.matrices.MatrixCalculus.jacobian
    hessian
    

## zeros {doc}
Returns a matrix of zeros with ``rows`` rows and ``cols`` columns;
    if ``cols`` is omitted a square matrix will be returned.

    See Also
    ========

    ones
    eye
    diag
    
