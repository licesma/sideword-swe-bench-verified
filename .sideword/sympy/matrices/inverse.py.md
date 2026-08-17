---
style: plain
---

## _pinv_full_rank {doc}
Subroutine for full row or column rank matrices.

    For full row rank matrices, inverse of ``A * A.H`` Exists.
    For full column rank matrices, inverse of ``A.H * A`` Exists.

    This routine can apply for both cases by checking the shape
    and have small decision.
    

## _pinv_rank_decomposition {doc}
Subroutine for rank decomposition

    With rank decompositions, `A` can be decomposed into two full-
    rank matrices, and each matrix can take pseudoinverse
    individually.
    

## _pinv_diagonalization {doc}
Subroutine using diagonalization

    This routine can sometimes fail if SymPy's eigenvalue
    computation is not reliable.
    

## _pinv#if:M.is_zero_matrix {lead}
Trivial case: pseudoinverse of all-zero matrix is its transpose.

## _verify_invertible {doc}
Initial check to see if a matrix is invertible. Raises or returns
    determinant for use in _inv_ADJ.

## _verify_invertible#if:zero is None {trail}
if equals() can't decide, will rref be able to?

## _inv_ADJ {doc}
Calculates the inverse using the adjugate matrix and a determinant.

    See Also
    ========

    inv
    inverse_GE
    inverse_LU
    inverse_CH
    inverse_LDL
    

## _inv_GE {doc}
Calculates the inverse using Gaussian elimination.

    See Also
    ========

    inv
    inverse_ADJ
    inverse_LU
    inverse_CH
    inverse_LDL
    

## _inv_LU {doc}
Calculates the inverse using LU decomposition.

    See Also
    ========

    inv
    inverse_ADJ
    inverse_GE
    inverse_CH
    inverse_LDL
    

## _inv_CH {doc}
Calculates the inverse using cholesky decomposition.

    See Also
    ========

    inv
    inverse_ADJ
    inverse_GE
    inverse_LU
    inverse_LDL
    

## _inv_LDL {doc}
Calculates the inverse using LDL decomposition.

    See Also
    ========

    inv
    inverse_ADJ
    inverse_GE
    inverse_LU
    inverse_CH
    

## _inv_QR {doc}
Calculates the inverse using QR decomposition.

    See Also
    ========

    inv
    inverse_ADJ
    inverse_GE
    inverse_CH
    inverse_LDL
    

## _inv_block {doc}
Calculates the inverse using BLOCKWISE inversion.

    See Also
    ========

    inv
    inverse_ADJ
    inverse_GE
    inverse_CH
    inverse_LDL
    
