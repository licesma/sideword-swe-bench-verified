---
style: numpy
---

## <module> {lead}
Authors: Alexandre Gramfort <alexandre.gramfort@inria.fr>
         Mathieu Blondel <mathieu@mblondel.org>
         Robert Layton <robertlayton@gmail.com>
         Andreas Mueller <amueller@ais.uni-bonn.de>
         Philippe Gervais <philippe.gervais@inria.fr>
         Lars Buitinck
         Joel Nothman <joel.nothman@gmail.com>
License: BSD 3 clause

## _return_float_dtype {lead}
Utility Functions

## _return_float_dtype {doc}

    1. If dtype of X and Y is float32, then dtype float32 is returned.
    2. Else dtype float is returned.
    

## check_pairwise_arrays {doc}
Set X and Y appropriately and checks inputs.

    If Y is None, it is set as a pointer to X (i.e. not a copy).
    If Y is given, this does not happen.
    All distance metrics should use this function first to assert that the
    given parameters are correct and safe to use.

    Specifically, this function first ensures that both X and Y are arrays,
    then checks that they are at least two dimensional while ensuring that
    their elements are floats (or dtype if provided). Finally, the function
    checks that the size of the second dimension of the two arrays is equal, or
    the equivalent check for a precomputed distance matrix.

    Parameters
    ----------
    X : {array-like, sparse matrix} of shape (n_samples_X, n_features)

    Y : {array-like, sparse matrix} of shape (n_samples_Y, n_features)

    precomputed : bool, default=False
        True if X is to be treated as precomputed distances to the samples in
        Y.

    dtype : str, type, list of type, default=None
        Data type required for X and Y. If None, the dtype will be an
        appropriate float type selected by _return_float_dtype.

        .. versionadded:: 0.18

    accept_sparse : str, bool or list/tuple of str, default='csr'
        String[s] representing allowed sparse matrix formats, such as 'csc',
        'csr', etc. If the input is sparse but not in the allowed format,
        it will be converted to the first listed format. True allows the input
        to be any format. False means that a sparse matrix input will
        raise an error.

    force_all_finite : bool or 'allow-nan', default=True
        Whether to raise an error on np.inf, np.nan, pd.NA in array. The
        possibilities are:

        - True: Force all values of array to be finite.
        - False: accepts np.inf, np.nan, pd.NA in array.
        - 'allow-nan': accepts only np.nan and pd.NA values in array. Values
          cannot be infinite.

        .. versionadded:: 0.22
           ``force_all_finite`` accepts the string ``'allow-nan'``.

        .. versionchanged:: 0.23
           Accepts `pd.NA` and converts it into `np.nan`.

    copy : bool, default=False
        Whether a forced copy will be triggered. If copy=False, a copy might
        be triggered by a conversion.

        .. versionadded:: 0.22

    Returns
    -------
    safe_X : {array-like, sparse matrix} of shape (n_samples_X, n_features)
        An array equal to X, guaranteed to be a numpy array.

    safe_Y : {array-like, sparse matrix} of shape (n_samples_Y, n_features)
        An array equal to Y if Y was not None, guaranteed to be a numpy array.
        If Y was None, safe_Y will be a pointer to X.
    

## check_paired_arrays {doc}
Set X and Y appropriately and checks inputs for paired distances.

    All paired distance metrics should use this function first to assert that
    the given parameters are correct and safe to use.

    Specifically, this function first ensures that both X and Y are arrays,
    then checks that they are at least two dimensional while ensuring that
    their elements are floats. Finally, the function checks that the size
    of the dimensions of the two arrays are equal.

    Parameters
    ----------
    X : {array-like, sparse matrix} of shape (n_samples_X, n_features)

    Y : {array-like, sparse matrix} of shape (n_samples_Y, n_features)

    Returns
    -------
    safe_X : {array-like, sparse matrix} of shape (n_samples_X, n_features)
        An array equal to X, guaranteed to be a numpy array.

    safe_Y : {array-like, sparse matrix} of shape (n_samples_Y, n_features)
        An array equal to Y if Y was not None, guaranteed to be a numpy array.
        If Y was None, safe_Y will be a pointer to X.
    

## euclidean_distances {lead}
Pairwise distances

## _euclidean_distances {doc}
Computational part of euclidean_distances

    Assumes inputs are already checked.

    If norms are passed as float32, they are unused. If arrays are passed as
    float32, norms needs to be recomputed on upcast chunks.
    TODO: use a float64 accumulator in row_norms to avoid the latter.
    

## _euclidean_distances#if:X.dtype == np.float32/assign:distances {lead}
To minimize precision issues with float32, we compute the distance
matrix on chunks of X and Y upcast to float64

## _euclidean_distances#if:X.dtype == np.float32/else/assign:distances~1 {lead}
if dtype is already float64, no need to chunk and upcast

## _euclidean_distances#if:X is Y {lead}
Ensure that distances between vectors and themselves are set to 0.0.
This may not be the case due to floating point rounding errors.

## nan_euclidean_distances#assign:missing_X {lead}
Get missing mask for X

## nan_euclidean_distances#assign:missing_Y {lead}
Get missing mask for Y

## nan_euclidean_distances#assign:X[missing_X] {lead}
set missing values to zero

## nan_euclidean_distances#assign:XX {lead}
Adjust distances for missing values

## nan_euclidean_distances#if:X is Y/call:np.fill_diagonal {lead}
Ensure that distances between vectors and themselves are set to 0.0.
This may not be the case due to floating point rounding errors.

## nan_euclidean_distances#call:np.maximum {lead}
avoid divide by zero

## _euclidean_distances_upcast {doc}
Euclidean distances between X and Y.

    Assumes X and Y have float32 dtype.
    Assumes XX and YY have float64 dtype or are None.

    X and Y are upcast to float64 by chunks, which size is chosen to limit
    memory increase by approximately 10% (at least 10MiB).
    

## _euclidean_distances_upcast#if:batch_size is None/assign:maxmem {lead}
Allow 10% more memory than X, Y and the distance matrix take (at
least 10MiB)

## _euclidean_distances_upcast#if:batch_size is None/assign:tmp {lead}
The increase amount of memory in 8-byte blocks is:
- x_density * batch_size * n_features (copy of chunk of X)
- y_density * batch_size * n_features (copy of chunk of Y)
- batch_size * batch_size (chunk of distance matrix)
Hence x² + (xd+yd)kx = M, where x=batch_size, k=n_features, M=maxmem
                                xd=x_density and yd=y_density

## _euclidean_distances_upcast#for:i, x_slice in enumerate(x_batches)/for:j, y_slice in enumerate(y_batches)/if:X is Y and j < i/assign:d {lead}
when X is Y the distance matrix is symmetric so we only need
to compute half of it.

## _argmin_min_reduce#assign:indices {lead}
`start` is specified in the signature but not used. This is because the higher
order `pairwise_distances_chunked` function needs reduction functions that are
passed as argument to have a two arguments signature.

## _argmin_reduce#return {lead}
`start` is specified in the signature but not used. This is because the higher
order `pairwise_distances_chunked` function needs reduction functions that are
passed as argument to have a two arguments signature.

## pairwise_distances_argmin_min {doc}
Compute minimum distances between one point and a set of points.

    This function computes for each row in X, the index of the row of Y which
    is closest (according to the specified distance). The minimal distances are
    also returned.

    This is mostly equivalent to calling:

        (pairwise_distances(X, Y=Y, metric=metric).argmin(axis=axis),
         pairwise_distances(X, Y=Y, metric=metric).min(axis=axis))

    but uses much less memory, and is faster for large arrays.

    Parameters
    ----------
    X : {array-like, sparse matrix} of shape (n_samples_X, n_features)
        Array containing points.

    Y : {array-like, sparse matrix} of shape (n_samples_Y, n_features)
        Array containing points.

    axis : int, default=1
        Axis along which the argmin and distances are to be computed.

    metric : str or callable, default='euclidean'
        Metric to use for distance computation. Any metric from scikit-learn
        or scipy.spatial.distance can be used.

        If metric is a callable function, it is called on each
        pair of instances (rows) and the resulting value recorded. The callable
        should take two arrays as input and return one value indicating the
        distance between them. This works for Scipy's metrics, but is less
        efficient than passing the metric name as a string.

        Distance matrices are not supported.

        Valid values for metric are:

        - from scikit-learn: ['cityblock', 'cosine', 'euclidean', 'l1', 'l2',
          'manhattan']

        - from scipy.spatial.distance: ['braycurtis', 'canberra', 'chebyshev',
          'correlation', 'dice', 'hamming', 'jaccard', 'kulsinski',
          'mahalanobis', 'minkowski', 'rogerstanimoto', 'russellrao',
          'seuclidean', 'sokalmichener', 'sokalsneath', 'sqeuclidean',
          'yule']

        See the documentation for scipy.spatial.distance for details on these
        metrics.

        .. note::
           `'kulsinski'` is deprecated from SciPy 1.9 and will be removed in SciPy 1.11.

    metric_kwargs : dict, default=None
        Keyword arguments to pass to specified metric function.

    Returns
    -------
    argmin : ndarray
        Y[argmin[i], :] is the row in Y that is closest to X[i, :].

    distances : ndarray
        The array of minimum distances. `distances[i]` is the distance between
        the i-th row in X and the argmin[i]-th row in Y.

    See Also
    --------
    pairwise_distances : Distances between every pair of samples of X and Y.
    pairwise_distances_argmin : Same as `pairwise_distances_argmin_min` but only
        returns the argmins.
    

## pairwise_distances_argmin_min#if:ArgKmin.is_usable_for(X, Y, metric)/if:metric_kwargs.get("squared", False) and metric == "euclidean" {lead}
This is an adaptor for one "sqeuclidean" specification.
For this backend, we can directly use "sqeuclidean".

## pairwise_distances_argmin_min#if:ArgKmin.is_usable_for(X, Y, metric)/assign:indices {post}
Joblib-based backend, which is used when user-defined callable
are passed for metric.

## pairwise_distances_argmin_min#if:ArgKmin.is_usable_for(X, Y, metric)/else/with:config_context(assume_finite=True) {lead~1}
This won't be used in the future once PairwiseDistancesReductions support:
  - DistanceMetrics which work on supposedly binary data
  - CSR-dense and dense-CSR case if 'euclidean' in metric.

## pairwise_distances_argmin_min#if:ArgKmin.is_usable_for(X, Y, metric)/else/with:config_context(assume_finite=True) {lead~2}
Turn off check for finiteness because this is costly and because arrays
have already been validated.

## pairwise_distances_argmin {doc}
Compute minimum distances between one point and a set of points.

    This function computes for each row in X, the index of the row of Y which
    is closest (according to the specified distance).

    This is mostly equivalent to calling:

        pairwise_distances(X, Y=Y, metric=metric).argmin(axis=axis)

    but uses much less memory, and is faster for large arrays.

    This function works with dense 2D arrays only.

    Parameters
    ----------
    X : {array-like, sparse matrix} of shape (n_samples_X, n_features)
        Array containing points.

    Y : {array-like, sparse matrix} of shape (n_samples_Y, n_features)
        Arrays containing points.

    axis : int, default=1
        Axis along which the argmin and distances are to be computed.

    metric : str or callable, default="euclidean"
        Metric to use for distance computation. Any metric from scikit-learn
        or scipy.spatial.distance can be used.

        If metric is a callable function, it is called on each
        pair of instances (rows) and the resulting value recorded. The callable
        should take two arrays as input and return one value indicating the
        distance between them. This works for Scipy's metrics, but is less
        efficient than passing the metric name as a string.

        Distance matrices are not supported.

        Valid values for metric are:

        - from scikit-learn: ['cityblock', 'cosine', 'euclidean', 'l1', 'l2',
          'manhattan']

        - from scipy.spatial.distance: ['braycurtis', 'canberra', 'chebyshev',
          'correlation', 'dice', 'hamming', 'jaccard', 'kulsinski',
          'mahalanobis', 'minkowski', 'rogerstanimoto', 'russellrao',
          'seuclidean', 'sokalmichener', 'sokalsneath', 'sqeuclidean',
          'yule']

        See the documentation for scipy.spatial.distance for details on these
        metrics.

        .. note::
           `'kulsinski'` is deprecated from SciPy 1.9 and will be removed in SciPy 1.11.

    metric_kwargs : dict, default=None
        Keyword arguments to pass to specified metric function.

    Returns
    -------
    argmin : numpy.ndarray
        Y[argmin[i], :] is the row in Y that is closest to X[i, :].

    See Also
    --------
    pairwise_distances : Distances between every pair of samples of X and Y.
    pairwise_distances_argmin_min : Same as `pairwise_distances_argmin` but also
        returns the distances.
    

## pairwise_distances_argmin#if:ArgKmin.is_usable_for(X, Y, metric)/if:metric_kwargs.get("squared", False) and metric == "euclidean" {lead}
This is an adaptor for one "sqeuclidean" specification.
For this backend, we can directly use "sqeuclidean".

## pairwise_distances_argmin#if:ArgKmin.is_usable_for(X, Y, metric)/assign:indices~2 {post}
Joblib-based backend, which is used when user-defined callable
are passed for metric.

## pairwise_distances_argmin#if:ArgKmin.is_usable_for(X, Y, metric)/else/with:config_context(assume_finite=True) {lead~1}
This won't be used in the future once PairwiseDistancesReductions support:
  - DistanceMetrics which work on supposedly binary data
  - CSR-dense and dense-CSR case if 'euclidean' in metric.

## pairwise_distances_argmin#if:ArgKmin.is_usable_for(X, Y, metric)/else/with:config_context(assume_finite=True) {lead~2}
Turn off check for finiteness because this is costly and because arrays
have already been validated.

## pairwise_distances_argmin#if:ArgKmin.is_usable_for(X, Y, metric)/else/with:config_context(assume_finite=True)/assign:indices/arg:list( pairwise_distances_chunked( X, Y, reduce_func=_argmin_reduce, metric=metric, **metric_kwargs ) )/arg:pairwise_distances_chunked( X, Y, reduce_func=_argmin_reduce, metric=metric, **metric_kwargs ) {lead}
This returns a np.ndarray generator whose arrays we need
to flatten into one.

## manhattan_distances#if:sum_over_features != "deprecated" {lead}
TODO(1.4): remove sum_over_features

## manhattan_distances#if:issparse(X) or issparse(Y)/call:X.sum_duplicates {trail}
this also sorts indices in-place

## cosine_distances {doc}
Compute cosine distance between samples in X and Y.

    Cosine distance is defined as 1.0 minus the cosine similarity.

    Read more in the :ref:`User Guide <metrics>`.

    Parameters
    ----------
    X : {array-like, sparse matrix} of shape (n_samples_X, n_features)
        Matrix `X`.

    Y : {array-like, sparse matrix} of shape (n_samples_Y, n_features), \
            default=None
        Matrix `Y`.

    Returns
    -------
    distance matrix : ndarray of shape (n_samples_X, n_samples_Y)
        Returns the cosine distance between samples in X and Y.

    See Also
    --------
    cosine_similarity : Compute cosine similarity between samples in X and Y.
    scipy.spatial.distance.cosine : Dense matrices only.
    

## cosine_distances#assign:S~1 {lead}
1.0 - cosine_similarity(X, Y) without copy

## cosine_distances#if:X is Y or Y is None/assign:S[np.diag_indices_from(S)] {lead}
Ensure that distances between vectors and themselves are set to 0.0.
This may not be the case due to floating point rounding errors.

## paired_euclidean_distances {lead}
Paired distances

## paired_euclidean_distances {doc}
Compute the paired euclidean distances between X and Y.

    Read more in the :ref:`User Guide <metrics>`.

    Parameters
    ----------
    X : array-like of shape (n_samples, n_features)
        Input array/matrix X.

    Y : array-like of shape (n_samples, n_features)
        Input array/matrix Y.

    Returns
    -------
    distances : ndarray of shape (n_samples,)
        Output array/matrix containing the calculated paired euclidean
        distances.
    

## paired_cosine_distances {doc}

    Compute the paired cosine distances between X and Y.

    Read more in the :ref:`User Guide <metrics>`.

    Parameters
    ----------
    X : array-like of shape (n_samples, n_features)
        An array where each row is a sample and each column is a feature.

    Y : array-like of shape (n_samples, n_features)
        An array where each row is a sample and each column is a feature.

    Returns
    -------
    distances : ndarray of shape (n_samples,)
        Returns the distances between the row vectors of `X`
        and the row vectors of `Y`, where `distances[i]` is the
        distance between `X[i]` and `Y[i]`.

    Notes
    -----
    The cosine distance is equivalent to the half the squared
    euclidean distance if each sample is normalized to unit norm.
    

## paired_distances#if:metric in PAIRED_DISTANCES/elif:callable(metric)/assign:X, Y {lead}
Check the matrix first (it is usually done by the metric)

## linear_kernel {lead}
Kernels

## linear_kernel {doc}

    Compute the linear kernel between X and Y.

    Read more in the :ref:`User Guide <linear_kernel>`.

    Parameters
    ----------
    X : ndarray of shape (n_samples_X, n_features)
        A feature array.

    Y : ndarray of shape (n_samples_Y, n_features), default=None
        An optional second feature array. If `None`, uses `Y=X`.

    dense_output : bool, default=True
        Whether to return dense output even when the input is sparse. If
        ``False``, the output is sparse if both input arrays are sparse.

        .. versionadded:: 0.20

    Returns
    -------
    Gram matrix : ndarray of shape (n_samples_X, n_samples_Y)
        The Gram matrix of the linear kernel, i.e. `X @ Y.T`.
    

## polynomial_kernel {doc}

    Compute the polynomial kernel between X and Y.

    :math:`K(X, Y) = (gamma <X, Y> + coef0)^{degree}`

    Read more in the :ref:`User Guide <polynomial_kernel>`.

    Parameters
    ----------
    X : ndarray of shape (n_samples_X, n_features)
        A feature array.

    Y : ndarray of shape (n_samples_Y, n_features), default=None
        An optional second feature array. If `None`, uses `Y=X`.

    degree : int, default=3
        Kernel degree.

    gamma : float, default=None
        Coefficient of the vector inner product. If None, defaults to 1.0 / n_features.

    coef0 : float, default=1
        Constant offset added to scaled inner product.

    Returns
    -------
    Gram matrix : ndarray of shape (n_samples_X, n_samples_Y)
        The polynomial kernel.
    

## sigmoid_kernel {doc}
Compute the sigmoid kernel between X and Y.

        K(X, Y) = tanh(gamma <X, Y> + coef0)

    Read more in the :ref:`User Guide <sigmoid_kernel>`.

    Parameters
    ----------
    X : ndarray of shape (n_samples_X, n_features)
        A feature array.

    Y : ndarray of shape (n_samples_Y, n_features), default=None
        An optional second feature array. If `None`, uses `Y=X`.

    gamma : float, default=None
        Coefficient of the vector inner product. If None, defaults to 1.0 / n_features.

    coef0 : float, default=1
        Constant offset added to scaled inner product.

    Returns
    -------
    Gram matrix : ndarray of shape (n_samples_X, n_samples_Y)
        Sigmoid kernel between two arrays.
    

## sigmoid_kernel#call:np.tanh/arg:K~1 {trail}
compute tanh in-place

## rbf_kernel {doc}
Compute the rbf (gaussian) kernel between X and Y.

        K(x, y) = exp(-gamma ||x-y||^2)

    for each pair of rows x in X and y in Y.

    Read more in the :ref:`User Guide <rbf_kernel>`.

    Parameters
    ----------
    X : ndarray of shape (n_samples_X, n_features)
        A feature array.

    Y : ndarray of shape (n_samples_Y, n_features), default=None
        An optional second feature array. If `None`, uses `Y=X`.

    gamma : float, default=None
        If None, defaults to 1.0 / n_features.

    Returns
    -------
    kernel_matrix : ndarray of shape (n_samples_X, n_samples_Y)
        The RBF kernel.
    

## rbf_kernel#call:np.exp/arg:K~1 {trail}
exponentiate K in-place

## laplacian_kernel {doc}
Compute the laplacian kernel between X and Y.

    The laplacian kernel is defined as::

        K(x, y) = exp(-gamma ||x-y||_1)

    for each pair of rows x in X and y in Y.
    Read more in the :ref:`User Guide <laplacian_kernel>`.

    .. versionadded:: 0.17

    Parameters
    ----------
    X : ndarray of shape (n_samples_X, n_features)
        A feature array.

    Y : ndarray of shape (n_samples_Y, n_features), default=None
        An optional second feature array. If `None`, uses `Y=X`.

    gamma : float, default=None
        If None, defaults to 1.0 / n_features.

    Returns
    -------
    kernel_matrix : ndarray of shape (n_samples_X, n_samples_Y)
        The kernel matrix.
    

## laplacian_kernel#call:np.exp/arg:K~1 {trail}
exponentiate K in-place

## cosine_similarity {doc}
Compute cosine similarity between samples in X and Y.

    Cosine similarity, or the cosine kernel, computes similarity as the
    normalized dot product of X and Y:

        K(X, Y) = <X, Y> / (||X||*||Y||)

    On L2-normalized data, this function is equivalent to linear_kernel.

    Read more in the :ref:`User Guide <cosine_similarity>`.

    Parameters
    ----------
    X : {ndarray, sparse matrix} of shape (n_samples_X, n_features)
        Input data.

    Y : {ndarray, sparse matrix} of shape (n_samples_Y, n_features), \
            default=None
        Input data. If ``None``, the output will be the pairwise
        similarities between all samples in ``X``.

    dense_output : bool, default=True
        Whether to return dense output even when the input is sparse. If
        ``False``, the output is sparse if both input arrays are sparse.

        .. versionadded:: 0.17
           parameter ``dense_output`` for dense output.

    Returns
    -------
    kernel matrix : ndarray of shape (n_samples_X, n_samples_Y)
        Returns the cosine similarity between samples in X and Y.
    

## cosine_similarity#param:X {post}
to avoid recursive import

## additive_chi2_kernel {doc}
Compute the additive chi-squared kernel between observations in X and Y.

    The chi-squared kernel is computed between each pair of rows in X and Y.  X
    and Y have to be non-negative. This kernel is most commonly applied to
    histograms.

    The chi-squared kernel is given by::

        k(x, y) = -Sum [(x - y)^2 / (x + y)]

    It can be interpreted as a weighted difference per entry.

    Read more in the :ref:`User Guide <chi2_kernel>`.

    Parameters
    ----------
    X : array-like of shape (n_samples_X, n_features)
        A feature array.

    Y : array-like of shape (n_samples_Y, n_features), default=None
        An optional second feature array. If `None`, uses `Y=X`.

    Returns
    -------
    kernel_matrix : ndarray of shape (n_samples_X, n_samples_Y)
        The kernel matrix.

    See Also
    --------
    chi2_kernel : The exponentiated version of the kernel, which is usually
        preferable.
    sklearn.kernel_approximation.AdditiveChi2Sampler : A Fourier approximation
        to this kernel.

    Notes
    -----
    As the negative of a distance, this kernel is only conditionally positive
    definite.

    References
    ----------
    * Zhang, J. and Marszalek, M. and Lazebnik, S. and Schmid, C.
      Local features and kernels for classification of texture and object
      categories: A comprehensive study
      International Journal of Computer Vision 2007
      https://hal.archives-ouvertes.fr/hal-00171412/document
    

## chi2_kernel {doc}
Compute the exponential chi-squared kernel between X and Y.

    The chi-squared kernel is computed between each pair of rows in X and Y.  X
    and Y have to be non-negative. This kernel is most commonly applied to
    histograms.

    The chi-squared kernel is given by::

        k(x, y) = exp(-gamma Sum [(x - y)^2 / (x + y)])

    It can be interpreted as a weighted difference per entry.

    Read more in the :ref:`User Guide <chi2_kernel>`.

    Parameters
    ----------
    X : array-like of shape (n_samples_X, n_features)
        A feature array.

    Y : ndarray of shape (n_samples_Y, n_features), default=None
        An optional second feature array. If `None`, uses `Y=X`.

    gamma : float, default=1
        Scaling parameter of the chi2 kernel.

    Returns
    -------
    kernel_matrix : ndarray of shape (n_samples_X, n_samples_Y)
        The kernel matrix.

    See Also
    --------
    additive_chi2_kernel : The additive version of this kernel.
    sklearn.kernel_approximation.AdditiveChi2Sampler : A Fourier approximation
        to the additive version of this kernel.

    References
    ----------
    * Zhang, J. and Marszalek, M. and Lazebnik, S. and Schmid, C.
      Local features and kernels for classification of texture and object
      categories: A comprehensive study
      International Journal of Computer Vision 2007
      https://hal.archives-ouvertes.fr/hal-00171412/document
    

## PAIRWISE_DISTANCE_FUNCTIONS {lead}
Helper functions - distance

## PAIRWISE_DISTANCE_FUNCTIONS#key:cityblock {lead}
If updating this dictionary, update the doc in both distance_metrics()
and also in pairwise_distances()!

## PAIRWISE_DISTANCE_FUNCTIONS#key:precomputed {trail}
HACK: precomputed is always allowed, never called

## distance_metrics {doc}
Valid metrics for pairwise_distances.

    This function simply returns the valid pairwise distance metrics.
    It exists to allow for a description of the mapping for
    each of the valid strings.

    The valid distance metrics, and the function they map to, are:

    =============== ========================================
    metric          Function
    =============== ========================================
    'cityblock'     metrics.pairwise.manhattan_distances
    'cosine'        metrics.pairwise.cosine_distances
    'euclidean'     metrics.pairwise.euclidean_distances
    'haversine'     metrics.pairwise.haversine_distances
    'l1'            metrics.pairwise.manhattan_distances
    'l2'            metrics.pairwise.euclidean_distances
    'manhattan'     metrics.pairwise.manhattan_distances
    'nan_euclidean' metrics.pairwise.nan_euclidean_distances
    =============== ========================================

    Read more in the :ref:`User Guide <metrics>`.

    Returns
    -------
    distance_metrics : dict
        Returns valid metrics for pairwise_distances.
    

## _dist_wrapper {doc}
Write in-place to a slice of a distance matrix.

## _parallel_pairwise {doc}
Break the pairwise matrix in n_jobs even slices
    and compute them in parallel.

## _parallel_pairwise#assign:fd {lead}
enforce a threading backend to prevent data communication overhead

## _parallel_pairwise#if:(X is Y or Y is None) and func is euclidean_distances/call:np.fill_diagonal {lead}
zeroing diagonal for euclidean norm.
TODO: do it also for other norms.

## _pairwise_callable {doc}
Handle the callable case for pairwise_{distances,kernels}.

## _pairwise_callable#if:X is Y/assign:out~1 {lead}
Only calculate metric for upper triangle

## _pairwise_callable#if:X is Y/assign:out~2 {lead}
Make symmetric
NB: out += out.T will produce incorrect results

## _pairwise_callable#if:X is Y/for:i in range(X.shape[0]) {lead}
Calculate diagonal
NB: nonzero diagonals are allowed for both metrics and kernels

## _pairwise_callable#if:X is Y/else/assign:out {lead}
Calculate all cells

## <module>#if:sp_base_version < parse_version("1.11")~1/assign:_VALID_METRICS {lead}
Deprecated in SciPy 1.9 and removed in SciPy 1.11

## _check_chunk_size {doc}
Checks chunk is a sequence of expected size or a tuple of same.

## _precompute_metric_params {doc}
Precompute data-derived metric parameters if not provided.

## _precompute_metric_params#if:metric == "seuclidean" and "V" not in kwds/assign:dtype {lead}
There is a bug in scipy < 1.5 that will cause a crash if
X.dtype != np.double (float64). See PR #15730

## pairwise_distances_chunked#if:metric == "precomputed"/else/assign:chunk_n_rows {lead}
We get as many rows as possible within our working_memory budget to
store len(Y) distances in each row of output.

Note:
 - this will get at least 1 row, even if 1 row of distances will
   exceed working_memory.
 - this does not account for any temporary memory usage while
   calculating distances (e.g. difference of vectors in manhattan
   distance.

## pairwise_distances_chunked#assign:params {lead}
precompute data-derived metric params

## pairwise_distances_chunked#for:sl in slices/if:sl.start == 0 and sl.stop == n_samples_X/assign:X_chunk {trail}
enable optimised paths for X is Y

## pairwise_distances_chunked#for:sl in slices/if:(X is Y or Y is None) and PAIRWISE_DISTANCE_FUNCTIONS.get( metric, None ) is euclidean_distances/assign:D_chunk.flat[sl.start :: _num_samples(X) + 1] {lead}
zeroing diagonal, taking care of aliases of "euclidean",
i.e. "l2"

## pairwise_distances {doc}
Compute the distance matrix from a vector array X and optional Y.

    This method takes either a vector array or a distance matrix, and returns
    a distance matrix. If the input is a vector array, the distances are
    computed. If the input is a distances matrix, it is returned instead.

    This method provides a safe way to take a distance matrix as input, while
    preserving compatibility with many other algorithms that take a vector
    array.

    If Y is given (default is None), then the returned matrix is the pairwise
    distance between the arrays from both X and Y.

    Valid values for metric are:

    - From scikit-learn: ['cityblock', 'cosine', 'euclidean', 'l1', 'l2',
      'manhattan']. These metrics support sparse matrix
      inputs.
      ['nan_euclidean'] but it does not yet support sparse matrices.

    - From scipy.spatial.distance: ['braycurtis', 'canberra', 'chebyshev',
      'correlation', 'dice', 'hamming', 'jaccard', 'kulsinski', 'mahalanobis',
      'minkowski', 'rogerstanimoto', 'russellrao', 'seuclidean',
      'sokalmichener', 'sokalsneath', 'sqeuclidean', 'yule']
      See the documentation for scipy.spatial.distance for details on these
      metrics. These metrics do not support sparse matrix inputs.

    .. note::
        `'kulsinski'` is deprecated from SciPy 1.9 and will be removed in SciPy 1.11.

    Note that in the case of 'cityblock', 'cosine' and 'euclidean' (which are
    valid scipy.spatial.distance metrics), the scikit-learn implementation
    will be used, which is faster and has support for sparse matrices (except
    for 'cityblock'). For a verbose description of the metrics from
    scikit-learn, see :func:`sklearn.metrics.pairwise.distance_metrics`
    function.

    Read more in the :ref:`User Guide <metrics>`.

    Parameters
    ----------
    X : ndarray of shape (n_samples_X, n_samples_X) or \
            (n_samples_X, n_features)
        Array of pairwise distances between samples, or a feature array.
        The shape of the array should be (n_samples_X, n_samples_X) if
        metric == "precomputed" and (n_samples_X, n_features) otherwise.

    Y : ndarray of shape (n_samples_Y, n_features), default=None
        An optional second feature array. Only allowed if
        metric != "precomputed".

    metric : str or callable, default='euclidean'
        The metric to use when calculating distance between instances in a
        feature array. If metric is a string, it must be one of the options
        allowed by scipy.spatial.distance.pdist for its metric parameter, or
        a metric listed in ``pairwise.PAIRWISE_DISTANCE_FUNCTIONS``.
        If metric is "precomputed", X is assumed to be a distance matrix.
        Alternatively, if metric is a callable function, it is called on each
        pair of instances (rows) and the resulting value recorded. The callable
        should take two arrays from X as input and return a value indicating
        the distance between them.

    n_jobs : int, default=None
        The number of jobs to use for the computation. This works by breaking
        down the pairwise matrix into n_jobs even slices and computing them in
        parallel.

        ``None`` means 1 unless in a :obj:`joblib.parallel_backend` context.
        ``-1`` means using all processors. See :term:`Glossary <n_jobs>`
        for more details.

    force_all_finite : bool or 'allow-nan', default=True
        Whether to raise an error on np.inf, np.nan, pd.NA in array. Ignored
        for a metric listed in ``pairwise.PAIRWISE_DISTANCE_FUNCTIONS``. The
        possibilities are:

        - True: Force all values of array to be finite.
        - False: accepts np.inf, np.nan, pd.NA in array.
        - 'allow-nan': accepts only np.nan and pd.NA values in array. Values
          cannot be infinite.

        .. versionadded:: 0.22
           ``force_all_finite`` accepts the string ``'allow-nan'``.

        .. versionchanged:: 0.23
           Accepts `pd.NA` and converts it into `np.nan`.

    **kwds : optional keyword parameters
        Any further parameters are passed directly to the distance function.
        If using a scipy.spatial.distance metric, the parameters are still
        metric dependent. See the scipy docs for usage examples.

    Returns
    -------
    D : ndarray of shape (n_samples_X, n_samples_X) or \
            (n_samples_X, n_samples_Y)
        A distance matrix D such that D_{i, j} is the distance between the
        ith and jth vectors of the given matrix X, if Y is None.
        If Y is not None, then D_{i, j} is the distance between the ith array
        from X and the jth array from Y.

    See Also
    --------
    pairwise_distances_chunked : Performs the same calculation as this
        function, but returns a generator of chunks of the distance matrix, in
        order to limit memory usage.
    paired_distances : Computes the distances between corresponding elements
        of two arrays.
    

## pairwise_distances#if:metric == "precomputed"/else/assign:params {lead}
precompute data-derived metric params

## PAIRWISE_BOOLEAN_FUNCTIONS {lead}
These distances require boolean arrays, when using scipy.spatial.distance

## <module>#if:sp_base_version < parse_version("1.11")~2/assign:PAIRWISE_BOOLEAN_FUNCTIONS {lead}
Deprecated in SciPy 1.9 and removed in SciPy 1.11

## PAIRWISE_KERNEL_FUNCTIONS {lead}
Helper functions - distance

## PAIRWISE_KERNEL_FUNCTIONS#key:additive_chi2 {lead}
If updating this dictionary, update the doc in both distance_metrics()
and also in pairwise_distances()!

## kernel_metrics {doc}
Valid metrics for pairwise_kernels.

    This function simply returns the valid pairwise distance metrics.
    It exists, however, to allow for a verbose description of the mapping for
    each of the valid strings.

    The valid distance metrics, and the function they map to, are:
      ===============   ========================================
      metric            Function
      ===============   ========================================
      'additive_chi2'   sklearn.pairwise.additive_chi2_kernel
      'chi2'            sklearn.pairwise.chi2_kernel
      'linear'          sklearn.pairwise.linear_kernel
      'poly'            sklearn.pairwise.polynomial_kernel
      'polynomial'      sklearn.pairwise.polynomial_kernel
      'rbf'             sklearn.pairwise.rbf_kernel
      'laplacian'       sklearn.pairwise.laplacian_kernel
      'sigmoid'         sklearn.pairwise.sigmoid_kernel
      'cosine'          sklearn.pairwise.cosine_similarity
      ===============   ========================================

    Read more in the :ref:`User Guide <metrics>`.

    Returns
    -------
    kernal_metrics : dict
        Returns valid metrics for pairwise_kernels.
    

## pairwise_kernels {doc}
Compute the kernel between arrays X and optional array Y.

    This method takes either a vector array or a kernel matrix, and returns
    a kernel matrix. If the input is a vector array, the kernels are
    computed. If the input is a kernel matrix, it is returned instead.

    This method provides a safe way to take a kernel matrix as input, while
    preserving compatibility with many other algorithms that take a vector
    array.

    If Y is given (default is None), then the returned matrix is the pairwise
    kernel between the arrays from both X and Y.

    Valid values for metric are:
        ['additive_chi2', 'chi2', 'linear', 'poly', 'polynomial', 'rbf',
        'laplacian', 'sigmoid', 'cosine']

    Read more in the :ref:`User Guide <metrics>`.

    Parameters
    ----------
    X : ndarray of shape (n_samples_X, n_samples_X) or (n_samples_X, n_features)
        Array of pairwise kernels between samples, or a feature array.
        The shape of the array should be (n_samples_X, n_samples_X) if
        metric == "precomputed" and (n_samples_X, n_features) otherwise.

    Y : ndarray of shape (n_samples_Y, n_features), default=None
        A second feature array only if X has shape (n_samples_X, n_features).

    metric : str or callable, default="linear"
        The metric to use when calculating kernel between instances in a
        feature array. If metric is a string, it must be one of the metrics
        in pairwise.PAIRWISE_KERNEL_FUNCTIONS.
        If metric is "precomputed", X is assumed to be a kernel matrix.
        Alternatively, if metric is a callable function, it is called on each
        pair of instances (rows) and the resulting value recorded. The callable
        should take two rows from X as input and return the corresponding
        kernel value as a single number. This means that callables from
        :mod:`sklearn.metrics.pairwise` are not allowed, as they operate on
        matrices, not single samples. Use the string identifying the kernel
        instead.

    filter_params : bool, default=False
        Whether to filter invalid parameters or not.

    n_jobs : int, default=None
        The number of jobs to use for the computation. This works by breaking
        down the pairwise matrix into n_jobs even slices and computing them in
        parallel.

        ``None`` means 1 unless in a :obj:`joblib.parallel_backend` context.
        ``-1`` means using all processors. See :term:`Glossary <n_jobs>`
        for more details.

    **kwds : optional keyword parameters
        Any further parameters are passed directly to the kernel function.

    Returns
    -------
    K : ndarray of shape (n_samples_X, n_samples_X) or (n_samples_X, n_samples_Y)
        A kernel matrix K such that K_{i, j} is the kernel between the
        ith and jth vectors of the given matrix X, if Y is None.
        If Y is not None, then K_{i, j} is the kernel between the ith array
        from X and the jth array from Y.

    Notes
    -----
    If metric is 'precomputed', Y is ignored and X is returned.
    

## pairwise_kernels#import:..gaussian_process.kernels {lead}
import GPKernel locally to prevent circular imports
