---
style: plain
---

## <module> {doc}

Benchmarks on the power iterations phase in randomized SVD.

We test on various synthetic and real datasets the effect of increasing
the number of power iterations in terms of quality of approximation
and running time. A number greater than 0 should help with noisy matrices,
which are characterized by a slow spectral decay.

We test several policy for normalizing the power iterations. Normalization
is crucial to avoid numerical issues.

The quality of the approximation is measured by the spectral norm discrepancy
between the original input matrix and the reconstructed one (by multiplying
the randomized_svd's outputs). The spectral norm is always equivalent to the
largest singular value of a matrix. (3) justifies this choice. However, one can
notice in these experiments that Frobenius and spectral norms behave
very similarly in a qualitative sense. Therefore, we suggest to run these
benchmarks with `enable_spectral_norm = False`, as Frobenius' is MUCH faster to
compute.

The benchmarks follow.

(a) plot: time vs norm, varying number of power iterations
    data: many datasets
    goal: compare normalization policies and study how the number of power
    iterations affect time and norm

(b) plot: n_iter vs norm, varying rank of data and number of components for
    randomized_SVD
    data: low-rank matrices on which we control the rank
    goal: study whether the rank of the matrix and the number of components
    extracted by randomized SVD affect "the optimal" number of power iterations

(c) plot: time vs norm, varying datasets
    data: many datasets
    goal: compare default configurations

We compare the following algorithms:
-   randomized_svd(..., power_iteration_normalizer='none')
-   randomized_svd(..., power_iteration_normalizer='LU')
-   randomized_svd(..., power_iteration_normalizer='QR')
-   randomized_svd(..., power_iteration_normalizer='auto')
-   fbpca.pca() from https://github.com/facebook/fbpca (if installed)

Conclusion
----------
- n_iter=2 appears to be a good default value
- power_iteration_normalizer='none' is OK if n_iter is small, otherwise LU
  gives similar errors to QR but is cheaper. That's what 'auto' implements.

References
----------
(1) :arxiv:`"Finding structure with randomness:
    Stochastic algorithms for constructing approximate matrix decompositions."
    <0909.4061>`
    Halko, et al., (2009)

(2) A randomized algorithm for the decomposition of matrices
    Per-Gunnar Martinsson, Vladimir Rokhlin and Mark Tygert

(3) An implementation of a randomized algorithm for principal component
    analysis
    A. Szlam et al. 2014


## <module>#import:numpy {lead}
Author: Giorgio Patrini

## enable_spectral_norm {lead}
If this is enabled, tests are much slower and will crash with the large data

## MAX_MEMORY {lead~1}
TODO: compute approximate spectral norms with the power method as in
Estimating the largest eigenvalues by the power and Lanczos methods with
a random start, Jacek Kuczynski and Henryk Wozniakowski, SIAM Journal on
Matrix Analysis and Applications, 13 (4): 1094-1122, 1992.
This approximation is a very fast estimate of the spectral norm, but depends
on starting random vectors.

## MAX_MEMORY {lead~2}
Determine when to switch to batch computation for matrix norms,
in case the reconstructed (dense) matrix is too large

## CIFAR_FOLDER {lead}
The following datasets can be downloaded manually from:
CIFAR 10: https://www.cs.toronto.edu/~kriz/cifar-10-python.tar.gz
SVHN: http://ufldl.stanford.edu/housenumbers/train_32x32.mat

## svd_timing {doc}

    Measure time for decomposition
    

## svd_timing#if:method != "fbpca"/else/assign:U, mu, V {lead}
There is a different convention for l here

## norm_diff {doc}

    Compute the norm diff with the original matrix, when randomized
    SVD is called with *params.

    norm: 2 => spectral; 'fro' => Frobenius
    

## norm_diff#if:norm == 2/assign:v0 {lead}
s = sp.linalg.norm(A, ord=2)  # slow

## scalable_frobenius_norm_discrepancy#if:not sp.sparse.issparse(X) or ( X.shape[0] * X.shape[1] * X.dtype.itemsize < MAX_MEMORY )/assign:A {lead}
if the input is not sparse or sparse but not too big,
U.dot(np.diag(s).dot(V)) will fit in RAM
