---
style: numpy
---

## <module> {doc}

Generalized Linear models.


## <module>#import:__future__ {lead}
Author: Alexandre Gramfort <alexandre.gramfort@inria.fr>
Fabian Pedregosa <fabian.pedregosa@inria.fr>
Olivier Grisel <olivier.grisel@ensta.org>
        Vincent Michel <vincent.michel@inria.fr>
        Peter Prettenhofer <peter.prettenhofer@gmail.com>
        Mathieu Blondel <mathieu@mblondel.org>
        Lars Buitinck
        Maryan Morel <maryan.morel@polytechnique.edu>
        Giorgio Patrini <giorgio.patrini@anu.edu.au>
License: BSD 3 clause

## SPARSE_INTERCEPT_DECAY {lead}
TODO: bayesian_ridge_regression and bayesian_regression_ard
should be squashed into its respective objects.

## SPARSE_INTERCEPT_DECAY {post}
For sparse data intercept updates are scaled by this decay factor to avoid
intercept oscillation.

## make_dataset {doc}
Create ``Dataset`` abstraction for sparse and dense inputs.

    This also returns the ``intercept_decay`` which is different
    for sparse datasets.
    

## make_dataset#assign:seed {lead}
seed should never be 0 in SequentialDataset

## sparse_center_data {doc}

    Compute information needed to center data to have mean zero along
    axis 0. Be aware that X will not be centered since it would break
    the sparsity, but will be normalized if asked so.
    

## sparse_center_data#if:fit_intercept/if:sp.isspmatrix(X) and X.getformat() == 'csr' {lead}
we might require not to change the csr matrix sometimes
store a copy if normalize is True.
Change dtype to float64 since mean_variance_axis accepts
it that way.

## sparse_center_data#if:fit_intercept/if:normalize/assign:X_var {lead}
transform variance to std in-place

## center_data {doc}

    Centers data to have mean zero along axis 0. This is here because
    nearly all linear models will want their data to be centered.
    If sample_weight is not None, then the weighted mean of X and y
    is zero, and not the mean itself
    

## center_data#if:fit_intercept/if:sp.issparse(X)/else/if:normalize {lead}
XXX: currently scaled to variance=n_samples

## _preprocess_data {doc}

    Centers data to have mean zero along axis 0. If fit_intercept=False or if
    the X is a sparse matrix, no centering is done, but normalization can still
    be applied. The function returns the statistics necessary to reconstruct
    the input data, which are X_offset, y_offset, X_scale, such that the output

        X = (X - X_offset) / X_scale

    X_scale is the L2 norm of X - X_offset. If sample_weight is not None,
    then the weighted mean of X and y is zero, and not the mean itself. If
    return_mean=True, the mean, eventually weighted, is returned, independently
    of whether X was centered (option used for optimization with sparse data in
    coordinate_descend).

    This is here because nearly all linear models will want their data to be
    centered. This function also systematically makes y consistent with X.dtype
    

## _preprocess_data#if:fit_intercept/if:sp.issparse(X)/if:normalize/assign:X_var {lead~1}
TODO: f_normalize could be used here as well but the function
inplace_csr_row_normalize_l2 must be changed such that it
can return also the norms computed internally

## _preprocess_data#if:fit_intercept/if:sp.issparse(X)/if:normalize/assign:X_var {lead~2}
transform variance to norm in-place

## _rescale_data {lead}
TODO: _rescale_data should be factored into _preprocess_data.
Currently, the fact that sag implements its own way to deal with
sample_weight makes the refactoring tricky.

## _rescale_data {doc}
Rescale data so as to support sample_weight

## LinearModel {doc}
Base class for Linear Models

## LinearModel.fit {doc}
Fit model.

## LinearModel.predict {doc}
Predict using the linear model

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape = (n_samples, n_features)
            Samples.

        Returns
        -------
        C : array, shape = (n_samples,)
            Returns predicted values.
        

## LinearModel._set_intercept {doc}
Set the intercept_
        

## LinearClassifierMixin {lead}
XXX Should this derive from LinearModel? It should be a mixin, not an ABC.
Maybe the n_features checking can be moved to LinearModel.

## LinearClassifierMixin {doc}
Mixin for linear classifiers.

    Handles prediction for sparse and dense X.
    

## LinearClassifierMixin.decision_function {doc}
Predict confidence scores for samples.

        The confidence score for a sample is the signed distance of that
        sample to the hyperplane.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape = (n_samples, n_features)
            Samples.

        Returns
        -------
        array, shape=(n_samples,) if n_classes == 2 else (n_samples, n_classes)
            Confidence scores per (sample, class) combination. In the binary
            case, confidence score for self.classes_[1] where >0 means this
            class would be predicted.
        

## LinearClassifierMixin.predict {doc}
Predict class labels for samples in X.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape = [n_samples, n_features]
            Samples.

        Returns
        -------
        C : array, shape = [n_samples]
            Predicted class label per sample.
        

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
        self : estimator
        

## SparseCoefMixin.sparsify {doc}
Convert coefficient matrix to sparse format.

        Converts the ``coef_`` member to a scipy.sparse matrix, which for
        L1-regularized models can be much more memory- and storage-efficient
        than the usual numpy.ndarray representation.

        The ``intercept_`` member is not converted.

        Notes
        -----
        For non-sparse models, i.e. when there are not many zeros in ``coef_``,
        this may actually *increase* memory usage, so use this method with
        care. A rule of thumb is that the number of zero elements, which can
        be computed with ``(coef_ == 0).sum()``, must be more than 50% for this
        to provide significant benefits.

        After calling this method, further fitting with the partial_fit
        method (if any) will not work until you call densify.

        Returns
        -------
        self : estimator
        

## LinearRegression {doc}

    Ordinary least squares Linear Regression.

    Parameters
    ----------
    fit_intercept : boolean, optional, default True
        whether to calculate the intercept for this model. If set
        to False, no intercept will be used in calculations
        (e.g. data is expected to be already centered).

    normalize : boolean, optional, default False
        This parameter is ignored when ``fit_intercept`` is set to False.
        If True, the regressors X will be normalized before regression by
        subtracting the mean and dividing by the l2-norm.
        If you wish to standardize, please use
        :class:`sklearn.preprocessing.StandardScaler` before calling ``fit`` on
        an estimator with ``normalize=False``.

    copy_X : boolean, optional, default True
        If True, X will be copied; else, it may be overwritten.

    n_jobs : int, optional, default 1
        The number of jobs to use for the computation.
        If -1 all CPUs are used. This will only provide speedup for
        n_targets > 1 and sufficient large problems.

    Attributes
    ----------
    coef_ : array, shape (n_features, ) or (n_targets, n_features)
        Estimated coefficients for the linear regression problem.
        If multiple targets are passed during the fit (y 2D), this
        is a 2D array of shape (n_targets, n_features), while if only
        one target is passed, this is a 1D array of length n_features.

    intercept_ : array
        Independent term in the linear model.

    Notes
    -----
    From the implementation point of view, this is just plain Ordinary
    Least Squares (scipy.linalg.lstsq) wrapped as a predictor object.

    

## LinearRegression.fit {doc}

        Fit linear model.

        Parameters
        ----------
        X : numpy array or sparse matrix of shape [n_samples,n_features]
            Training data

        y : numpy array of shape [n_samples, n_targets]
            Target values. Will be cast to X's dtype if necessary

        sample_weight : numpy array of shape [n_samples]
            Individual weights for each sample

            .. versionadded:: 0.17
               parameter *sample_weight* support to LinearRegression.

        Returns
        -------
        self : returns an instance of self.
        

## LinearRegression.fit#if:sample_weight is not None/assign:X, y {lead}
Sample weight can be implemented via a simple rescaling.

## LinearRegression.fit#if:sp.issparse(X)/if:y.ndim < 2/else/assign:outs {lead}
sparse_lstsq cannot handle y with shape (M, K)

## _pre_fit {doc}
Aux function used at beginning of fit in linear models

## _pre_fit#if:sparse.isspmatrix(X)/assign:precompute {lead}
copy is not needed here as X is not modified inplace when X is sparse

## _pre_fit#if:sparse.isspmatrix(X)/else/assign:X, y, X_offset, y_offset, X_scale {lead}
copy was done in fit if necessary

## _pre_fit#if:hasattr(precompute, '__array__') and ( fit_intercept and not np.allclose(X_offset, np.zeros(n_features)) or normalize and not np.allclose(X_scale, np.ones(n_features)))/assign:precompute {lead}
recompute Gram

## _pre_fit#if:isinstance(precompute, six.string_types) and precompute == 'auto' {lead}
precompute if n_samples > n_features

## _pre_fit#if:precompute is True/assign:precompute {lead}
make sure that the 'precompute' array is contiguous.

## _pre_fit#if:not hasattr(precompute, '__array__')/assign:Xy {trail}
cannot use Xy if precompute is not Gram

## _pre_fit#if:hasattr(precompute, '__array__') and Xy is None/if:y.ndim == 1/assign:Xy {lead}
Xy is 1d, make sure it is contiguous.

## _pre_fit#if:hasattr(precompute, '__array__') and Xy is None/if:y.ndim == 1/else/assign:n_targets {lead}
Make sure that Xy is always F contiguous even if X or y are not
contiguous: the goal is to make it fast to extract the data for a
specific target.
