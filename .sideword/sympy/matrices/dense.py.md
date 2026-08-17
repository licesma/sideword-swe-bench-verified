---
style: plain
---

## _iszero {doc}
Returns True if x is zero.

## DenseMatrix {doc}
Matrix implementation based on DomainMatrix as the internal representation

## DenseMatrix.is_MatrixExpr {lead}

DenseMatrix is a superclass for both MutableDenseMatrix and
ImmutableDenseMatrix. Methods shared by both classes but not for the
Sparse classes should be implemented here.


## DenseMatrix.as_immutable {doc}
Returns an Immutable version of this Matrix
        

## _force_mutable {doc}
Return a matrix as a Matrix, otherwise return x.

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
Converts Python list of SymPy expressions to a NumPy array.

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
    
