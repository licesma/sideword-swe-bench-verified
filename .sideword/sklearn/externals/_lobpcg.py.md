---
style: plain
---

## <module> {doc}

scikit-learn copy of scipy/sparse/linalg/_eigen/lobpcg/lobpcg.py v1.10
to be deleted after scipy 1.4 becomes a dependency in scikit-lean
++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
Locally Optimal Block Preconditioned Conjugate Gradient Method (LOBPCG).

References
----------
.. [1] A. V. Knyazev (2001),
       Toward the Optimal Preconditioned Eigensolver: Locally Optimal
       Block Preconditioned Conjugate Gradient Method.
       SIAM Journal on Scientific Computing 23, no. 2,
       pp. 517-541. :doi:`10.1137/S1064827500366124`

.. [2] A. V. Knyazev, I. Lashuk, M. E. Argentati, and E. Ovchinnikov (2007),
       Block Locally Optimal Preconditioned Eigenvalue Xolvers (BLOPEX)
       in hypre and PETSc.  :arxiv:`0705.2626`

.. [3] A. V. Knyazev's C and MATLAB implementations:
       https://github.com/lobpcg/blopex


## _report_nonhermitian {doc}

    Report if `M` is not a Hermitian matrix given its type.
    

## _as2d {doc}

    If the input array is 2D return it, if it is 1D, append a dimension,
    making it a column vector.
    

## _as2d#if:ar.ndim == 2/else {trail}
Assume 1!

## _applyConstraints {doc}
Changes blockVectorV in place.

## _b_orthonormalize {doc}
in-place B-orthonormalize the given block vector using Cholesky.

## _b_orthonormalize#if:blockVectorBV is None/if:B is not None/else/assign:blockVectorBV {trail}
Shared data!!!

## _b_orthonormalize#try/assign:VBV~1 {lead}
VBV is a Cholesky factor from now on...

## _b_orthonormalize#try/if:B is not None {lead}
blockVectorV = (cho_solve((VBV.T, True), blockVectorV.T)).T

## _b_orthonormalize#try/if:B is not None/assign:blockVectorBV {post}
blockVectorBV = (cho_solve((VBV.T, True), blockVectorBV.T)).T

## _get_indx {doc}
Get `num` indices into `_lambda` depending on `largest` option.

## lobpcg#if:blockVectorX is None~1 {lead}
Block size.

## lobpcg#if:not np.issubdtype(blockVectorX.dtype, np.inexact) {lead}
Data type of iterates, determined by X, must be inexact

## lobpcg#if:(n - sizeY) < (5 * sizeX)/if:largest {lead}
Define the closed range of indices of eigenvalues to return.

## lobpcg#if:(n - sizeY) < (5 * sizeX)/try~2/if:"subset_by_index" in inspect.signature(eigh).parameters/assign:additional_params {lead}
scipy >= 1.5

## lobpcg#if:(n - sizeY) < (5 * sizeX)/try~2/if:"subset_by_index" in inspect.signature(eigh).parameters/else/assign:additional_params {lead}
deprecated in scipy == 1.10

## lobpcg#if:(n - sizeY) < (5 * sizeX)/try~2/if:largest/assign:vals {lead}
Reverse order to be compatible with eigs() in 'LM' mode.

## lobpcg#if:blockVectorY is not None~2 {lead}
Apply constraints to X.

## lobpcg#if:blockVectorY is not None~2/assign:gramYBY {lead}
gramYBY is a dense array.

## lobpcg#if:blockVectorY is not None~2/try/assign:gramYBY {lead}
gramYBY is a Cholesky factor from now on...

## lobpcg#assign:blockVectorX, blockVectorBX, _, _ {lead}
\#
B-orthonormalize X.

## lobpcg#assign:blockVectorAX~1 {lead}
\#
Compute the initial Ritz vectors: solve the eigenproblem.

## lobpcg#assign:activeMask {lead}
\#
Active index set.

## lobpcg#assign:blockVectorP {lead}
\#
Main iteration loop.

## lobpcg#assign:blockVectorP {trail}
set during iteration

## lobpcg#while:iterationNumber < maxiter/if:M is not None/assign:activeBlockVectorR {lead}
Apply preconditioner T to the active residuals.

## lobpcg#while:iterationNumber < maxiter/if:blockVectorY is not None {lead}
\#
Apply constraints to the preconditioned residuals.

## lobpcg#while:iterationNumber < maxiter/if:B is not None~2 {lead}
\#
B-orthogonalize the preconditioned residuals to X.

## lobpcg#while:iterationNumber < maxiter/assign:aux~2 {lead}
\#
B-orthonormalize the preconditioned residuals.

## lobpcg#while:iterationNumber < maxiter/if:iterationNumber > 0~2/if:activeBlockVectorP is not None {lead}
Function _b_orthonormalize returns None if Cholesky fails

## lobpcg#while:iterationNumber < maxiter/if:activeBlockVectorAR.dtype == "float32" {lead}
\#
Perform the Rayleigh Ritz Procedure:
Compute symmetric Gram matrices:

## lobpcg#while:iterationNumber < maxiter/if:residualNorms.max() > myeps and not explicitGramFlag/else/assign:explicitGramFlag {lead}
Once explicitGramFlag, forever explicitGramFlag.

## lobpcg#while:iterationNumber < maxiter/if:B is None {lead}
Shared memory assingments to simplify the code

## lobpcg#while:iterationNumber < maxiter/assign:gramXAR {lead}
Common submatrices:

## lobpcg#while:iterationNumber < maxiter/if:not restart/try/except:LinAlgError/if:verbosityLevel {lead}
raise ValueError("eigh failed in lobpcg iterations") from e

## lobpcg#while:iterationNumber < maxiter/if:not restart/try/except:LinAlgError/assign:restart {lead}
try again after dropping the direction vectors P from RR

## lobpcg#while:iterationNumber < maxiter/if:restart/try/except:LinAlgError/call:warnings.warn {lead}
raise ValueError("eigh failed in lobpcg iterations") from e

## lobpcg#while:iterationNumber < maxiter/if:B is not None~3 {lead}
Compute Ritz vectors.

## lobpcg#if:retLambdaHistory~3 {lead}
Use old lambda in case of early loop exit.

## lobpcg#if:blockVectorY is not None~3 {lead}
Making eigenvectors "exactly" satisfy the blockVectorY constrains

## lobpcg#assign:blockVectorAX~3 {lead}
Making eigenvectors "exactly" othonormalized by final "exact" RR
