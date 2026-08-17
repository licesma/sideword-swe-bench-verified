---
style: plain
---

## <module> {doc}

===========================================
Sparse coding with a precomputed dictionary
===========================================

Transform a signal as a sparse combination of Ricker wavelets. This example
visually compares different sparse coding methods using the
:class:`sklearn.decomposition.SparseCoder` estimator. The Ricker (also known
as Mexican hat or the second derivative of a Gaussian) is not a particularly
good kernel to represent piecewise constant signals like this one. It can
therefore be seen how much adding different widths of atoms matters and it
therefore motivates learning the dictionary to best fit your type of signals.

The richer dictionary on the right is not larger in size, heavier subsampling
is performed in order to stay on the same order of magnitude.


## ricker_function {doc}
Discrete sub-sampled Ricker (Mexican hat) wavelet

## ricker_matrix {doc}
Dictionary of Ricker (Mexican hat) wavelets

## subsampling {trail}
subsampling factor

## D_fixed {lead}
Compute a wavelet dictionary

## y {lead}
Generate a signal

## estimators {lead}
List the different sparse coding methods in the following format:
(title, transform_algorithm, transform_alpha,
 transform_n_nozero_coefs, color)

## lstsq_rcond {lead}
Avoid FutureWarning about default value change when numpy >= 1.14

## <module>#for:subplot, (D, title) in enumerate(zip((D_fixed, D_multi), ('fixed width', 'multiple widths')))/for:title, algo, alpha, n_nonzero, color in estimators {lead}
Do a wavelet approximation

## <module>#for:subplot, (D, title) in enumerate(zip((D_fixed, D_multi), ('fixed width', 'multiple widths')))/assign:coder {lead}
Soft thresholding debiasing
