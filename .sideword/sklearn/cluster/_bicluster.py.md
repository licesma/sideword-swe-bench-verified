---
style: numpy
---

## <module> {doc}
Spectral biclustering algorithms.

## <module> {lead}
Authors : Kemal Eren
License: BSD 3 clause

## _scale_normalize {doc}
Normalize ``X`` by scaling rows and columns independently.

    Returns the normalized matrix and the row and column scaling
    factors.
    

## _bistochastic_normalize {doc}
Normalize rows and columns of ``X`` simultaneously so that all
    rows sum to one constant and all columns sum to a different
    constant.
    

## _bistochastic_normalize#assign:X {lead}
According to paper, this can also be done more efficiently with
deviation reduction and balancing algorithms.

## _log_normalize {doc}
Normalize ``X`` according to Kluger's log-interactions scheme.

## BaseSpectral {doc}
Base class for spectral biclustering.

## BaseSpectral._check_parameters {doc}
Validate parameters depending on the input data.

## BaseSpectral.fit {doc}
Create a biclustering for X.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Training data.

        y : Ignored
            Not used, present for API consistency by convention.

        Returns
        -------
        self : object
            SpectralBiclustering instance.
        

## BaseSpectral._svd {doc}
Returns first `n_components` left and right singular
        vectors u and v, discarding the first `n_discard`.
        

## BaseSpectral._svd#if:self.svd_method == "randomized"/elif:self.svd_method == "arpack"/if:np.any(np.isnan(vt))/assign:A {lead}
some eigenvalues of A * A.T are negative, causing
sqrt() to be np.nan. This causes some vectors in vt
to be np.nan.

## BaseSpectral._svd#if:self.svd_method == "randomized"/elif:self.svd_method == "arpack"/if:np.any(np.isnan(vt))/assign:v0 {lead}
initialize with [-1,1] as in ARPACK

## BaseSpectral._svd#if:self.svd_method == "randomized"/elif:self.svd_method == "arpack"/if:np.any(np.isnan(u))/assign:v0 {lead}
initialize with [-1,1] as in ARPACK

## SpectralBiclustering._check_parameters#if:isinstance(self.n_clusters, Integral)/else {trail}
tuple

## SpectralBiclustering._fit_best_piecewise {doc}
Find the ``n_best`` vectors that are best approximated by piecewise
        constant vectors.

        The piecewise vectors are found by k-means; the best is chosen
        according to Euclidean distance.

        

## SpectralBiclustering._project_and_cluster {doc}
Project ``data`` to ``vectors`` and cluster the result.
