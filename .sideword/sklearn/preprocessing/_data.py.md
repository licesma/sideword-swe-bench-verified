---
style: numpy
---

## <module> {lead}
Authors: Alexandre Gramfort <alexandre.gramfort@inria.fr>
         Mathieu Blondel <mathieu@mblondel.org>
         Olivier Grisel <olivier.grisel@ensta.org>
         Andreas Mueller <amueller@ais.uni-bonn.de>
         Eric Martin <eric@ericmart.in>
         Giorgio Patrini <giorgio.patrini@anu.edu.au>
         Eric Chang <ericchang2017@u.northwestern.edu>
License: BSD 3 clause

## _is_constant_feature {doc}
Detect if a feature is indistinguishable from a constant feature.

    The detection is based on its computed variance and on the theoretical
    error bounds of the '2 pass algorithm' for variance computation.

    See "Algorithms for computing the sample variance: analysis and
    recommendations", by Chan, Golub, and LeVeque.
    

## _is_constant_feature#assign:eps {lead}
In scikit-learn, variance is always computed using float64 accumulators.

## _handle_zeros_in_scale {doc}
Set scales of near constant features to 1.

    The goal is to avoid division by very small or zero values.

    Near constant features are detected automatically by identifying
    scales close to machine precision unless they are precomputed by
    the caller and passed with the `constant_mask` kwarg.

    Typically for standard scaling, the scales are the standard
    deviation while near constant features are better detected on the
    computed variances which are closer to machine precision by
    construction.
    

## _handle_zeros_in_scale#if:np.isscalar(scale) {lead}
if we are fitting on 1D arrays, scale might be a scalar

## _handle_zeros_in_scale#if:np.isscalar(scale)/elif:isinstance(scale, np.ndarray)/if:constant_mask is None/assign:constant_mask {lead}
Detect near constant values to avoid dividing by a very small
value that could lead to surprising results and numerical
stability issues.

## _handle_zeros_in_scale#if:np.isscalar(scale)/elif:isinstance(scale, np.ndarray)/if:copy/assign:scale {lead}
New array to avoid side-effects

## scale {doc}
Standardize a dataset along any axis.

    Center to the mean and component wise scale to unit variance.

    Read more in the :ref:`User Guide <preprocessing_scaler>`.

    Parameters
    ----------
    X : {array-like, sparse matrix} of shape (n_samples, n_features)
        The data to center and scale.

    axis : int, default=0
        Axis used to compute the means and standard deviations along. If 0,
        independently standardize each feature, otherwise (if 1) standardize
        each sample.

    with_mean : bool, default=True
        If True, center the data before scaling.

    with_std : bool, default=True
        If True, scale the data to unit variance (or equivalently,
        unit standard deviation).

    copy : bool, default=True
        Set to False to perform inplace row normalization and avoid a
        copy (if the input is already a numpy array or a scipy.sparse
        CSC matrix and if axis is 1).

    Returns
    -------
    X_tr : {ndarray, sparse matrix} of shape (n_samples, n_features)
        The transformed data.

    See Also
    --------
    StandardScaler : Performs scaling to unit variance using the Transformer
        API (e.g. as part of a preprocessing
        :class:`~sklearn.pipeline.Pipeline`).

    Notes
    -----
    This implementation will refuse to center scipy.sparse matrices
    since it would make them non-sparse and would potentially crash the
    program with memory exhaustion problems.

    Instead the caller is expected to either set explicitly
    `with_mean=False` (in that case, only variance scaling will be
    performed on the features of the CSC matrix) or to call `X.toarray()`
    if he/she expects the materialized dense array to fit in memory.

    To avoid memory copy the caller should pass a CSC matrix.

    NaNs are treated as missing values: disregarded to compute the statistics,
    and maintained during the data transformation.

    We use a biased estimator for the standard deviation, equivalent to
    `numpy.std(x, ddof=0)`. Note that the choice of `ddof` is unlikely to
    affect model performance.

    For a comparison of the different scalers, transformers, and normalizers,
    see :ref:`examples/preprocessing/plot_all_scaling.py
    <sphx_glr_auto_examples_preprocessing_plot_all_scaling.py>`.

    .. warning:: Risk of data leak

        Do not use :func:`~sklearn.preprocessing.scale` unless you know
        what you are doing. A common mistake is to apply it to the entire data
        *before* splitting into training and test sets. This will bias the
        model evaluation because information would have leaked from the test
        set to the training set.
        In general, we recommend using
        :class:`~sklearn.preprocessing.StandardScaler` within a
        :ref:`Pipeline <pipeline>` in order to prevent most risks of data
        leaking: `pipe = make_pipeline(StandardScaler(), LogisticRegression())`.
    

## scale#if:sparse.issparse(X)/else/assign:Xr {lead}
Xr is a view on the original array that enables easy use of
broadcasting on the axis in which we are interested in

## scale#if:sparse.issparse(X)/else/if:with_mean~2/if:not np.allclose(mean_1, 0) {lead}
Verify that mean_1 is 'close to zero'. If X contains very
large values, mean_1 can also be very large, due to a lack of
precision of mean_. In this case, a pre-scaling of the
concerned feature is efficient, for instance by its mean or
maximum.

## scale#if:sparse.issparse(X)/else/if:with_std~2/if:with_mean/if:not np.allclose(mean_2, 0) {lead}
If mean_2 is not 'close to zero', it comes from the fact that
scale_ is very small so that mean_2 = mean_1/scale_ > 0, even
if mean_1 was close to zero. The problem is thus essentially
due to the lack of precision of mean_. A solution is then to
subtract the mean again:

## MinMaxScaler._reset {doc}
Reset internal data-dependent state of the scaler, if necessary.

        __init__ parameters are not touched.
        

## MinMaxScaler._reset#if:hasattr(self, "scale_") {lead}
Checking one attribute is enough, because they are all set together
in partial_fit

## MinMaxScaler.fit {doc}
Compute the minimum and maximum to be used for later scaling.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The data used to compute the per-feature minimum and maximum
            used for later scaling along the features axis.

        y : None
            Ignored.

        Returns
        -------
        self : object
            Fitted scaler.
        

## MinMaxScaler.fit#call:self._reset {lead}
Reset internal state before fitting

## MinMaxScaler.partial_fit {doc}
Online computation of min and max on X for later scaling.

        All of X is processed as a single batch. This is intended for cases
        when :meth:`fit` is not feasible due to very large number of
        `n_samples` or because X is read from a continuous stream.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The data used to compute the mean and standard deviation
            used for later scaling along the features axis.

        y : None
            Ignored.

        Returns
        -------
        self : object
            Fitted scaler.
        

## MinMaxScaler.transform {doc}
Scale features of X according to feature_range.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Input data that will be transformed.

        Returns
        -------
        Xt : ndarray of shape (n_samples, n_features)
            Transformed data.
        

## MinMaxScaler.inverse_transform {doc}
Undo the scaling of X according to feature_range.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Input data that will be transformed. It cannot be sparse.

        Returns
        -------
        Xt : ndarray of shape (n_samples, n_features)
            Transformed data.
        

## minmax_scale {doc}
Transform features by scaling each feature to a given range.

    This estimator scales and translates each feature individually such
    that it is in the given range on the training set, i.e. between
    zero and one.

    The transformation is given by (when ``axis=0``)::

        X_std = (X - X.min(axis=0)) / (X.max(axis=0) - X.min(axis=0))
        X_scaled = X_std * (max - min) + min

    where min, max = feature_range.

    The transformation is calculated as (when ``axis=0``)::

       X_scaled = scale * X + min - X.min(axis=0) * scale
       where scale = (max - min) / (X.max(axis=0) - X.min(axis=0))

    This transformation is often used as an alternative to zero mean,
    unit variance scaling.

    Read more in the :ref:`User Guide <preprocessing_scaler>`.

    .. versionadded:: 0.17
       *minmax_scale* function interface
       to :class:`~sklearn.preprocessing.MinMaxScaler`.

    Parameters
    ----------
    X : array-like of shape (n_samples, n_features)
        The data.

    feature_range : tuple (min, max), default=(0, 1)
        Desired range of transformed data.

    axis : int, default=0
        Axis used to scale along. If 0, independently scale each feature,
        otherwise (if 1) scale each sample.

    copy : bool, default=True
        Set to False to perform inplace scaling and avoid a copy (if the input
        is already a numpy array).

    Returns
    -------
    X_tr : ndarray of shape (n_samples, n_features)
        The transformed data.

    .. warning:: Risk of data leak

        Do not use :func:`~sklearn.preprocessing.minmax_scale` unless you know
        what you are doing. A common mistake is to apply it to the entire data
        *before* splitting into training and test sets. This will bias the
        model evaluation because information would have leaked from the test
        set to the training set.
        In general, we recommend using
        :class:`~sklearn.preprocessing.MinMaxScaler` within a
        :ref:`Pipeline <pipeline>` in order to prevent most risks of data
        leaking: `pipe = make_pipeline(MinMaxScaler(), LogisticRegression())`.

    See Also
    --------
    MinMaxScaler : Performs scaling to a given range using the Transformer
        API (e.g. as part of a preprocessing
        :class:`~sklearn.pipeline.Pipeline`).

    Notes
    -----
    For a comparison of the different scalers, transformers, and normalizers,
    see :ref:`examples/preprocessing/plot_all_scaling.py
    <sphx_glr_auto_examples_preprocessing_plot_all_scaling.py>`.
    

## minmax_scale#assign:X {lead}
Unlike the scaler object, this function allows 1d input.
If copy is required, it will be done inside the scaler object.

## StandardScaler._reset {doc}
Reset internal data-dependent state of the scaler, if necessary.

        __init__ parameters are not touched.
        

## StandardScaler._reset#if:hasattr(self, "scale_") {lead}
Checking one attribute is enough, because they are all set together
in partial_fit

## StandardScaler.fit {doc}
Compute the mean and std to be used for later scaling.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The data used to compute the mean and standard deviation
            used for later scaling along the features axis.

        y : None
            Ignored.

        sample_weight : array-like of shape (n_samples,), default=None
            Individual weights for each sample.

            .. versionadded:: 0.24
               parameter *sample_weight* support to StandardScaler.

        Returns
        -------
        self : object
            Fitted scaler.
        

## StandardScaler.fit#call:self._reset {lead}
Reset internal state before fitting

## StandardScaler.partial_fit {doc}
Online computation of mean and std on X for later scaling.

        All of X is processed as a single batch. This is intended for cases
        when :meth:`fit` is not feasible due to very large number of
        `n_samples` or because X is read from a continuous stream.

        The algorithm for incremental mean and std is given in Equation 1.5a,b
        in Chan, Tony F., Gene H. Golub, and Randall J. LeVeque. "Algorithms
        for computing the sample variance: Analysis and recommendations."
        The American Statistician 37.3 (1983): 242-247:

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The data used to compute the mean and standard deviation
            used for later scaling along the features axis.

        y : None
            Ignored.

        sample_weight : array-like of shape (n_samples,), default=None
            Individual weights for each sample.

            .. versionadded:: 0.24
               parameter *sample_weight* support to StandardScaler.

        Returns
        -------
        self : object
            Fitted scaler.
        

## StandardScaler.partial_fit#assign:dtype {lead~1}
Even in the case of `with_mean=False`, we update the mean anyway
This is needed for the incremental computation of the var
See incr_mean_variance_axis and _incremental_mean_variance_axis

## StandardScaler.partial_fit#assign:dtype {lead~2}
if n_samples_seen_ is an integer (i.e. no missing values), we need to
transform it to a NumPy array of shape (n_features,) required by
incr_mean_variance_axis and _incremental_variance_axis

## StandardScaler.partial_fit#if:sparse.issparse(X)/if:self.with_std/if:not hasattr(self, "scale_") {lead}
First pass

## StandardScaler.partial_fit#if:sparse.issparse(X)/if:self.with_std/if:not hasattr(self, "scale_")/else {lead}
Next passes

## StandardScaler.mean_ {lead}
We force the mean and variance to float64 for large arrays
See https://github.com/scikit-learn/scikit-learn/pull/12338

## StandardScaler.partial_fit#if:sparse.issparse(X)/if:self.with_std/else/assign:self.mean_ {trail}
as with_mean must be False for sparse

## StandardScaler.partial_fit#if:sparse.issparse(X)/else/if:not hasattr(self, "scale_") {lead}
First pass

## StandardScaler.partial_fit#if:np.ptp(self.n_samples_seen_) == 0 {lead}
for backward-compatibility, reduce n_samples_seen_ to an integer
if the number of samples is the same for each feature (i.e. no
missing values)

## StandardScaler.partial_fit#if:self.with_std/assign:constant_mask {lead}
Extract the list of near constant features on the raw variances,
before taking the square root.

## StandardScaler.transform {doc}
Perform standardization by centering and scaling.

        Parameters
        ----------
        X : {array-like, sparse matrix of shape (n_samples, n_features)
            The data used to scale along the features axis.
        copy : bool, default=None
            Copy the input X or not.

        Returns
        -------
        X_tr : {ndarray, sparse matrix} of shape (n_samples, n_features)
            Transformed array.
        

## StandardScaler.inverse_transform {doc}
Scale back the data to the original representation.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The data used to scale along the features axis.
        copy : bool, default=None
            Copy the input X or not.

        Returns
        -------
        X_tr : {ndarray, sparse matrix} of shape (n_samples, n_features)
            Transformed array.
        

## MaxAbsScaler._reset {doc}
Reset internal data-dependent state of the scaler, if necessary.

        __init__ parameters are not touched.
        

## MaxAbsScaler._reset#if:hasattr(self, "scale_") {lead}
Checking one attribute is enough, because they are all set together
in partial_fit

## MaxAbsScaler.fit {doc}
Compute the maximum absolute value to be used for later scaling.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The data used to compute the per-feature minimum and maximum
            used for later scaling along the features axis.

        y : None
            Ignored.

        Returns
        -------
        self : object
            Fitted scaler.
        

## MaxAbsScaler.fit#call:self._reset {lead}
Reset internal state before fitting

## MaxAbsScaler.partial_fit {doc}
Online computation of max absolute value of X for later scaling.

        All of X is processed as a single batch. This is intended for cases
        when :meth:`fit` is not feasible due to very large number of
        `n_samples` or because X is read from a continuous stream.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The data used to compute the mean and standard deviation
            used for later scaling along the features axis.

        y : None
            Ignored.

        Returns
        -------
        self : object
            Fitted scaler.
        

## MaxAbsScaler.transform {doc}
Scale the data.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The data that should be scaled.

        Returns
        -------
        X_tr : {ndarray, sparse matrix} of shape (n_samples, n_features)
            Transformed array.
        

## MaxAbsScaler.inverse_transform {doc}
Scale back the data to the original representation.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The data that should be transformed back.

        Returns
        -------
        X_tr : {ndarray, sparse matrix} of shape (n_samples, n_features)
            Transformed array.
        

## maxabs_scale {doc}
Scale each feature to the [-1, 1] range without breaking the sparsity.

    This estimator scales each feature individually such
    that the maximal absolute value of each feature in the
    training set will be 1.0.

    This scaler can also be applied to sparse CSR or CSC matrices.

    Parameters
    ----------
    X : {array-like, sparse matrix} of shape (n_samples, n_features)
        The data.

    axis : int, default=0
        Axis used to scale along. If 0, independently scale each feature,
        otherwise (if 1) scale each sample.

    copy : bool, default=True
        Set to False to perform inplace scaling and avoid a copy (if the input
        is already a numpy array).

    Returns
    -------
    X_tr : {ndarray, sparse matrix} of shape (n_samples, n_features)
        The transformed data.

    .. warning:: Risk of data leak

        Do not use :func:`~sklearn.preprocessing.maxabs_scale` unless you know
        what you are doing. A common mistake is to apply it to the entire data
        *before* splitting into training and test sets. This will bias the
        model evaluation because information would have leaked from the test
        set to the training set.
        In general, we recommend using
        :class:`~sklearn.preprocessing.MaxAbsScaler` within a
        :ref:`Pipeline <pipeline>` in order to prevent most risks of data
        leaking: `pipe = make_pipeline(MaxAbsScaler(), LogisticRegression())`.

    See Also
    --------
    MaxAbsScaler : Performs scaling to the [-1, 1] range using
        the Transformer API (e.g. as part of a preprocessing
        :class:`~sklearn.pipeline.Pipeline`).

    Notes
    -----
    NaNs are treated as missing values: disregarded to compute the statistics,
    and maintained during the data transformation.

    For a comparison of the different scalers, transformers, and normalizers,
    see :ref:`examples/preprocessing/plot_all_scaling.py
    <sphx_glr_auto_examples_preprocessing_plot_all_scaling.py>`.
    

## maxabs_scale#param:X {post}
Unlike the scaler object, this function allows 1d input.

## maxabs_scale#assign:X {lead}
If copy is required, it will be done inside the scaler object.

## RobustScaler.fit {doc}
Compute the median and quantiles to be used for scaling.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The data used to compute the median and quantiles
            used for later scaling along the features axis.

        y : Ignored
            Not used, present here for API consistency by convention.

        Returns
        -------
        self : object
            Fitted scaler.
        

## RobustScaler.fit#assign:X {lead}
at fit, convert sparse matrices to csc for optimized computation of
the quantiles

## RobustScaler.transform {doc}
Center and scale the data.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The data used to scale along the specified axis.

        Returns
        -------
        X_tr : {ndarray, sparse matrix} of shape (n_samples, n_features)
            Transformed array.
        

## RobustScaler.inverse_transform {doc}
Scale back the data to the original representation.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The rescaled data to be transformed back.

        Returns
        -------
        X_tr : {ndarray, sparse matrix} of shape (n_samples, n_features)
            Transformed array.
        

## robust_scale {doc}
Standardize a dataset along any axis.

    Center to the median and component wise scale
    according to the interquartile range.

    Read more in the :ref:`User Guide <preprocessing_scaler>`.

    Parameters
    ----------
    X : {array-like, sparse matrix} of shape (n_sample, n_features)
        The data to center and scale.

    axis : int, default=0
        Axis used to compute the medians and IQR along. If 0,
        independently scale each feature, otherwise (if 1) scale
        each sample.

    with_centering : bool, default=True
        If `True`, center the data before scaling.

    with_scaling : bool, default=True
        If `True`, scale the data to unit variance (or equivalently,
        unit standard deviation).

    quantile_range : tuple (q_min, q_max), 0.0 < q_min < q_max < 100.0,\
        default=(25.0, 75.0)
        Quantile range used to calculate `scale_`. By default this is equal to
        the IQR, i.e., `q_min` is the first quantile and `q_max` is the third
        quantile.

        .. versionadded:: 0.18

    copy : bool, default=True
        Set to `False` to perform inplace row normalization and avoid a
        copy (if the input is already a numpy array or a scipy.sparse
        CSR matrix and if axis is 1).

    unit_variance : bool, default=False
        If `True`, scale data so that normally distributed features have a
        variance of 1. In general, if the difference between the x-values of
        `q_max` and `q_min` for a standard normal distribution is greater
        than 1, the dataset will be scaled down. If less than 1, the dataset
        will be scaled up.

        .. versionadded:: 0.24

    Returns
    -------
    X_tr : {ndarray, sparse matrix} of shape (n_samples, n_features)
        The transformed data.

    See Also
    --------
    RobustScaler : Performs centering and scaling using the Transformer API
        (e.g. as part of a preprocessing :class:`~sklearn.pipeline.Pipeline`).

    Notes
    -----
    This implementation will refuse to center scipy.sparse matrices
    since it would make them non-sparse and would potentially crash the
    program with memory exhaustion problems.

    Instead the caller is expected to either set explicitly
    `with_centering=False` (in that case, only variance scaling will be
    performed on the features of the CSR matrix) or to call `X.toarray()`
    if he/she expects the materialized dense array to fit in memory.

    To avoid memory copy the caller should pass a CSR matrix.

    For a comparison of the different scalers, transformers, and normalizers,
    see :ref:`examples/preprocessing/plot_all_scaling.py
    <sphx_glr_auto_examples_preprocessing_plot_all_scaling.py>`.

    .. warning:: Risk of data leak

        Do not use :func:`~sklearn.preprocessing.robust_scale` unless you know
        what you are doing. A common mistake is to apply it to the entire data
        *before* splitting into training and test sets. This will bias the
        model evaluation because information would have leaked from the test
        set to the training set.
        In general, we recommend using
        :class:`~sklearn.preprocessing.RobustScaler` within a
        :ref:`Pipeline <pipeline>` in order to prevent most risks of data
        leaking: `pipe = make_pipeline(RobustScaler(), LogisticRegression())`.
    

## normalize {doc}
Scale input vectors individually to unit norm (vector length).

    Read more in the :ref:`User Guide <preprocessing_normalization>`.

    Parameters
    ----------
    X : {array-like, sparse matrix} of shape (n_samples, n_features)
        The data to normalize, element by element.
        scipy.sparse matrices should be in CSR format to avoid an
        un-necessary copy.

    norm : {'l1', 'l2', 'max'}, default='l2'
        The norm to use to normalize each non zero sample (or each non-zero
        feature if axis is 0).

    axis : {0, 1}, default=1
        Define axis used to normalize the data along. If 1, independently
        normalize each sample, otherwise (if 0) normalize each feature.

    copy : bool, default=True
        Set to False to perform inplace row normalization and avoid a
        copy (if the input is already a numpy array or a scipy.sparse
        CSR matrix and if axis is 1).

    return_norm : bool, default=False
        Whether to return the computed norms.

    Returns
    -------
    X : {ndarray, sparse matrix} of shape (n_samples, n_features)
        Normalized input X.

    norms : ndarray of shape (n_samples, ) if axis=1 else (n_features, )
        An array of norms along given axis for X.
        When X is sparse, a NotImplementedError will be raised
        for norm 'l1' or 'l2'.

    See Also
    --------
    Normalizer : Performs normalization using the Transformer API
        (e.g. as part of a preprocessing :class:`~sklearn.pipeline.Pipeline`).

    Notes
    -----
    For a comparison of the different scalers, transformers, and normalizers,
    see :ref:`examples/preprocessing/plot_all_scaling.py
    <sphx_glr_auto_examples_preprocessing_plot_all_scaling.py>`.
    

## Normalizer.fit {doc}
Only validates estimator's parameters.

        This method allows to: (i) validate the estimator's parameters and
        (ii) be consistent with the scikit-learn transformer API.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The data to estimate the normalization parameters.

        y : Ignored
            Not used, present here for API consistency by convention.

        Returns
        -------
        self : object
            Fitted transformer.
        

## Normalizer.transform {doc}
Scale each non zero row of X to unit norm.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The data to normalize, row by row. scipy.sparse matrices should be
            in CSR format to avoid an un-necessary copy.

        copy : bool, default=None
            Copy the input X or not.

        Returns
        -------
        X_tr : {ndarray, sparse matrix} of shape (n_samples, n_features)
            Transformed array.
        

## binarize {doc}
Boolean thresholding of array-like or scipy.sparse matrix.

    Read more in the :ref:`User Guide <preprocessing_binarization>`.

    Parameters
    ----------
    X : {array-like, sparse matrix} of shape (n_samples, n_features)
        The data to binarize, element by element.
        scipy.sparse matrices should be in CSR or CSC format to avoid an
        un-necessary copy.

    threshold : float, default=0.0
        Feature values below or equal to this are replaced by 0, above it by 1.
        Threshold may not be less than 0 for operations on sparse matrices.

    copy : bool, default=True
        Set to False to perform inplace binarization and avoid a copy
        (if the input is already a numpy array or a scipy.sparse CSR / CSC
        matrix and if axis is 1).

    Returns
    -------
    X_tr : {ndarray, sparse matrix} of shape (n_samples, n_features)
        The transformed data.

    See Also
    --------
    Binarizer : Performs binarization using the Transformer API
        (e.g. as part of a preprocessing :class:`~sklearn.pipeline.Pipeline`).
    

## Binarizer.fit {doc}
Only validates estimator's parameters.

        This method allows to: (i) validate the estimator's parameters and
        (ii) be consistent with the scikit-learn transformer API.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The data.

        y : None
            Ignored.

        Returns
        -------
        self : object
            Fitted transformer.
        

## Binarizer.transform {doc}
Binarize each element of X.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The data to binarize, element by element.
            scipy.sparse matrices should be in CSR format to avoid an
            un-necessary copy.

        copy : bool
            Copy the input X or not.

        Returns
        -------
        X_tr : {ndarray, sparse matrix} of shape (n_samples, n_features)
            Transformed array.
        

## Binarizer.transform#assign:X {lead}
TODO: This should be refactored because binarize also calls
check_array

## KernelCenterer.__init__#pass {lead}
Needed for backported inspect.signature compatibility with PyPy

## KernelCenterer.fit {doc}
Fit KernelCenterer.

        Parameters
        ----------
        K : ndarray of shape (n_samples, n_samples)
            Kernel matrix.

        y : None
            Ignored.

        Returns
        -------
        self : object
            Returns the instance itself.
        

## KernelCenterer.transform {doc}
Center kernel matrix.

        Parameters
        ----------
        K : ndarray of shape (n_samples1, n_samples2)
            Kernel matrix.

        copy : bool, default=True
            Set to False to perform inplace computation.

        Returns
        -------
        K_new : ndarray of shape (n_samples1, n_samples2)
            Returns the instance itself.
        

## KernelCenterer._n_features_out {doc}
Number of transformed output features.

## KernelCenterer._n_features_out#return {lead}
Used by ClassNamePrefixFeaturesOutMixin. This model preserves the
number of input features but this is not a one-to-one mapping in the
usual sense. Hence the choice not to use OneToOneFeatureMixin to
implement get_feature_names_out for this class.

## add_dummy_feature#if:sparse.issparse(X)/if:sparse.isspmatrix_coo(X)/assign:col~1 {lead}
Shift columns to the right.

## add_dummy_feature#if:sparse.issparse(X)/if:sparse.isspmatrix_coo(X)/assign:col~2 {lead}
Column indices of dummy feature are 0 everywhere.

## add_dummy_feature#if:sparse.issparse(X)/if:sparse.isspmatrix_coo(X)/assign:row {lead}
Row indices of dummy feature are 0, ..., n_samples-1.

## add_dummy_feature#if:sparse.issparse(X)/if:sparse.isspmatrix_coo(X)/assign:data {lead}
Prepend the dummy feature n_samples times.

## add_dummy_feature#if:sparse.issparse(X)/if:sparse.isspmatrix_coo(X)/elif:sparse.isspmatrix_csc(X)/assign:indptr~1 {lead}
Shift index pointers since we need to add n_samples elements.

## add_dummy_feature#if:sparse.issparse(X)/if:sparse.isspmatrix_coo(X)/elif:sparse.isspmatrix_csc(X)/assign:indptr~2 {lead}
indptr[0] must be 0.

## add_dummy_feature#if:sparse.issparse(X)/if:sparse.isspmatrix_coo(X)/elif:sparse.isspmatrix_csc(X)/assign:indices {lead}
Row indices of dummy feature are 0, ..., n_samples-1.

## add_dummy_feature#if:sparse.issparse(X)/if:sparse.isspmatrix_coo(X)/elif:sparse.isspmatrix_csc(X)/assign:data {lead}
Prepend the dummy feature n_samples times.

## QuantileTransformer._dense_fit {doc}
Compute percentiles for dense matrices.

        Parameters
        ----------
        X : ndarray of shape (n_samples, n_features)
            The data used to scale along the features axis.
        

## QuantileTransformer._dense_fit#assign:self.quantiles_~3 {lead}
Due to floating-point precision error in `np.nanpercentile`,
make sure that quantiles are monotonically increasing.
Upstream issue in numpy:
https://github.com/numpy/numpy/issues/14685

## QuantileTransformer._sparse_fit {doc}
Compute percentiles for sparse matrices.

        Parameters
        ----------
        X : sparse matrix of shape (n_samples, n_features)
            The data used to scale along the features axis. The sparse matrix
            needs to be nonnegative. If a sparse matrix is provided,
            it will be converted into a sparse ``csc_matrix``.
        

## QuantileTransformer._sparse_fit#for:feature_idx in range(n_features)/if:not column_data.size/call:self.quantiles_.append {lead}
if no nnz, an error will be raised for computing the
quantiles. Force the quantiles to be zeros.

## QuantileTransformer._sparse_fit#assign:self.quantiles_~3 {lead}
due to floating-point precision error in `np.nanpercentile`,
make sure the quantiles are monotonically increasing
Upstream issue in numpy:
https://github.com/numpy/numpy/issues/14685

## QuantileTransformer.fit {doc}
Compute the quantiles used for transforming.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The data used to scale along the features axis. If a sparse
            matrix is provided, it will be converted into a sparse
            ``csc_matrix``. Additionally, the sparse matrix needs to be
            nonnegative if `ignore_implicit_zeros` is False.

        y : None
            Ignored.

        Returns
        -------
        self : object
           Fitted transformer.
        

## QuantileTransformer.references_ {lead}
Create the quantiles of reference

## QuantileTransformer._transform_col {doc}
Private function to transform a single feature.

## QuantileTransformer._transform_col#if:not inverse~1/else/with:np.errstate(invalid="ignore") {lead}
for inverse transform, match a uniform distribution

## QuantileTransformer._transform_col#if:not inverse~1/else/with:np.errstate(invalid="ignore") {trail}
hide NaN comparison warnings

## QuantileTransformer._transform_col#if:not inverse~1/else/with:np.errstate(invalid="ignore")/if:output_distribution == "normal" {post}
else output distribution is already a uniform distribution

## QuantileTransformer._transform_col#with:np.errstate(invalid="ignore") {lead}
find index for lower and higher bounds

## QuantileTransformer._transform_col#with:np.errstate(invalid="ignore") {trail}
hide NaN comparison warnings

## QuantileTransformer._transform_col#if:not inverse~2/assign:X_col[isfinite_mask] {lead}
Interpolate in one direction and in the other and take the
mean. This is in case of repeated values in the features
and hence repeated quantiles

If we don't do this, only one extreme of the duplicated is
used (the upper when we do ascending, and the
lower for descending). We take the mean of these two

## QuantileTransformer._transform_col#if:not inverse~3 {lead}
for forward transform, match the output distribution

## QuantileTransformer._transform_col#if:not inverse~3/with:np.errstate(invalid="ignore") {trail}
hide NaN comparison warnings

## QuantileTransformer._transform_col#if:not inverse~3/with:np.errstate(invalid="ignore")/if:output_distribution == "normal"/assign:clip_min {lead}
find the value to clip the data to avoid mapping to
infinity. Clip such that the inverse transform will be
consistent

## QuantileTransformer._transform_col#if:not inverse~3/with:np.errstate(invalid="ignore")/if:output_distribution == "normal" {post}
else output distribution is uniform and the ppf is the
identity function so we let X_col unchanged

## QuantileTransformer._check_inputs {doc}
Check inputs before fit and transform.

## QuantileTransformer._check_inputs#with:np.errstate(invalid="ignore") {lead}
we only accept positive sparse matrix when ignore_implicit_zeros is
false and that we call fit or transform.

## QuantileTransformer._check_inputs#with:np.errstate(invalid="ignore") {trail}
hide NaN comparison warnings

## QuantileTransformer._transform {doc}
Forward and inverse transform.

        Parameters
        ----------
        X : ndarray of shape (n_samples, n_features)
            The data used to scale along the features axis.

        inverse : bool, default=False
            If False, apply forward transform. If True, apply
            inverse transform.

        Returns
        -------
        X : ndarray of shape (n_samples, n_features)
            Projected data.
        

## QuantileTransformer.transform {doc}
Feature-wise transformation of the data.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The data used to scale along the features axis. If a sparse
            matrix is provided, it will be converted into a sparse
            ``csc_matrix``. Additionally, the sparse matrix needs to be
            nonnegative if `ignore_implicit_zeros` is False.

        Returns
        -------
        Xt : {ndarray, sparse matrix} of shape (n_samples, n_features)
            The projected data.
        

## QuantileTransformer.inverse_transform {doc}
Back-projection to the original space.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The data used to scale along the features axis. If a sparse
            matrix is provided, it will be converted into a sparse
            ``csc_matrix``. Additionally, the sparse matrix needs to be
            nonnegative if `ignore_implicit_zeros` is False.

        Returns
        -------
        Xt : {ndarray, sparse matrix} of (n_samples, n_features)
            The projected data.
        

## PowerTransformer.fit {doc}
Estimate the optimal parameter lambda for each feature.

        The optimal lambda parameter for minimizing skewness is estimated on
        each feature independently using maximum likelihood.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The data used to estimate the optimal transformation parameters.

        y : None
            Ignored.

        Returns
        -------
        self : object
            Fitted transformer.
        

## PowerTransformer.fit_transform {doc}
Fit `PowerTransformer` to `X`, then transform `X`.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The data used to estimate the optimal transformation parameters
            and to be transformed using a power transformation.

        y : Ignored
            Not used, present for API consistency by convention.

        Returns
        -------
        X_new : ndarray of shape (n_samples, n_features)
            Transformed data.
        

## PowerTransformer._fit#if:not self.copy and not force_transform {trail}
if call from fit()

## PowerTransformer._fit#if:not self.copy and not force_transform/assign:X {trail}
force copy so that fit does not change X inplace

## PowerTransformer._fit#with:np.errstate(invalid="ignore") {trail}
hide NaN warnings

## PowerTransformer._fit#if:self.standardize or force_transform/for:i, lmbda in enumerate(self.lambdas_)/with:np.errstate(invalid="ignore") {trail}
hide NaN warnings

## PowerTransformer.transform {doc}
Apply the power transform to each feature using the fitted lambdas.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The data to be transformed using a power transformation.

        Returns
        -------
        X_trans : ndarray of shape (n_samples, n_features)
            The transformed data.
        

## PowerTransformer.transform#for:i, lmbda in enumerate(self.lambdas_)/with:np.errstate(invalid="ignore") {trail}
hide NaN warnings

## PowerTransformer.inverse_transform {doc}
Apply the inverse power transformation using the fitted lambdas.

        The inverse of the Box-Cox transformation is given by::

            if lambda_ == 0:
                X = exp(X_trans)
            else:
                X = (X_trans * lambda_ + 1) ** (1 / lambda_)

        The inverse of the Yeo-Johnson transformation is given by::

            if X >= 0 and lambda_ == 0:
                X = exp(X_trans) - 1
            elif X >= 0 and lambda_ != 0:
                X = (X_trans * lambda_ + 1) ** (1 / lambda_) - 1
            elif X < 0 and lambda_ != 2:
                X = 1 - (-(2 - lambda_) * X_trans + 1) ** (1 / (2 - lambda_))
            elif X < 0 and lambda_ == 2:
                X = 1 - exp(-X_trans)

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The transformed data.

        Returns
        -------
        X : ndarray of shape (n_samples, n_features)
            The original data.
        

## PowerTransformer.inverse_transform#for:i, lmbda in enumerate(self.lambdas_)/with:np.errstate(invalid="ignore") {trail}
hide NaN warnings

## PowerTransformer._box_cox_inverse_tranform {doc}
Return inverse-transformed input x following Box-Cox inverse
        transform with parameter lambda.
        

## PowerTransformer._yeo_johnson_inverse_transform {doc}
Return inverse-transformed input x following Yeo-Johnson inverse
        transform with parameter lambda.
        

## PowerTransformer._yeo_johnson_inverse_transform#if:abs(lmbda) < np.spacing(1.0) {lead}
when x >= 0

## PowerTransformer._yeo_johnson_inverse_transform#if:abs(lmbda) < np.spacing(1.0)/else {trail}
lmbda != 0

## PowerTransformer._yeo_johnson_inverse_transform#if:abs(lmbda - 2) > np.spacing(1.0) {lead}
when x < 0

## PowerTransformer._yeo_johnson_inverse_transform#if:abs(lmbda - 2) > np.spacing(1.0)/else {trail}
lmbda == 2

## PowerTransformer._yeo_johnson_transform {doc}
Return transformed input x following Yeo-Johnson transform with
        parameter lambda.
        

## PowerTransformer._yeo_johnson_transform#assign:pos {trail}
binary mask

## PowerTransformer._yeo_johnson_transform#if:abs(lmbda) < np.spacing(1.0) {lead}
when x >= 0

## PowerTransformer._yeo_johnson_transform#if:abs(lmbda) < np.spacing(1.0)/else {trail}
lmbda != 0

## PowerTransformer._yeo_johnson_transform#if:abs(lmbda - 2) > np.spacing(1.0) {lead}
when x < 0

## PowerTransformer._yeo_johnson_transform#if:abs(lmbda - 2) > np.spacing(1.0)/else {trail}
lmbda == 2

## PowerTransformer._box_cox_optimize {doc}
Find and return optimal lambda parameter of the Box-Cox transform by
        MLE, for observed data x.

        We here use scipy builtins which uses the brent optimizer.
        

## PowerTransformer._box_cox_optimize#assign:_, lmbda {lead}
the computation of lambda is influenced by NaNs so we need to
get rid of them

## PowerTransformer._yeo_johnson_optimize {doc}
Find and return optimal lambda parameter of the Yeo-Johnson
        transform by MLE, for observed data x.

        Like for Box-Cox, MLE is done via the brent optimizer.
        

## PowerTransformer._yeo_johnson_optimize._neg_log_likelihood {doc}
Return the negative log likelihood of the observed data x as a
            function of lambda.

## PowerTransformer._yeo_johnson_optimize._neg_log_likelihood#if:x_trans_var < x_tiny {lead}
Reject transformed data that would raise a RuntimeWarning in np.log

## PowerTransformer._yeo_johnson_optimize#assign:x {lead}
the computation of lambda is influenced by NaNs so we need to
get rid of them

## PowerTransformer._yeo_johnson_optimize#return {lead}
choosing bracket -2, 2 like for boxcox

## PowerTransformer._check_input {doc}
Validate the input before fit and transform.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)

        in_fit : bool
            Whether or not `_check_input` is called from `fit` or other
            methods, e.g. `predict`, `transform`, etc.

        check_positive : bool, default=False
            If True, check that all data is positive and non-zero (only if
            ``self.method=='box-cox'``).

        check_shape : bool, default=False
            If True, check that n_features matches the length of self.lambdas_
        
