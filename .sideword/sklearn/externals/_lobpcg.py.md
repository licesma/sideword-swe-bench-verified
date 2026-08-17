---
style: plain
---

## <module> {doc}

scikit-learn copy of scipy/sparse/linalg/eigen/lobpcg/lobpcg.py v1.3.0
to be deleted after scipy 1.3.0 becomes a dependency in scikit-lean
++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
Locally Optimal Block Preconditioned Conjugate Gradient Method (LOBPCG).

References
----------
.. [1] A. V. Knyazev (2001),
       Toward the Optimal Preconditioned Eigensolver: Locally Optimal
       Block Preconditioned Conjugate Gradient Method.
       SIAM Journal on Scientific Computing 23, no. 2,
       pp. 517-541. http://dx.doi.org/10.1137/S1064827500366124

.. [2] A. V. Knyazev, I. Lashuk, M. E. Argentati, and E. Ovchinnikov (2007),
       Block Locally Optimal Preconditioned Eigenvalue Xolvers (BLOPEX)
       in hypre and PETSc.  https://arxiv.org/abs/0705.2626

.. [3] A. V. Knyazev's C and MATLAB implementations:
       https://bitbucket.org/joseroman/blopex


## _save#call:np.savetxt {lead}
Used only when verbosity level > 10.

## _report_nonhermitian {doc}

    Report if `M` is not a hermitian matrix given its type.
    

## _as2d {doc}

    If the input array is 2D return it, if it is 1D, append a dimension,
    making it a column vector.
    

## _as2d#if:ar.ndim == 2/else {trail}
Assume 1!

## _makeOperator {doc}
Takes a dense numpy array or a sparse matrix or
    a function and makes an operator performing matrix * blockvector
    products.

## _applyConstraints {doc}
Changes blockVectorV in place.

## _b_orthonormalize {doc}
B-orthonormalize the given block vector using Cholesky.

## _b_orthonormalize#if:blockVectorBV is None/if:B is not None/else/assign:blockVectorBV {trail}
Shared data!!!

## _b_orthonormalize#try/assign:VBV~1 {lead}
VBV is a Cholesky factor from now on...

## _b_orthonormalize#try/if:B is not None {lead}
blockVectorV = (cho_solve((VBV.T, True), blockVectorV.T)).T

## _b_orthonormalize#try/if:B is not None/assign:blockVectorBV/arg:blockVectorBV {post}
blockVectorBV = (cho_solve((VBV.T, True), blockVectorBV.T)).T

## _b_orthonormalize#try/except:LinAlgError/assign:blockVectorV {lead}
raise ValueError('Cholesky has failed')

## _get_indx {doc}
Get `num` indices into `_lambda` depending on `largest` option.

## lobpcg#if:len(blockVectorX.shape) != 2 {lead}
Block size.

## lobpcg#if:(n - sizeY) < (5 * sizeX)/assign:sizeX {lead}
warn('The problem size is small compared to the block size.' \
       ' Using dense eigensolver instead of LOBPCG.')

## lobpcg#if:(n - sizeY) < (5 * sizeX)/if:largest~1 {lead}
Define the closed range of indices of eigenvalues to return.

## lobpcg#if:(n - sizeY) < (5 * sizeX)/if:largest~2/assign:vals {lead}
Reverse order to be compatible with eigs() in 'LM' mode.

## lobpcg#if:blockVectorY is not None~2 {lead}
Apply constraints to X.

## lobpcg#if:blockVectorY is not None~2/assign:gramYBY {lead}
gramYBY is a dense array.

## lobpcg#if:blockVectorY is not None~2/try/assign:gramYBY {lead}
gramYBY is a Cholesky factor from now on...

## lobpcg#assign:blockVectorX, blockVectorBX {lead}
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

## lobpcg#while:iterationNumber < maxIterations/if:M is not None/assign:activeBlockVectorR {lead}
Apply preconditioner T to the active residuals.

## lobpcg#while:iterationNumber < maxIterations/if:blockVectorY is not None {lead}
\#
Apply constraints to the preconditioned residuals.

## lobpcg#while:iterationNumber < maxIterations/if:B is not None~2 {lead}
\#
B-orthogonalize the preconditioned residuals to X.

## lobpcg#while:iterationNumber < maxIterations/assign:aux~2 {lead}
\#
B-orthonormalize the preconditioned residuals.

## lobpcg#while:iterationNumber < maxIterations/if:iterationNumber > 0~2/if:activeBlockVectorP is not None {lead}
Function _b_orthonormalize returns None if Cholesky fails

## lobpcg#while:iterationNumber < maxIterations/if:activeBlockVectorAR.dtype == 'float32' {lead}
\#
Perform the Rayleigh Ritz Procedure:
Compute symmetric Gram matrices:

## lobpcg#while:iterationNumber < maxIterations/if:residualNorms.max() > myeps and not explicitGramFlag/else/assign:explicitGramFlag {lead}
Once explicitGramFlag, forever explicitGramFlag.

## lobpcg#while:iterationNumber < maxIterations/if:B is None {lead}
Shared memory assingments to simplify the code

## lobpcg#while:iterationNumber < maxIterations/assign:gramXAR {lead}
Common submatrices:

## lobpcg._handle_gramA_gramB_verbosity#if:verbosityLevel > 10/call:np.savetxt~1 {lead}
Note: not documented, but leave it in here for now

## lobpcg#while:iterationNumber < maxIterations/if:not restart/try/except:LinAlgError/assign:restart {lead}
try again after dropping the direction vectors P from RR

## lobpcg#while:iterationNumber < maxIterations/if:verbosityLevel > 10~3/call:print/arg:'lambda:' {post}
        # Normalize eigenvectors!
        aux = np.sum( eigBlockVector.conj() * eigBlockVector, 0 )
        eigVecNorms = np.sqrt( aux )
        eigBlockVector = eigBlockVector / eigVecNorms[np.newaxis, :]
        eigBlockVector, aux = _b_orthonormalize( B, eigBlockVector )

## lobpcg#while:iterationNumber < maxIterations/if:B is not None~3 {lead}
Compute Ritz vectors.

## lobpcg#if:verbosityLevel > 0 {lead}
Future work: Need to add Postprocessing here:
Making sure eigenvectors "exactly" satisfy the blockVectorY constrains?
Making sure eigenvecotrs are "exactly" othonormalized by final "exact" RR
Computing the actual true residuals
