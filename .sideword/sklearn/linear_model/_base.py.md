---
style: numpy
---

## <module> {doc}

Generalized Linear Models.


## <module>#import:abc {lead}
Author: Alexandre Gramfort <alexandre.gramfort@inria.fr>
Fabian Pedregosa <fabian.pedregosa@inria.fr>
Olivier Grisel <olivier.grisel@ensta.org>
        Vincent Michel <vincent.michel@inria.fr>
        Peter Prettenhofer <peter.prettenhofer@gmail.com>
        Mathieu Blondel <mathieu@mblondel.org>
        Lars Buitinck
        Maryan Morel <maryan.morel@polytechnique.edu>
        Giorgio Patrini <giorgio.patrini@anu.edu.au>
        Maria Telenczuk <https://github.com/maikia>
License: BSD 3 clause

## SPARSE_INTERCEPT_DECAY {lead}
TODO: bayesian_ridge_regression and bayesian_regression_ard
should be squashed into its respective objects.

## SPARSE_INTERCEPT_DECAY {post}
For sparse data intercept updates are scaled by this decay factor to avoid
intercept oscillation.

## _deprecate_normalize {lead}
TODO(1.4): remove
parameter 'normalize' should be removed from linear models

## _deprecate_normalize {doc}
Normalize is to be deprecated from linear models and a use of
    a pipeline with a StandardScaler is to be recommended instead.
    Here the appropriate message is selected to be displayed to the user
    depending on the default normalize value (as it varies between the linear
    models and normalize value selected by the user).

    Parameters
    ----------
    normalize : bool,
        normalize value passed by the user

    estimator_name : str
        name of the linear estimator which calls this function.
        The name will be used for writing the deprecation warnings

    Returns
    -------
    normalize : bool,
        normalize value which should further be used by the estimator at this
        stage of the depreciation process

    Notes
    -----
    This function should be completely removed in 1.4.
    

## make_dataset {doc}
Create ``Dataset`` abstraction for sparse and dense inputs.

    This also returns the ``intercept_decay`` which is different
    for sparse datasets.

    Parameters
    ----------
    X : array-like, shape (n_samples, n_features)
        Training data

    y : array-like, shape (n_samples, )
        Target values.

    sample_weight : numpy array of shape (n_samples,)
        The weight of each sample

    random_state : int, RandomState instance or None (default)
        Determines random number generation for dataset random sampling. It is not
        used for dataset shuffling.
        Pass an int for reproducible output across multiple function calls.
        See :term:`Glossary <random_state>`.

    Returns
    -------
    dataset
        The ``Dataset`` abstraction
    intercept_decay
        The intercept decay
    

## make_dataset#assign:seed {lead}
seed should never be 0 in SequentialDataset64

## _preprocess_data {doc}
Center and scale data.

    Centers data to have mean zero along axis 0. If fit_intercept=False or if
    the X is a sparse matrix, no centering is done, but normalization can still
    be applied. The function returns the statistics necessary to reconstruct
    the input data, which are X_offset, y_offset, X_scale, such that the output

        X = (X - X_offset) / X_scale

    X_scale is the L2 norm of X - X_offset. If sample_weight is not None,
    then the weighted mean of X and y is zero, and not the mean itself. If
    fit_intercept=True, the mean, eventually weighted, is returned, independently
    of whether X was centered (option used for optimization with sparse data in
    coordinate_descend).

    This is here because nearly all linear models will want their data to be
    centered. This function also systematically makes y consistent with X.dtype

    Returns
    -------
    X_out : {ndarray, sparse matrix} of shape (n_samples, n_features)
        If copy=True a copy of the input X is triggered, otherwise operations are
        inplace.
        If input X is dense, then X_out is centered.
        If normalize is True, then X_out is rescaled (dense and sparse case)
    y_out : {ndarray, sparse matrix} of shape (n_samples,) or (n_samples, n_targets)
        Centered version of y. Likely performed inplace on input y.
    X_offset : ndarray of shape (n_features,)
        The mean per column of input X.
    y_offset : float or ndarray of shape (n_features,)
    X_scale : ndarray of shape (n_features,)
        The standard deviation per column of input X.
    

## _preprocess_data#if:fit_intercept/if:normalize/assign:constant_mask {lead}
Detect constant features on the computed variance, before taking
the np.sqrt. Otherwise constant features cannot be detected with
sample weights.

## _rescale_data {lead}
TODO: _rescale_data should be factored into _preprocess_data.
Currently, the fact that sag implements its own way to deal with
sample_weight makes the refactoring tricky.

## _rescale_data {doc}
Rescale data sample-wise by square root of sample_weight.

    For many linear models, this enables easy support for sample_weight because

        (y - X w)' S (y - X w)

    with S = diag(sample_weight) becomes

        ||y_rescaled - X_rescaled w||_2^2

    when setting

        y_rescaled = sqrt(S) y
        X_rescaled = sqrt(S) X

    Returns
    -------
    X_rescaled : {array-like, sparse matrix}

    y_rescaled : {array-like, sparse matrix}
    

## LinearModel {doc}
Base class for Linear Models

## LinearModel.fit {doc}
Fit model.

## LinearModel.predict {doc}

        Predict using the linear model.

        Parameters
        ----------
        X : array-like or sparse matrix, shape (n_samples, n_features)
            Samples.

        Returns
        -------
        C : array, shape (n_samples,)
            Returns predicted values.
        

## LinearModel._set_intercept {doc}
Set the intercept_

## LinearModel.coef_ {lead}
We always want coef_.dtype=X.dtype. For instance, X.dtype can differ from
coef_.dtype if warm_start=True.

## LinearClassifierMixin {lead}
XXX Should this derive from LinearModel? It should be a mixin, not an ABC.
Maybe the n_features checking can be moved to LinearModel.

## LinearClassifierMixin {doc}
Mixin for linear classifiers.

    Handles prediction for sparse and dense X.
    

## LinearClassifierMixin.decision_function {doc}

        Predict confidence scores for samples.

        The confidence score for a sample is proportional to the signed
        distance of that sample to the hyperplane.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The data matrix for which we want to get the confidence scores.

        Returns
        -------
        scores : ndarray of shape (n_samples,) or (n_samples, n_classes)
            Confidence scores per `(n_samples, n_classes)` combination. In the
            binary case, confidence score for `self.classes_[1]` where >0 means
            this class would be predicted.
        

## LinearClassifierMixin.predict {doc}

        Predict class labels for samples in X.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The data matrix for which we want to get the predictions.

        Returns
        -------
        y_pred : ndarray of shape (n_samples,)
            Vector containing the class labels for each sample.
        

## LinearClassifierMixin._predict_proba_lr {doc}
Probability estimation for OvR logistic regression.

        Positive class probabilities are computed as
        1. / (1. + np.exp(-self.decision_function(X)));
        multiclass is handled by normalizing that over all classes.
        

## LinearClassifierMixin._predict_proba_lr#if:prob.ndim == 1/else/assign:prob {lead}
OvR normalization, like LibLinear's predict_probability

## SparseCoefMixin {doc}
Mixin for converting coef_ to and from CSR format.

    L1-regularizing estimators should inherit this.
    

## SparseCoefMixin.densify {doc}

        Convert coefficient matrix to dense array format.

        Converts the ``coef_`` member (back) to a numpy.ndarray. This is the
        default format of ``coef_`` and is required for fitting, so calling
        this method is only required on models that have previously been
        sparsified; otherwise, it is a no-op.

        Returns
        -------
        self
            Fitted estimator.
        

## SparseCoefMixin.sparsify {doc}

        Convert coefficient matrix to sparse format.

        Converts the ``coef_`` member to a scipy.sparse matrix, which for
        L1-regularized models can be much more memory- and storage-efficient
        than the usual numpy.ndarray representation.

        The ``intercept_`` member is not converted.

        Returns
        -------
        self
            Fitted estimator.

        Notes
        -----
        For non-sparse models, i.e. when there are not many zeros in ``coef_``,
        this may actually *increase* memory usage, so use this method with
        care. A rule of thumb is that the number of zero elements, which can
        be computed with ``(coef_ == 0).sum()``, must be more than 50% for this
        to provide significant benefits.

        After calling this method, further fitting with the partial_fit
        method (if any) will not work until you call densify.
        

## LinearRegression.fit {doc}

        Fit linear model.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training data.

        y : array-like of shape (n_samples,) or (n_samples, n_targets)
            Target values. Will be cast to X's dtype if necessary.

        sample_weight : array-like of shape (n_samples,), default=None
            Individual weights for each sample.

            .. versionadded:: 0.17
               parameter *sample_weight* support to LinearRegression.

        Returns
        -------
        self : object
            Fitted Estimator.
        

## LinearRegression.fit#assign:X, y, sample_weight_sqrt {lead}
Sample weight can be implemented via a simple rescaling.

## LinearRegression.fit#if:self.positive/if:y.ndim < 2/else/assign:outs {lead}
scipy.optimize.nnls cannot handle y with shape (M, K)

## LinearRegression.fit#if:self.positive/elif:sp.issparse(X)/if:y.ndim < 2/else/assign:outs {lead}
sparse_lstsq cannot handle y with shape (M, K)

## _check_precomputed_gram_matrix {doc}
Computes a single element of the gram matrix and compares it to
    the corresponding element of the user supplied gram matrix.

    If the values do not match a ValueError will be thrown.

    Parameters
    ----------
    X : ndarray of shape (n_samples, n_features)
        Data array.

    precompute : array-like of shape (n_features, n_features)
        User-supplied gram matrix.

    X_offset : ndarray of shape (n_features,)
        Array of feature means used to center design matrix.

    X_scale : ndarray of shape (n_features,)
        Array of feature scale factors used to normalize design matrix.

    rtol : float, default=None
        Relative tolerance; see numpy.allclose
        If None, it is set to 1e-4 for arrays of dtype numpy.float32 and 1e-7
        otherwise.

    atol : float, default=1e-5
        absolute tolerance; see :func`numpy.allclose`. Note that the default
        here is more tolerant than the default for
        :func:`numpy.testing.assert_allclose`, where `atol=0`.

    Raises
    ------
    ValueError
        Raised when the provided Gram matrix is not consistent.
    

## _pre_fit {doc}
Function used at beginning of fit in linear models with L1 or L0 penalty.

    This function applies _preprocess_data and additionally computes the gram matrix
    `precompute` as needed as well as `Xy`.
    

## _pre_fit#if:sparse.isspmatrix(X)/assign:precompute {lead}
copy is not needed here as X is not modified inplace when X is sparse

## _pre_fit#if:sparse.isspmatrix(X)/else/assign:X, y, X_offset, y_offset, X_scale {lead}
copy was done in fit if necessary

## _pre_fit#if:sparse.isspmatrix(X)/else/if:sample_weight is not None {lead}
Rescale only in dense case. Sparse cd solver directly deals with
sample_weight.

## _pre_fit#if:sparse.isspmatrix(X)/else/if:sample_weight is not None/assign:X, y, _ {lead}
This triggers copies anyway.

## _pre_fit#if:hasattr(precompute, "__array__") {lead}
FIXME: 'normalize' to be removed in 1.4

## _pre_fit#if:hasattr(precompute, "__array__")/if:fit_intercept and not np.allclose(X_offset, np.zeros(n_features)) or normalize and not np.allclose(X_scale, np.ones(n_features))/assign:precompute {lead}
recompute Gram

## _pre_fit#if:hasattr(precompute, "__array__")/if:fit_intercept and not np.allclose(X_offset, np.zeros(n_features)) or normalize and not np.allclose(X_scale, np.ones(n_features))/elif:check_input/call:_check_precomputed_gram_matrix {lead}
If we're going to use the user's precomputed gram matrix, we
do a quick check to make sure its not totally bogus.

## _pre_fit#if:isinstance(precompute, str) and precompute == "auto" {lead}
precompute if n_samples > n_features

## _pre_fit#if:precompute is True/assign:precompute {lead}
make sure that the 'precompute' array is contiguous.

## _pre_fit#if:not hasattr(precompute, "__array__")/assign:Xy {trail}
cannot use Xy if precompute is not Gram

## _pre_fit#if:hasattr(precompute, "__array__") and Xy is None/if:y.ndim == 1/assign:Xy {lead}
Xy is 1d, make sure it is contiguous.

## _pre_fit#if:hasattr(precompute, "__array__") and Xy is None/if:y.ndim == 1/else/assign:n_targets {lead}
Make sure that Xy is always F contiguous even if X or y are not
contiguous: the goal is to make it fast to extract the data for a
specific target.
