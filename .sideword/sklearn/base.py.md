---
style: numpy
---

## <module> {doc}
Base classes for all estimators.

## <module>#import:copy {lead}
Author: Gael Varoquaux <gael.varoquaux@normalesup.org>
License: BSD 3 clause

## clone {doc}
Constructs a new estimator with the same parameters.

    Clone does a deep copy of the model in an estimator
    without actually copying attached data. It yields a new estimator
    with the same parameters that has not been fit on any data.

    Parameters
    ----------
    estimator : estimator object, or list, tuple or set of objects
        The estimator or group of estimators to be cloned

    safe : boolean, optional
        If safe is false, clone will fall back to a deep copy on objects
        that are not estimators.

    

## clone#if:estimator_type in (list, tuple, set, frozenset) {lead}
XXX: not handling dictionaries

## clone#for:name in new_object_params {lead}
quick sanity check of the parameters of the clone

## _pprint {doc}
Pretty print the dictionary 'params'

    Parameters
    ----------
    params : dict
        The dictionary to pretty print

    offset : int
        The offset in characters to add at the begin of each line.

    printer : callable
        The function to convert entries to strings, typically
        the builtin str or repr

    

## _pprint#assign:options {lead}
Do a multi-line justified repr:

## _pprint#for:i, (k, v) in enumerate(sorted(params.items()))/if:type(v) is float/assign:this_repr {lead}
use str for representing floating point numbers
this way we get consistent representation across
architectures and versions.

## _pprint#for:i, (k, v) in enumerate(sorted(params.items()))/if:type(v) is float/else/assign:this_repr {lead}
use repr of the rest

## _pprint#assign:lines~2 {lead}
Strip trailing space to avoid nightmare in doctests

## BaseEstimator {doc}
Base class for all estimators in scikit-learn

    Notes
    -----
    All estimators should specify all the parameters that can be set
    at the class level in their ``__init__`` as explicit keyword
    arguments (no ``*args`` or ``**kwargs``).
    

## BaseEstimator._get_param_names {doc}
Get parameter names for the estimator

## BaseEstimator._get_param_names#assign:init {lead}
fetch the constructor or the original constructor before
deprecation wrapping if any

## BaseEstimator._get_param_names#if:init is object.__init__/return {lead}
No explicit constructor to introspect

## BaseEstimator._get_param_names#assign:init_signature {lead}
introspect the constructor arguments to find the model parameters
to represent

## BaseEstimator._get_param_names#assign:parameters {lead}
Consider the constructor parameters excluding 'self'

## BaseEstimator._get_param_names#return {lead}
Extract and sort argument names excluding 'self'

## BaseEstimator.get_params {doc}
Get parameters for this estimator.

        Parameters
        ----------
        deep : boolean, optional
            If True, will return the parameters for this estimator and
            contained subobjects that are estimators.

        Returns
        -------
        params : mapping of string to any
            Parameter names mapped to their values.
        

## BaseEstimator.set_params {doc}
Set the parameters of this estimator.

        The method works on simple estimators as well as on nested objects
        (such as pipelines). The latter have parameters of the form
        ``<component>__<parameter>`` so that it's possible to update each
        component of a nested object.

        Returns
        -------
        self
        

## BaseEstimator.set_params#if:not params/return {lead}
Simple optimization to gain speed (inspect is slow)

## BaseEstimator.set_params#assign:nested_params/arg:dict {trail}
grouped by prefix

## BaseEstimator.__repr__#param:self {post}
N_CHAR_MAX is the (approximate) maximum number of non-blank
characters to render. We pass it as an optional parameter to ease
the tests.

## BaseEstimator.__repr__#assign:N_MAX_ELEMENTS_TO_SHOW {trail}
number of elements to show in sequences

## BaseEstimator.__repr__#assign:pp {lead}
use ellipsis for sequences with a lot of elements

## BaseEstimator.__repr__#assign:n_nonblank {lead}
Use bruteforce ellipsis when there are a lot of non-blank characters

## BaseEstimator.__repr__#if:n_nonblank > N_CHAR_MAX/assign:lim {trail}
apprx number of chars to keep on both ends

## BaseEstimator.__repr__#if:n_nonblank > N_CHAR_MAX/assign:left_lim {lead}
The regex '^(\s*\S){%d}' % n
matches from the start of the string until the nth non-blank
character:
- ^ matches the start of string
- (pattern){n} matches n repetitions of pattern
- \s*\S matches a non-blank char following zero or more blanks

## BaseEstimator.__repr__#if:n_nonblank > N_CHAR_MAX/if:'\n' in repr_[left_lim:-right_lim]/assign:regex {lead}
The left side and right side aren't on the same line.
To avoid weird cuts, e.g.:
categoric...ore',
we need to start the right side with an appropriate newline
character so that it renders properly as:
categoric...
handle_unknown='ignore',
so we add [^\n]*\n which matches until the next \n

## BaseEstimator.__repr__#if:n_nonblank > N_CHAR_MAX/if:left_lim + len(ellipsis) < len(repr_) - right_lim/assign:repr_ {lead}
Only add ellipsis if it results in a shorter repr

## BaseEstimator._get_tags#for:base_class in reversed(inspect.getmro(self.__class__))/if:hasattr(base_class, '_more_tags')/assign:more_tags {lead}
need the if because mixins might not have _more_tags
but might do redundant work in estimators
(i.e. calling more tags on BaseEstimator multiple times)

## ClassifierMixin {doc}
Mixin class for all classifiers in scikit-learn.

## ClassifierMixin.score {doc}
Returns the mean accuracy on the given test data and labels.

        In multi-label classification, this is the subset accuracy
        which is a harsh metric since you require for each sample that
        each label set be correctly predicted.

        Parameters
        ----------
        X : array-like, shape = (n_samples, n_features)
            Test samples.

        y : array-like, shape = (n_samples) or (n_samples, n_outputs)
            True labels for X.

        sample_weight : array-like, shape = [n_samples], optional
            Sample weights.

        Returns
        -------
        score : float
            Mean accuracy of self.predict(X) wrt. y.

        

## RegressorMixin {doc}
Mixin class for all regression estimators in scikit-learn.

## RegressorMixin.score {doc}
Returns the coefficient of determination R^2 of the prediction.

        The coefficient R^2 is defined as (1 - u/v), where u is the residual
        sum of squares ((y_true - y_pred) ** 2).sum() and v is the total
        sum of squares ((y_true - y_true.mean()) ** 2).sum().
        The best possible score is 1.0 and it can be negative (because the
        model can be arbitrarily worse). A constant model that always
        predicts the expected value of y, disregarding the input features,
        would get a R^2 score of 0.0.

        Parameters
        ----------
        X : array-like, shape = (n_samples, n_features)
            Test samples. For some estimators this may be a
            precomputed kernel matrix instead, shape = (n_samples,
            n_samples_fitted], where n_samples_fitted is the number of
            samples used in the fitting for the estimator.

        y : array-like, shape = (n_samples) or (n_samples, n_outputs)
            True values for X.

        sample_weight : array-like, shape = [n_samples], optional
            Sample weights.

        Returns
        -------
        score : float
            R^2 of self.predict(X) wrt. y.

        Notes
        -----
        The R2 score used when calling ``score`` on a regressor will use
        ``multioutput='uniform_average'`` from version 0.23 to keep consistent
        with :func:`~sklearn.metrics.r2_score`. This will influence the
        ``score`` method of all the multioutput regressors (except for
        :class:`~sklearn.multioutput.MultiOutputRegressor`). To specify the
        default value manually and avoid the warning, please either call
        :func:`~sklearn.metrics.r2_score` directly or make a custom scorer with
        :func:`~sklearn.metrics.make_scorer` (the built-in scorer ``'r2'`` uses
        ``multioutput='uniform_average'``).
        

## RegressorMixin.score#assign:y_type, _, _, _ {lead}
XXX: Remove the check in 0.23

## ClusterMixin {doc}
Mixin class for all cluster estimators in scikit-learn.

## ClusterMixin.fit_predict {doc}
Performs clustering on X and returns cluster labels.

        Parameters
        ----------
        X : ndarray, shape (n_samples, n_features)
            Input data.

        y : Ignored
            not used, present for API consistency by convention.

        Returns
        -------
        labels : ndarray, shape (n_samples,)
            cluster labels
        

## ClusterMixin.fit_predict#call:self.fit {lead}
non-optimized default implementation; override when a better
method is possible for a given clustering algorithm

## BiclusterMixin {doc}
Mixin class for all bicluster estimators in scikit-learn

## BiclusterMixin.biclusters_ {doc}
Convenient way to get row and column indicators together.

        Returns the ``rows_`` and ``columns_`` members.
        

## BiclusterMixin.get_indices {doc}
Row and column indices of the i'th bicluster.

        Only works if ``rows_`` and ``columns_`` attributes exist.

        Parameters
        ----------
        i : int
            The index of the cluster.

        Returns
        -------
        row_ind : np.array, dtype=np.intp
            Indices of rows in the dataset that belong to the bicluster.
        col_ind : np.array, dtype=np.intp
            Indices of columns in the dataset that belong to the bicluster.

        

## BiclusterMixin.get_shape {doc}
Shape of the i'th bicluster.

        Parameters
        ----------
        i : int
            The index of the cluster.

        Returns
        -------
        shape : (int, int)
            Number of rows and columns (resp.) in the bicluster.
        

## BiclusterMixin.get_submatrix {doc}
Returns the submatrix corresponding to bicluster `i`.

        Parameters
        ----------
        i : int
            The index of the cluster.
        data : array
            The data.

        Returns
        -------
        submatrix : array
            The submatrix corresponding to bicluster i.

        Notes
        -----
        Works with sparse matrices. Only works if ``rows_`` and
        ``columns_`` attributes exist.
        

## TransformerMixin {doc}
Mixin class for all transformers in scikit-learn.

## TransformerMixin.fit_transform {doc}
Fit to data, then transform it.

        Fits transformer to X and y with optional parameters fit_params
        and returns a transformed version of X.

        Parameters
        ----------
        X : numpy array of shape [n_samples, n_features]
            Training set.

        y : numpy array of shape [n_samples]
            Target values.

        Returns
        -------
        X_new : numpy array of shape [n_samples, n_features_new]
            Transformed array.

        

## TransformerMixin.fit_transform#if:y is None {lead}
non-optimized default implementation; override when a better
method is possible for a given clustering algorithm

## TransformerMixin.fit_transform#if:y is None/return {lead}
fit method of arity 1 (unsupervised transformation)

## TransformerMixin.fit_transform#if:y is None/else/return {lead}
fit method of arity 2 (supervised transformation)

## DensityMixin {doc}
Mixin class for all density estimators in scikit-learn.

## DensityMixin.score {doc}
Returns the score of the model on the data X

        Parameters
        ----------
        X : array-like, shape = (n_samples, n_features)

        Returns
        -------
        score : float
        

## OutlierMixin {doc}
Mixin class for all outlier detection estimators in scikit-learn.

## OutlierMixin.fit_predict {doc}
Performs fit on X and returns labels for X.

        Returns -1 for outliers and 1 for inliers.

        Parameters
        ----------
        X : ndarray, shape (n_samples, n_features)
            Input data.

        y : Ignored
            not used, present for API consistency by convention.

        Returns
        -------
        y : ndarray, shape (n_samples,)
            1 for inliers, -1 for outliers.
        

## OutlierMixin.fit_predict#return {lead}
override for transductive outlier detectors like LocalOulierFactor

## MultiOutputMixin {doc}
Mixin to mark estimators that support multioutput.

## _UnstableArchMixin {doc}
Mark estimators that are non-determinstic on 32bit or PowerPC

## is_classifier {doc}
Returns True if the given estimator is (probably) a classifier.

    Parameters
    ----------
    estimator : object
        Estimator object to test.

    Returns
    -------
    out : bool
        True if estimator is a classifier and False otherwise.
    

## is_regressor {doc}
Returns True if the given estimator is (probably) a regressor.

    Parameters
    ----------
    estimator : object
        Estimator object to test.

    Returns
    -------
    out : bool
        True if estimator is a regressor and False otherwise.
    

## is_outlier_detector {doc}
Returns True if the given estimator is (probably) an outlier detector.

    Parameters
    ----------
    estimator : object
        Estimator object to test.

    Returns
    -------
    out : bool
        True if estimator is an outlier detector and False otherwise.
    
