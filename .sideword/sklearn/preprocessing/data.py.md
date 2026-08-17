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

## _handle_zeros_in_scale {doc}
 Makes sure that whenever scale is zero, we handle it correctly.

    This happens in most scalers when we have constant features.

## _handle_zeros_in_scale#if:np.isscalar(scale) {lead}
if we are fitting on 1D arrays, scale might be a scalar

## _handle_zeros_in_scale#if:np.isscalar(scale)/elif:isinstance(scale, np.ndarray)/if:copy/assign:scale {lead}
New array to avoid side-effects

## scale {doc}
Standardize a dataset along any axis

    Center to the mean and component wise scale to unit variance.

    Read more in the :ref:`User Guide <preprocessing_scaler>`.

    Parameters
    ----------
    X : {array-like, sparse matrix}
        The data to center and scale.

    axis : int (0 by default)
        axis used to compute the means and standard deviations along. If 0,
        independently standardize each feature, otherwise (if 1) standardize
        each sample.

    with_mean : boolean, True by default
        If True, center the data before scaling.

    with_std : boolean, True by default
        If True, scale the data to unit variance (or equivalently,
        unit standard deviation).

    copy : boolean, optional, default True
        set to False to perform inplace row normalization and avoid a
        copy (if the input is already a numpy array or a scipy.sparse
        CSC matrix and if axis is 1).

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

    For a comparison of the different scalers, transformers, and normalizers,
    see :ref:`examples/preprocessing/plot_all_scaling.py
    <sphx_glr_auto_examples_preprocessing_plot_all_scaling.py>`.

    See also
    --------
    StandardScaler: Performs scaling to unit variance using the``Transformer`` API
        (e.g. as part of a preprocessing :class:`sklearn.pipeline.Pipeline`).

    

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
        

## MinMaxScaler._reset#if:hasattr(self, 'scale_') {lead}
Checking one attribute is enough, becase they are all set together
in partial_fit

## MinMaxScaler.fit {doc}
Compute the minimum and maximum to be used for later scaling.

        Parameters
        ----------
        X : array-like, shape [n_samples, n_features]
            The data used to compute the per-feature minimum and maximum
            used for later scaling along the features axis.
        

## MinMaxScaler.fit#call:self._reset {lead}
Reset internal state before fitting

## MinMaxScaler.partial_fit {doc}
Online computation of min and max on X for later scaling.
        All of X is processed as a single batch. This is intended for cases
        when `fit` is not feasible due to very large number of `n_samples`
        or because X is read from a continuous stream.

        Parameters
        ----------
        X : array-like, shape [n_samples, n_features]
            The data used to compute the mean and standard deviation
            used for later scaling along the features axis.

        y
            Ignored
        

## MinMaxScaler.partial_fit#if:not hasattr(self, 'n_samples_seen_') {lead}
First pass

## MinMaxScaler.partial_fit#if:not hasattr(self, 'n_samples_seen_')/else {lead}
Next steps

## MinMaxScaler.transform {doc}
Scaling features of X according to feature_range.

        Parameters
        ----------
        X : array-like, shape [n_samples, n_features]
            Input data that will be transformed.
        

## MinMaxScaler.inverse_transform {doc}
Undo the scaling of X according to feature_range.

        Parameters
        ----------
        X : array-like, shape [n_samples, n_features]
            Input data that will be transformed. It cannot be sparse.
        

## minmax_scale {doc}
Transforms features by scaling each feature to a given range.

    This estimator scales and translates each feature individually such
    that it is in the given range on the training set, i.e. between
    zero and one.

    The transformation is given by::

        X_std = (X - X.min(axis=0)) / (X.max(axis=0) - X.min(axis=0))
        X_scaled = X_std * (max - min) + min

    where min, max = feature_range.

    This transformation is often used as an alternative to zero mean,
    unit variance scaling.

    Read more in the :ref:`User Guide <preprocessing_scaler>`.

    .. versionadded:: 0.17
       *minmax_scale* function interface
       to :class:`sklearn.preprocessing.MinMaxScaler`.

    Parameters
    ----------
    X : array-like, shape (n_samples, n_features)
        The data.

    feature_range : tuple (min, max), default=(0, 1)
        Desired range of transformed data.

    axis : int (0 by default)
        axis used to scale along. If 0, independently scale each feature,
        otherwise (if 1) scale each sample.

    copy : boolean, optional, default is True
        Set to False to perform inplace scaling and avoid a copy (if the input
        is already a numpy array).

    See also
    --------
    MinMaxScaler: Performs scaling to a given range using the``Transformer`` API
        (e.g. as part of a preprocessing :class:`sklearn.pipeline.Pipeline`).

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
        

## StandardScaler._reset#if:hasattr(self, 'scale_') {lead}
Checking one attribute is enough, becase they are all set together
in partial_fit

## StandardScaler.fit {doc}
Compute the mean and std to be used for later scaling.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape [n_samples, n_features]
            The data used to compute the mean and standard deviation
            used for later scaling along the features axis.

        y
            Ignored
        

## StandardScaler.fit#call:self._reset {lead}
Reset internal state before fitting

## StandardScaler.partial_fit {doc}
Online computation of mean and std on X for later scaling.
        All of X is processed as a single batch. This is intended for cases
        when `fit` is not feasible due to very large number of `n_samples`
        or because X is read from a continuous stream.

        The algorithm for incremental mean and std is given in Equation 1.5a,b
        in Chan, Tony F., Gene H. Golub, and Randall J. LeVeque. "Algorithms
        for computing the sample variance: Analysis and recommendations."
        The American Statistician 37.3 (1983): 242-247:

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape [n_samples, n_features]
            The data used to compute the mean and standard deviation
            used for later scaling along the features axis.

        y
            Ignored
        

## StandardScaler.partial_fit#if:sparse.issparse(X) {lead}
Even in the case of `with_mean=False`, we update the mean anyway
This is needed for the incremental computation of the var
See incr_mean_variance_axis and _incremental_mean_variance_axis

## StandardScaler.partial_fit#if:sparse.issparse(X)/if:self.with_std/if:not hasattr(self, 'n_samples_seen_') {lead}
First pass

## StandardScaler.partial_fit#if:sparse.issparse(X)/if:self.with_std/if:not hasattr(self, 'n_samples_seen_')/else {lead}
Next passes

## StandardScaler.partial_fit#if:sparse.issparse(X)/else/if:not hasattr(self, 'n_samples_seen_') {lead}
First pass

## StandardScaler.transform {doc}
Perform standardization by centering and scaling

        Parameters
        ----------
        X : array-like, shape [n_samples, n_features]
            The data used to scale along the features axis.
        y : (ignored)
            .. deprecated:: 0.19
               This parameter will be removed in 0.21.
        copy : bool, optional (default: None)
            Copy the input X or not.
        

## StandardScaler.inverse_transform {doc}
Scale back the data to the original representation

        Parameters
        ----------
        X : array-like, shape [n_samples, n_features]
            The data used to scale along the features axis.
        copy : bool, optional (default: None)
            Copy the input X or not.

        Returns
        -------
        X_tr : array-like, shape [n_samples, n_features]
            Transformed array.
        

## MaxAbsScaler {doc}
Scale each feature by its maximum absolute value.

    This estimator scales and translates each feature individually such
    that the maximal absolute value of each feature in the
    training set will be 1.0. It does not shift/center the data, and
    thus does not destroy any sparsity.

    This scaler can also be applied to sparse CSR or CSC matrices.

    .. versionadded:: 0.17

    Parameters
    ----------
    copy : boolean, optional, default is True
        Set to False to perform inplace scaling and avoid a copy (if the input
        is already a numpy array).

    Attributes
    ----------
    scale_ : ndarray, shape (n_features,)
        Per feature relative scaling of the data.

        .. versionadded:: 0.17
           *scale_* attribute.

    max_abs_ : ndarray, shape (n_features,)
        Per feature maximum absolute value.

    n_samples_seen_ : int
        The number of samples processed by the estimator. Will be reset on
        new calls to fit, but increments across ``partial_fit`` calls.

    See also
    --------
    maxabs_scale: Equivalent function without the estimator API.

    Notes
    -----
    For a comparison of the different scalers, transformers, and normalizers,
    see :ref:`examples/preprocessing/plot_all_scaling.py
    <sphx_glr_auto_examples_preprocessing_plot_all_scaling.py>`.
    

## MaxAbsScaler._reset {doc}
Reset internal data-dependent state of the scaler, if necessary.

        __init__ parameters are not touched.
        

## MaxAbsScaler._reset#if:hasattr(self, 'scale_') {lead}
Checking one attribute is enough, becase they are all set together
in partial_fit

## MaxAbsScaler.fit {doc}
Compute the maximum absolute value to be used for later scaling.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape [n_samples, n_features]
            The data used to compute the per-feature minimum and maximum
            used for later scaling along the features axis.
        

## MaxAbsScaler.fit#call:self._reset {lead}
Reset internal state before fitting

## MaxAbsScaler.partial_fit {doc}
Online computation of max absolute value of X for later scaling.
        All of X is processed as a single batch. This is intended for cases
        when `fit` is not feasible due to very large number of `n_samples`
        or because X is read from a continuous stream.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape [n_samples, n_features]
            The data used to compute the mean and standard deviation
            used for later scaling along the features axis.

        y
            Ignored
        

## MaxAbsScaler.partial_fit#if:not hasattr(self, 'n_samples_seen_') {lead}
First pass

## MaxAbsScaler.partial_fit#if:not hasattr(self, 'n_samples_seen_')/else {lead}
Next passes

## MaxAbsScaler.transform {doc}
Scale the data

        Parameters
        ----------
        X : {array-like, sparse matrix}
            The data that should be scaled.
        

## MaxAbsScaler.inverse_transform {doc}
Scale back the data to the original representation

        Parameters
        ----------
        X : {array-like, sparse matrix}
            The data that should be transformed back.
        

## maxabs_scale {doc}
Scale each feature to the [-1, 1] range without breaking the sparsity.

    This estimator scales each feature individually such
    that the maximal absolute value of each feature in the
    training set will be 1.0.

    This scaler can also be applied to sparse CSR or CSC matrices.

    Parameters
    ----------
    X : array-like, shape (n_samples, n_features)
        The data.

    axis : int (0 by default)
        axis used to scale along. If 0, independently scale each feature,
        otherwise (if 1) scale each sample.

    copy : boolean, optional, default is True
        Set to False to perform inplace scaling and avoid a copy (if the input
        is already a numpy array).

    See also
    --------
    MaxAbsScaler: Performs scaling to the [-1, 1] range using the``Transformer`` API
        (e.g. as part of a preprocessing :class:`sklearn.pipeline.Pipeline`).

    Notes
    -----
    For a comparison of the different scalers, transformers, and normalizers,
    see :ref:`examples/preprocessing/plot_all_scaling.py
    <sphx_glr_auto_examples_preprocessing_plot_all_scaling.py>`.
    

## maxabs_scale#param:X {post}
Unlike the scaler object, this function allows 1d input.

## maxabs_scale#assign:X {lead}
If copy is required, it will be done inside the scaler object.

## RobustScaler {doc}
Scale features using statistics that are robust to outliers.

    This Scaler removes the median and scales the data according to
    the quantile range (defaults to IQR: Interquartile Range).
    The IQR is the range between the 1st quartile (25th quantile)
    and the 3rd quartile (75th quantile).

    Centering and scaling happen independently on each feature (or each
    sample, depending on the ``axis`` argument) by computing the relevant
    statistics on the samples in the training set. Median and  interquartile
    range are then stored to be used on later data using the ``transform``
    method.

    Standardization of a dataset is a common requirement for many
    machine learning estimators. Typically this is done by removing the mean
    and scaling to unit variance. However, outliers can often influence the
    sample mean / variance in a negative way. In such cases, the median and
    the interquartile range often give better results.

    .. versionadded:: 0.17

    Read more in the :ref:`User Guide <preprocessing_scaler>`.

    Parameters
    ----------
    with_centering : boolean, True by default
        If True, center the data before scaling.
        This will cause ``transform`` to raise an exception when attempted on
        sparse matrices, because centering them entails building a dense
        matrix which in common use cases is likely to be too large to fit in
        memory.

    with_scaling : boolean, True by default
        If True, scale the data to interquartile range.

    quantile_range : tuple (q_min, q_max), 0.0 < q_min < q_max < 100.0
        Default: (25.0, 75.0) = (1st quantile, 3rd quantile) = IQR
        Quantile range used to calculate ``scale_``.

        .. versionadded:: 0.18

    copy : boolean, optional, default is True
        If False, try to avoid a copy and do inplace scaling instead.
        This is not guaranteed to always work inplace; e.g. if the data is
        not a NumPy array or scipy.sparse CSR matrix, a copy may still be
        returned.

    Attributes
    ----------
    center_ : array of floats
        The median value for each feature in the training set.

    scale_ : array of floats
        The (scaled) interquartile range for each feature in the training set.

        .. versionadded:: 0.17
           *scale_* attribute.

    See also
    --------
    robust_scale: Equivalent function without the estimator API.

    :class:`sklearn.decomposition.PCA`
        Further removes the linear correlation across features with
        'whiten=True'.

    Notes
    -----
    For a comparison of the different scalers, transformers, and normalizers,
    see :ref:`examples/preprocessing/plot_all_scaling.py
    <sphx_glr_auto_examples_preprocessing_plot_all_scaling.py>`.

    https://en.wikipedia.org/wiki/Median
    https://en.wikipedia.org/wiki/Interquartile_range
    

## RobustScaler._check_array {doc}
Makes sure centering is not enabled for sparse matrices.

## RobustScaler.fit {doc}
Compute the median and quantiles to be used for scaling.

        Parameters
        ----------
        X : array-like, shape [n_samples, n_features]
            The data used to compute the median and quantiles
            used for later scaling along the features axis.
        

## RobustScaler.transform {doc}
Center and scale the data.

        Can be called on sparse input, provided that ``RobustScaler`` has been
        fitted to dense input and ``with_centering=False``.

        Parameters
        ----------
        X : {array-like, sparse matrix}
            The data used to scale along the specified axis.
        

## RobustScaler.inverse_transform {doc}
Scale back the data to the original representation

        Parameters
        ----------
        X : array-like
            The data used to scale along the specified axis.
        

## robust_scale {doc}
Standardize a dataset along any axis

    Center to the median and component wise scale
    according to the interquartile range.

    Read more in the :ref:`User Guide <preprocessing_scaler>`.

    Parameters
    ----------
    X : array-like
        The data to center and scale.

    axis : int (0 by default)
        axis used to compute the medians and IQR along. If 0,
        independently scale each feature, otherwise (if 1) scale
        each sample.

    with_centering : boolean, True by default
        If True, center the data before scaling.

    with_scaling : boolean, True by default
        If True, scale the data to unit variance (or equivalently,
        unit standard deviation).

    quantile_range : tuple (q_min, q_max), 0.0 < q_min < q_max < 100.0
        Default: (25.0, 75.0) = (1st quantile, 3rd quantile) = IQR
        Quantile range used to calculate ``scale_``.

        .. versionadded:: 0.18

    copy : boolean, optional, default is True
        set to False to perform inplace row normalization and avoid a
        copy (if the input is already a numpy array or a scipy.sparse
        CSR matrix and if axis is 1).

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

    See also
    --------
    RobustScaler: Performs centering and scaling using the ``Transformer`` API
        (e.g. as part of a preprocessing :class:`sklearn.pipeline.Pipeline`).
    

## PolynomialFeatures.get_feature_names {doc}

        Return feature names for output features

        Parameters
        ----------
        input_features : list of string, length n_features, optional
            String names for input features if available. By default,
            "x0", "x1", ... "xn_features" is used.

        Returns
        -------
        output_feature_names : list of string, length n_output_features

        

## PolynomialFeatures.fit {doc}

        Compute number of output features.


        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            The data.

        Returns
        -------
        self : instance
        

## PolynomialFeatures.transform {doc}
Transform data to polynomial features

        Parameters
        ----------
        X : array-like or sparse matrix, shape [n_samples, n_features]
            The data to transform, row by row.
            Sparse input should preferably be in CSC format.

        Returns
        -------
        XP : np.ndarray or CSC sparse matrix, shape [n_samples, NP]
            The matrix of features, where NP is the number of polynomial
            features generated from the combination of inputs.
        

## normalize {doc}
Scale input vectors individually to unit norm (vector length).

    Read more in the :ref:`User Guide <preprocessing_normalization>`.

    Parameters
    ----------
    X : {array-like, sparse matrix}, shape [n_samples, n_features]
        The data to normalize, element by element.
        scipy.sparse matrices should be in CSR format to avoid an
        un-necessary copy.

    norm : 'l1', 'l2', or 'max', optional ('l2' by default)
        The norm to use to normalize each non zero sample (or each non-zero
        feature if axis is 0).

    axis : 0 or 1, optional (1 by default)
        axis used to normalize the data along. If 1, independently normalize
        each sample, otherwise (if 0) normalize each feature.

    copy : boolean, optional, default True
        set to False to perform inplace row normalization and avoid a
        copy (if the input is already a numpy array or a scipy.sparse
        CSR matrix and if axis is 1).

    return_norm : boolean, default False
        whether to return the computed norms

    Returns
    -------
    X : {array-like, sparse matrix}, shape [n_samples, n_features]
        Normalized input X.

    norms : array, shape [n_samples] if axis=1 else [n_features]
        An array of norms along given axis for X.
        When X is sparse, a NotImplementedError will be raised
        for norm 'l1' or 'l2'.

    See also
    --------
    Normalizer: Performs normalization using the ``Transformer`` API
        (e.g. as part of a preprocessing :class:`sklearn.pipeline.Pipeline`).

    Notes
    -----
    For a comparison of the different scalers, transformers, and normalizers,
    see :ref:`examples/preprocessing/plot_all_scaling.py
    <sphx_glr_auto_examples_preprocessing_plot_all_scaling.py>`.

    

## Normalizer {doc}
Normalize samples individually to unit norm.

    Each sample (i.e. each row of the data matrix) with at least one
    non zero component is rescaled independently of other samples so
    that its norm (l1 or l2) equals one.

    This transformer is able to work both with dense numpy arrays and
    scipy.sparse matrix (use CSR format if you want to avoid the burden of
    a copy / conversion).

    Scaling inputs to unit norms is a common operation for text
    classification or clustering for instance. For instance the dot
    product of two l2-normalized TF-IDF vectors is the cosine similarity
    of the vectors and is the base similarity metric for the Vector
    Space Model commonly used by the Information Retrieval community.

    Read more in the :ref:`User Guide <preprocessing_normalization>`.

    Parameters
    ----------
    norm : 'l1', 'l2', or 'max', optional ('l2' by default)
        The norm to use to normalize each non zero sample.

    copy : boolean, optional, default True
        set to False to perform inplace row normalization and avoid a
        copy (if the input is already a numpy array or a scipy.sparse
        CSR matrix).

    Notes
    -----
    This estimator is stateless (besides constructor parameters), the
    fit method does nothing but is useful when used in a pipeline.

    For a comparison of the different scalers, transformers, and normalizers,
    see :ref:`examples/preprocessing/plot_all_scaling.py
    <sphx_glr_auto_examples_preprocessing_plot_all_scaling.py>`.


    See also
    --------
    normalize: Equivalent function without the estimator API.
    

## Normalizer.fit {doc}
Do nothing and return the estimator unchanged

        This method is just there to implement the usual API and hence
        work in pipelines.

        Parameters
        ----------
        X : array-like
        

## Normalizer.transform {doc}
Scale each non zero row of X to unit norm

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape [n_samples, n_features]
            The data to normalize, row by row. scipy.sparse matrices should be
            in CSR format to avoid an un-necessary copy.
        y : (ignored)
            .. deprecated:: 0.19
               This parameter will be removed in 0.21.
        copy : bool, optional (default: None)
            Copy the input X or not.
        

## binarize {doc}
Boolean thresholding of array-like or scipy.sparse matrix

    Read more in the :ref:`User Guide <preprocessing_binarization>`.

    Parameters
    ----------
    X : {array-like, sparse matrix}, shape [n_samples, n_features]
        The data to binarize, element by element.
        scipy.sparse matrices should be in CSR or CSC format to avoid an
        un-necessary copy.

    threshold : float, optional (0.0 by default)
        Feature values below or equal to this are replaced by 0, above it by 1.
        Threshold may not be less than 0 for operations on sparse matrices.

    copy : boolean, optional, default True
        set to False to perform inplace binarization and avoid a copy
        (if the input is already a numpy array or a scipy.sparse CSR / CSC
        matrix and if axis is 1).

    See also
    --------
    Binarizer: Performs binarization using the ``Transformer`` API
        (e.g. as part of a preprocessing :class:`sklearn.pipeline.Pipeline`).
    

## Binarizer {doc}
Binarize data (set feature values to 0 or 1) according to a threshold

    Values greater than the threshold map to 1, while values less than
    or equal to the threshold map to 0. With the default threshold of 0,
    only positive values map to 1.

    Binarization is a common operation on text count data where the
    analyst can decide to only consider the presence or absence of a
    feature rather than a quantified number of occurrences for instance.

    It can also be used as a pre-processing step for estimators that
    consider boolean random variables (e.g. modelled using the Bernoulli
    distribution in a Bayesian setting).

    Read more in the :ref:`User Guide <preprocessing_binarization>`.

    Parameters
    ----------
    threshold : float, optional (0.0 by default)
        Feature values below or equal to this are replaced by 0, above it by 1.
        Threshold may not be less than 0 for operations on sparse matrices.

    copy : boolean, optional, default True
        set to False to perform inplace binarization and avoid a copy (if
        the input is already a numpy array or a scipy.sparse CSR matrix).

    Notes
    -----
    If the input is a sparse matrix, only the non-zero values are subject
    to update by the Binarizer class.

    This estimator is stateless (besides constructor parameters), the
    fit method does nothing but is useful when used in a pipeline.

    See also
    --------
    binarize: Equivalent function without the estimator API.
    

## Binarizer.fit {doc}
Do nothing and return the estimator unchanged

        This method is just there to implement the usual API and hence
        work in pipelines.

        Parameters
        ----------
        X : array-like
        

## Binarizer.transform {doc}
Binarize each element of X

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape [n_samples, n_features]
            The data to binarize, element by element.
            scipy.sparse matrices should be in CSR format to avoid an
            un-necessary copy.
        y : (ignored)
            .. deprecated:: 0.19
               This parameter will be removed in 0.21.
        copy : bool
            Copy the input X or not.
        

## KernelCenterer {doc}
Center a kernel matrix

    Let K(x, z) be a kernel defined by phi(x)^T phi(z), where phi is a
    function mapping x to a Hilbert space. KernelCenterer centers (i.e.,
    normalize to have zero mean) the data without explicitly computing phi(x).
    It is equivalent to centering phi(x) with
    sklearn.preprocessing.StandardScaler(with_std=False).

    Read more in the :ref:`User Guide <kernel_centering>`.
    

## KernelCenterer.fit {doc}
Fit KernelCenterer

        Parameters
        ----------
        K : numpy array of shape [n_samples, n_samples]
            Kernel matrix.

        Returns
        -------
        self : returns an instance of self.
        

## KernelCenterer.transform {doc}
Center kernel matrix.

        Parameters
        ----------
        K : numpy array of shape [n_samples1, n_samples2]
            Kernel matrix.
        y : (ignored)
            .. deprecated:: 0.19
               This parameter will be removed in 0.21.
        copy : boolean, optional, default True
            Set to False to perform inplace computation.

        Returns
        -------
        K_new : numpy array of shape [n_samples1, n_samples2]
        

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

## _transform_selected {doc}
Apply a transform function to portion of selected features

    Parameters
    ----------
    X : {array-like, sparse matrix}, shape [n_samples, n_features]
        Dense array or sparse matrix.

    transform : callable
        A callable transform(X) -> X_transformed

    copy : boolean, optional
        Copy X even if it could be avoided.

    selected: "all" or array of indices or mask
        Specify which features to apply the transform to.

    Returns
    -------
    X : array or sparse matrix, shape=(n_samples, n_features_new)
    

## _transform_selected#if:n_selected == 0/return {lead}
No features selected.

## _transform_selected#if:n_selected == 0/elif:n_selected == n_features/return {lead}
All features selected.

## OneHotEncoder.fit {doc}
Fit OneHotEncoder to X.

        Parameters
        ----------
        X : array-like, shape [n_samples, n_feature]
            Input array of type int.

        Returns
        -------
        self
        

## OneHotEncoder._fit_transform {doc}
Assumes X contains only categorical features.

## OneHotEncoder.fit_transform {doc}
Fit OneHotEncoder to X, then transform X.

        Equivalent to self.fit(X).transform(X), but more convenient and more
        efficient. See fit for the parameters, transform for the return value.

        Parameters
        ----------
        X : array-like, shape [n_samples, n_feature]
            Input array of type int.
        

## OneHotEncoder._transform {doc}
Assumes X contains only categorical features.

## OneHotEncoder._transform#assign:mask {lead}
We use only those categorical features of X that are known using fit.
i.e lesser than n_values_ using mask.
This means, if self.handle_unknown is "ignore", the row_indices and
col_indices corresponding to the unknown categorical feature are
ignored.

## OneHotEncoder.transform {doc}
Transform X using one-hot encoding.

        Parameters
        ----------
        X : array-like, shape [n_samples, n_features]
            Input array of type int.

        Returns
        -------
        X_out : sparse matrix if sparse=True else a 2-d array, dtype=int
            Transformed input.
        

## QuantileTransformer._dense_fit {doc}
Compute percentiles for dense matrices.

        Parameters
        ----------
        X : ndarray, shape (n_samples, n_features)
            The data used to scale along the features axis.
        

## QuantileTransformer._dense_fit#assign:references {lead}
for compatibility issue with numpy<=1.8.X, references
need to be a list scaled between 0 and 100

## QuantileTransformer._sparse_fit {doc}
Compute percentiles for sparse matrices.

        Parameters
        ----------
        X : sparse matrix CSC, shape (n_samples, n_features)
            The data used to scale along the features axis. The sparse matrix
            needs to be nonnegative.
        

## QuantileTransformer._sparse_fit#assign:references {lead}
for compatibility issue with numpy<=1.8.X, references
need to be a list scaled between 0 and 100

## QuantileTransformer._sparse_fit#for:feature_idx in range(n_features)/if:not column_data.size/call:self.quantiles_.append {lead}
if no nnz, an error will be raised for computing the
quantiles. Force the quantiles to be zeros.

## QuantileTransformer.fit {doc}
Compute the quantiles used for transforming.

        Parameters
        ----------
        X : ndarray or sparse matrix, shape (n_samples, n_features)
            The data used to scale along the features axis. If a sparse
            matrix is provided, it will be converted into a sparse
            ``csc_matrix``. Additionally, the sparse matrix needs to be
            nonnegative if `ignore_implicit_zeros` is False.

        Returns
        -------
        self : object
        

## QuantileTransformer.references_ {lead}
Create the quantiles of reference

## QuantileTransformer._transform_col {doc}
Private function to transform a single feature

## QuantileTransformer._transform_col#if:not inverse~1 {lead}
older version of scipy do not handle tuple as fill_value
clipping the value before transform solve the issue

## QuantileTransformer._transform_col#if:not inverse~1/else/assign:X_col {lead}
 for inverse transform, match a uniform PDF

## QuantileTransformer._transform_col#assign:lower_bounds_idx {lead}
find index for lower and higher bounds

## QuantileTransformer._transform_col#if:not inverse~2/assign:X_col {lead}
Interpolate in one direction and in the other and take the
mean. This is in case of repeated values in the features
and hence repeated quantiles

If we don't do this, only one extreme of the duplicated is
used (the upper when we do assending, and the
lower for descending). We take the mean of these two

## QuantileTransformer._transform_col#if:not inverse~3 {lead}
for forward transform, match the output PDF

## QuantileTransformer._transform_col#if:not inverse~3/assign:clip_min {lead}
find the value to clip the data to avoid mapping to
infinity. Clip such that the inverse transform will be
consistent

## QuantileTransformer._check_inputs {doc}
Check inputs before fit and transform

## QuantileTransformer._check_inputs#if:not accept_sparse_negative and not self.ignore_implicit_zeros and (sparse.issparse(X) and np.any(X.data < 0)) {lead}
we only accept positive sparse matrix when ignore_implicit_zeros is
false and that we call fit or transform.

## QuantileTransformer._check_inputs#if:self.output_distribution not in ('normal', 'uniform') {lead}
check the output PDF

## QuantileTransformer._check_is_fitted {doc}
Check the inputs before transforming

## QuantileTransformer._check_is_fitted#if:X.shape[1] != self.quantiles_.shape[1] {lead}
check that the dimension of X are adequate with the fitted data

## QuantileTransformer._transform {doc}
Forward and inverse transform.

        Parameters
        ----------
        X : ndarray, shape (n_samples, n_features)
            The data used to scale along the features axis.

        inverse : bool, optional (default=False)
            If False, apply forward transform. If True, apply
            inverse transform.

        Returns
        -------
        X : ndarray, shape (n_samples, n_features)
            Projected data
        

## QuantileTransformer.transform {doc}
Feature-wise transformation of the data.

        Parameters
        ----------
        X : ndarray or sparse matrix, shape (n_samples, n_features)
            The data used to scale along the features axis. If a sparse
            matrix is provided, it will be converted into a sparse
            ``csc_matrix``. Additionally, the sparse matrix needs to be
            nonnegative if `ignore_implicit_zeros` is False.

        Returns
        -------
        Xt : ndarray or sparse matrix, shape (n_samples, n_features)
            The projected data.
        

## QuantileTransformer.inverse_transform {doc}
Back-projection to the original space.

        Parameters
        ----------
        X : ndarray or sparse matrix, shape (n_samples, n_features)
            The data used to scale along the features axis. If a sparse
            matrix is provided, it will be converted into a sparse
            ``csc_matrix``. Additionally, the sparse matrix needs to be
            nonnegative if `ignore_implicit_zeros` is False.

        Returns
        -------
        Xt : ndarray or sparse matrix, shape (n_samples, n_features)
            The projected data.
        

## PowerTransformer.fit {doc}
Estimate the optimal parameter for each feature.

        The optimal parameter for minimizing skewness is estimated
        on each feature independently. If the method is Box-Cox,
        the lambdas are estimated using maximum likelihood.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            The data used to estimate the optimal transformation parameters.

        y : Ignored

        Returns
        -------
        self : object
        

## PowerTransformer.transform {doc}
Apply the power transform to each feature using the fitted lambdas.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            The data to be transformed using a power transformation.
        

## PowerTransformer.inverse_transform {doc}
Apply the inverse power transformation using the fitted lambdas.

        The inverse of the Box-Cox transformation is given by::

            if lambda == 0:
                X = exp(X_trans)
            else:
                X = (X_trans * lambda + 1) ** (1 / lambda)

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            The transformed data.
        

## PowerTransformer._check_input {doc}
Validate the input before fit and transform.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)

        check_positive : bool
            If True, check that all data is postive and non-zero.

        check_shape : bool
            If True, check that n_features matches the length of self.lambdas_

        check_method : bool
            If True, check that the transformation method is valid.
        

## CategoricalEncoder.fit {doc}
Fit the CategoricalEncoder to X.

        Parameters
        ----------
        X : array-like, shape [n_samples, n_features]
            The data to determine the categories of each feature.

        Returns
        -------
        self

        

## CategoricalEncoder.transform {doc}
Transform X using specified encoding scheme.

        Parameters
        ----------
        X : array-like, shape [n_samples, n_features]
            The data to encode.

        Returns
        -------
        X_out : sparse matrix or a 2-d array
            Transformed input.

        

## CategoricalEncoder.transform#for:i in range(n_features)/if:not np.all(valid_mask)/if:self.handle_unknown == 'error'/else/assign:X_mask[:, i] {lead}
Set the problematic rows to an acceptable value and
continue `The rows are marked `X_mask` and will be
removed later.

## CategoricalEncoder.inverse_transform {doc}
Convert back the data to the original representation.

        In case unknown categories are encountered (all zero's in the
        one-hot encoding), ``None`` is used to represent this category.

        Parameters
        ----------
        X : array-like or sparse matrix, shape [n_samples, n_encoded_features]
            The transformed data.

        Returns
        -------
        X_tr : array-like, shape [n_samples, n_features]
            Inverse transformed array.

        

## CategoricalEncoder.inverse_transform#assign:msg {lead}
validate shape of passed X

## CategoricalEncoder.inverse_transform#assign:dt {lead}
create resulting array of appropriate dtype

## CategoricalEncoder.inverse_transform#if:self.encoding == 'ordinal'/else {trail}
encoding == 'onehot' / 'onehot-dense'

## CategoricalEncoder.inverse_transform#if:self.encoding == 'ordinal'/else/for:i in range(n_features)/assign:labels {lead}
for sparse X argmax returns 2D matrix, ensure 1D array

## CategoricalEncoder.inverse_transform#if:self.encoding == 'ordinal'/else/for:i in range(n_features)/if:self.handle_unknown == 'ignore'/assign:unknown {lead}
ignored unknown categories: we have a row of all zero's

## CategoricalEncoder.inverse_transform#if:self.encoding == 'ordinal'/else/if:found_unknown {lead}
if ignored are found: potentially need to upcast result to
insert None values
