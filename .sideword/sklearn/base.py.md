---
style: numpy
---

## <module> {doc}
Base classes for all estimators.

## <module>#import:copy {lead}
Author: Gael Varoquaux <gael.varoquaux@normalesup.org>
License: BSD 3 clause

## clone {doc}
Construct a new unfitted estimator with the same parameters.

    Clone does a deep copy of the model in an estimator
    without actually copying attached data. It returns a new estimator
    with the same parameters that has not been fitted on any data.

    .. versionchanged:: 1.3
        Delegates to `estimator.__sklearn_clone__` if the method exists.

    Parameters
    ----------
    estimator : {list, tuple, set} of estimator instance or a single \
            estimator instance
        The estimator or group of estimators to be cloned.
    safe : bool, default=True
        If safe is False, clone will fall back to a deep copy on objects
        that are not estimators. Ignored if `estimator.__sklearn_clone__`
        exists.

    Returns
    -------
    estimator : object
        The deep copy of the input, an estimator if input is an estimator.

    Notes
    -----
    If the estimator's `random_state` parameter is an integer (or if the
    estimator doesn't have a `random_state` parameter), an *exact clone* is
    returned: the clone and the original estimator will give the exact same
    results. Otherwise, *statistical clone* is returned: the clone might
    return different results from the original estimator. More details can be
    found in :ref:`randomness`.
    

## _clone_parametrized {doc}
Default implementation of clone. See :func:`sklearn.base.clone` for details.

## _clone_parametrized#if:estimator_type in (list, tuple, set, frozenset) {lead}
XXX: not handling dictionaries

## _clone_parametrized#for:name in new_object_params {lead}
quick sanity check of the parameters of the clone

## _clone_parametrized#if:hasattr(estimator, "_sklearn_output_config") {lead}
_sklearn_output_config is used by `set_output` to configure the output
container of an estimator.

## BaseEstimator {doc}
Base class for all estimators in scikit-learn.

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
        deep : bool, default=True
            If True, will return the parameters for this estimator and
            contained subobjects that are estimators.

        Returns
        -------
        params : dict
            Parameter names mapped to their values.
        

## BaseEstimator.set_params {doc}
Set the parameters of this estimator.

        The method works on simple estimators as well as on nested objects
        (such as :class:`~sklearn.pipeline.Pipeline`). The latter have
        parameters of the form ``<component>__<parameter>`` so that it's
        possible to update each component of a nested object.

        Parameters
        ----------
        **params : dict
            Estimator parameters.

        Returns
        -------
        self : estimator instance
            Estimator instance.
        

## BaseEstimator.set_params#if:not params/return {lead}
Simple optimization to gain speed (inspect is slow)

## BaseEstimator.set_params#assign:nested_params/arg:dict {trail}
grouped by prefix

## BaseEstimator.set_params#for:key, sub_params in nested_params.items()/if:key == "base_estimator" and valid_params[key] == "deprecated" and self.__module__.startswith("sklearn.") {lead}
TODO(1.4): remove specific handling of "base_estimator".
The "base_estimator" key is special. It was deprecated and
renamed to "estimator" for several estimators. This means we
need to translate it here and set sub-parameters on "estimator",
but only if the user did not explicitly set a value for
"base_estimator".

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

## BaseEstimator.__repr__#if:n_nonblank > N_CHAR_MAX/if:"\n" in repr_[left_lim:-right_lim]/assign:regex {lead}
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

## BaseEstimator.__getstate__#try/if:state is None/assign:state {lead}
For Python 3.11+, empty instance (no `__slots__`,
and `__dict__`) will return a state equal to `None`.

## BaseEstimator.__getstate__#try/except:AttributeError/assign:state {lead}
Python < 3.11

## BaseEstimator._get_tags#for:base_class in reversed(inspect.getmro(self.__class__))/if:hasattr(base_class, "_more_tags")/assign:more_tags {lead}
need the if because mixins might not have _more_tags
but might do redundant work in estimators
(i.e. calling more tags on BaseEstimator multiple times)

## BaseEstimator._check_n_features {doc}
Set the `n_features_in_` attribute, or check against it.

        Parameters
        ----------
        X : {ndarray, sparse matrix} of shape (n_samples, n_features)
            The input samples.
        reset : bool
            If True, the `n_features_in_` attribute is set to `X.shape[1]`.
            If False and the attribute exists, then check that it is equal to
            `X.shape[1]`. If False and the attribute does *not* exist, then
            the check is skipped.
            .. note::
               It is recommended to call reset=True in `fit` and in the first
               call to `partial_fit`. All other methods that validate `X`
               should set `reset=False`.
        

## BaseEstimator._check_n_features#try/except:TypeError/return {lead}
If the number of features is not defined and reset=True,
then we skip this check

## BaseEstimator._check_n_features#if:not hasattr(self, "n_features_in_")/return {lead}
Skip this check if the expected number of expected input features
was not recorded by calling fit first. This is typically the case
for stateless transformers.

## BaseEstimator._check_feature_names {doc}
Set or check the `feature_names_in_` attribute.

        .. versionadded:: 1.0

        Parameters
        ----------
        X : {ndarray, dataframe} of shape (n_samples, n_features)
            The input samples.

        reset : bool
            Whether to reset the `feature_names_in_` attribute.
            If False, the input will be checked for consistency with
            feature names of data provided when reset was last True.
            .. note::
               It is recommended to call `reset=True` in `fit` and in the first
               call to `partial_fit`. All other methods that validate `X`
               should set `reset=False`.
        

## BaseEstimator._check_feature_names#if:reset/if:feature_names_in is not None/elif:hasattr(self, "feature_names_in_")/call:delattr {lead}
Delete the attribute when the estimator is fitted on a new dataset
that has no feature names.

## BaseEstimator._check_feature_names#if:fitted_feature_names is None and X_feature_names is None/return {lead}
no feature names seen in fit and in X

## BaseEstimator._check_feature_names#if:len(fitted_feature_names) != len(X_feature_names) or np.any( fitted_feature_names != X_feature_names ) {lead}
validate the feature names against the `feature_names_in_` attribute

## BaseEstimator._validate_data {doc}
Validate input data and set or check the `n_features_in_` attribute.

        Parameters
        ----------
        X : {array-like, sparse matrix, dataframe} of shape \
                (n_samples, n_features), default='no validation'
            The input samples.
            If `'no_validation'`, no validation is performed on `X`. This is
            useful for meta-estimator which can delegate input validation to
            their underlying estimator(s). In that case `y` must be passed and
            the only accepted `check_params` are `multi_output` and
            `y_numeric`.

        y : array-like of shape (n_samples,), default='no_validation'
            The targets.

            - If `None`, `check_array` is called on `X`. If the estimator's
              requires_y tag is True, then an error will be raised.
            - If `'no_validation'`, `check_array` is called on `X` and the
              estimator's requires_y tag is ignored. This is a default
              placeholder and is never meant to be explicitly set. In that case
              `X` must be passed.
            - Otherwise, only `y` with `_check_y` or both `X` and `y` are
              checked with either `check_array` or `check_X_y` depending on
              `validate_separately`.

        reset : bool, default=True
            Whether to reset the `n_features_in_` attribute.
            If False, the input will be checked for consistency with data
            provided when reset was last True.
            .. note::
               It is recommended to call reset=True in `fit` and in the first
               call to `partial_fit`. All other methods that validate `X`
               should set `reset=False`.

        validate_separately : False or tuple of dicts, default=False
            Only used if y is not None.
            If False, call validate_X_y(). Else, it must be a tuple of kwargs
            to be used for calling check_array() on X and y respectively.

            `estimator=self` is automatically added to these dicts to generate
            more informative error message in case of invalid input data.

        **check_params : kwargs
            Parameters passed to :func:`sklearn.utils.check_array` or
            :func:`sklearn.utils.check_X_y`. Ignored if validate_separately
            is not False.

            `estimator=self` is automatically added to these params to generate
            more informative error message in case of invalid input data.

        Returns
        -------
        out : {ndarray, sparse matrix} or tuple of these
            The validated input. A tuple is returned if both `X` and `y` are
            validated.
        

## BaseEstimator._validate_data#if:no_val_X and no_val_y/else/if:validate_separately/assign:check_X_params, check_y_params {lead}
We need this because some estimators validate X and y
separately, and in general, separately calling check_array()
on X and y isn't equivalent to just calling check_X_y()
:(

## BaseEstimator._validate_params {doc}
Validate types and values of constructor parameters

        The expected type and values must be defined in the `_parameter_constraints`
        class attribute, which is a dictionary `param_name: list of constraints`. See
        the docstring of `validate_parameter_constraints` for a description of the
        accepted constraints.
        

## BaseEstimator._repr_html_ {doc}
HTML representation of estimator.

        This is redundant with the logic of `_repr_mimebundle_`. The latter
        should be favorted in the long term, `_repr_html_` is only
        implemented for consumers who do not interpret `_repr_mimbundle_`.
        

## BaseEstimator._repr_html_inner {doc}
This function is returned by the @property `_repr_html_` to make
        `hasattr(estimator, "_repr_html_") return `True` or `False` depending
        on `get_config()["display"]`.
        

## BaseEstimator._repr_mimebundle_ {doc}
Mime bundle used by jupyter kernels to display estimator

## ClassifierMixin {doc}
Mixin class for all classifiers in scikit-learn.

## ClassifierMixin.score {doc}

        Return the mean accuracy on the given test data and labels.

        In multi-label classification, this is the subset accuracy
        which is a harsh metric since you require for each sample that
        each label set be correctly predicted.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Test samples.

        y : array-like of shape (n_samples,) or (n_samples, n_outputs)
            True labels for `X`.

        sample_weight : array-like of shape (n_samples,), default=None
            Sample weights.

        Returns
        -------
        score : float
            Mean accuracy of ``self.predict(X)`` wrt. `y`.
        

## RegressorMixin {doc}
Mixin class for all regression estimators in scikit-learn.

## RegressorMixin.score {doc}
Return the coefficient of determination of the prediction.

        The coefficient of determination :math:`R^2` is defined as
        :math:`(1 - \\frac{u}{v})`, where :math:`u` is the residual
        sum of squares ``((y_true - y_pred)** 2).sum()`` and :math:`v`
        is the total sum of squares ``((y_true - y_true.mean()) ** 2).sum()``.
        The best possible score is 1.0 and it can be negative (because the
        model can be arbitrarily worse). A constant model that always predicts
        the expected value of `y`, disregarding the input features, would get
        a :math:`R^2` score of 0.0.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Test samples. For some estimators this may be a precomputed
            kernel matrix or a list of generic objects instead with shape
            ``(n_samples, n_samples_fitted)``, where ``n_samples_fitted``
            is the number of samples used in the fitting for the estimator.

        y : array-like of shape (n_samples,) or (n_samples, n_outputs)
            True values for `X`.

        sample_weight : array-like of shape (n_samples,), default=None
            Sample weights.

        Returns
        -------
        score : float
            :math:`R^2` of ``self.predict(X)`` wrt. `y`.

        Notes
        -----
        The :math:`R^2` score used when calling ``score`` on a regressor uses
        ``multioutput='uniform_average'`` from version 0.23 to keep consistent
        with default value of :func:`~sklearn.metrics.r2_score`.
        This influences the ``score`` method of all the multioutput
        regressors (except for
        :class:`~sklearn.multioutput.MultiOutputRegressor`).
        

## ClusterMixin {doc}
Mixin class for all cluster estimators in scikit-learn.

## ClusterMixin.fit_predict {doc}

        Perform clustering on `X` and returns cluster labels.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Input data.

        y : Ignored
            Not used, present for API consistency by convention.

        Returns
        -------
        labels : ndarray of shape (n_samples,), dtype=np.int64
            Cluster labels.
        

## ClusterMixin.fit_predict#call:self.fit {lead}
non-optimized default implementation; override when a better
method is possible for a given clustering algorithm

## BiclusterMixin {doc}
Mixin class for all bicluster estimators in scikit-learn.

## BiclusterMixin.biclusters_ {doc}
Convenient way to get row and column indicators together.

        Returns the ``rows_`` and ``columns_`` members.
        

## BiclusterMixin.get_indices {doc}
Row and column indices of the `i`'th bicluster.

        Only works if ``rows_`` and ``columns_`` attributes exist.

        Parameters
        ----------
        i : int
            The index of the cluster.

        Returns
        -------
        row_ind : ndarray, dtype=np.intp
            Indices of rows in the dataset that belong to the bicluster.
        col_ind : ndarray, dtype=np.intp
            Indices of columns in the dataset that belong to the bicluster.
        

## BiclusterMixin.get_shape {doc}
Shape of the `i`'th bicluster.

        Parameters
        ----------
        i : int
            The index of the cluster.

        Returns
        -------
        n_rows : int
            Number of rows in the bicluster.

        n_cols : int
            Number of columns in the bicluster.
        

## BiclusterMixin.get_submatrix {doc}
Return the submatrix corresponding to bicluster `i`.

        Parameters
        ----------
        i : int
            The index of the cluster.
        data : array-like of shape (n_samples, n_features)
            The data.

        Returns
        -------
        submatrix : ndarray of shape (n_rows, n_cols)
            The submatrix corresponding to bicluster `i`.

        Notes
        -----
        Works with sparse matrices. Only works if ``rows_`` and
        ``columns_`` attributes exist.
        

## TransformerMixin {doc}
Mixin class for all transformers in scikit-learn.

    If :term:`get_feature_names_out` is defined, then `BaseEstimator` will
    automatically wrap `transform` and `fit_transform` to follow the `set_output`
    API. See the :ref:`developer_api_set_output` for details.

    :class:`base.OneToOneFeatureMixin` and
    :class:`base.ClassNamePrefixFeaturesOutMixin` are helpful mixins for
    defining :term:`get_feature_names_out`.
    

## TransformerMixin.fit_transform {doc}

        Fit to data, then transform it.

        Fits transformer to `X` and `y` with optional parameters `fit_params`
        and returns a transformed version of `X`.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Input samples.

        y :  array-like of shape (n_samples,) or (n_samples, n_outputs), \
                default=None
            Target values (None for unsupervised transformations).

        **fit_params : dict
            Additional fit parameters.

        Returns
        -------
        X_new : ndarray array of shape (n_samples, n_features_new)
            Transformed array.
        

## TransformerMixin.fit_transform#if:y is None {lead}
non-optimized default implementation; override when a better
method is possible for a given clustering algorithm

## TransformerMixin.fit_transform#if:y is None/return {lead}
fit method of arity 1 (unsupervised transformation)

## TransformerMixin.fit_transform#if:y is None/else/return {lead}
fit method of arity 2 (supervised transformation)

## OneToOneFeatureMixin {doc}
Provides `get_feature_names_out` for simple transformers.

    This mixin assumes there's a 1-to-1 correspondence between input features
    and output features, such as :class:`~preprocessing.StandardScaler`.
    

## OneToOneFeatureMixin.get_feature_names_out {doc}
Get output feature names for transformation.

        Parameters
        ----------
        input_features : array-like of str or None, default=None
            Input features.

            - If `input_features` is `None`, then `feature_names_in_` is
              used as feature names in. If `feature_names_in_` is not defined,
              then the following input feature names are generated:
              `["x0", "x1", ..., "x(n_features_in_ - 1)"]`.
            - If `input_features` is an array-like, then `input_features` must
              match `feature_names_in_` if `feature_names_in_` is defined.

        Returns
        -------
        feature_names_out : ndarray of str objects
            Same as input features.
        

## ClassNamePrefixFeaturesOutMixin {doc}
Mixin class for transformers that generate their own names by prefixing.

    This mixin is useful when the transformer needs to generate its own feature
    names out, such as :class:`~decomposition.PCA`. For example, if
    :class:`~decomposition.PCA` outputs 3 features, then the generated feature
    names out are: `["pca0", "pca1", "pca2"]`.

    This mixin assumes that a `_n_features_out` attribute is defined when the
    transformer is fitted. `_n_features_out` is the number of output features
    that the transformer will return in `transform` of `fit_transform`.
    

## ClassNamePrefixFeaturesOutMixin.get_feature_names_out {doc}
Get output feature names for transformation.

        The feature names out will prefixed by the lowercased class name. For
        example, if the transformer outputs 3 features, then the feature names
        out are: `["class_name0", "class_name1", "class_name2"]`.

        Parameters
        ----------
        input_features : array-like of str or None, default=None
            Only used to validate feature names with the names seen in :meth:`fit`.

        Returns
        -------
        feature_names_out : ndarray of str objects
            Transformed feature names.
        

## DensityMixin {doc}
Mixin class for all density estimators in scikit-learn.

## DensityMixin.score {doc}
Return the score of the model on the data `X`.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Test samples.

        y : Ignored
            Not used, present for API consistency by convention.

        Returns
        -------
        score : float
        

## OutlierMixin {doc}
Mixin class for all outlier detection estimators in scikit-learn.

## OutlierMixin.fit_predict {doc}
Perform fit on X and returns labels for X.

        Returns -1 for outliers and 1 for inliers.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input samples.

        y : Ignored
            Not used, present for API consistency by convention.

        Returns
        -------
        y : ndarray of shape (n_samples,)
            1 for inliers, -1 for outliers.
        

## OutlierMixin.fit_predict#return {lead}
override for transductive outlier detectors like LocalOulierFactor

## MultiOutputMixin {doc}
Mixin to mark estimators that support multioutput.

## _UnstableArchMixin {doc}
Mark estimators that are non-determinstic on 32bit or PowerPC

## is_classifier {doc}
Return True if the given estimator is (probably) a classifier.

    Parameters
    ----------
    estimator : object
        Estimator object to test.

    Returns
    -------
    out : bool
        True if estimator is a classifier and False otherwise.
    

## is_regressor {doc}
Return True if the given estimator is (probably) a regressor.

    Parameters
    ----------
    estimator : estimator instance
        Estimator object to test.

    Returns
    -------
    out : bool
        True if estimator is a regressor and False otherwise.
    

## is_outlier_detector {doc}
Return True if the given estimator is (probably) an outlier detector.

    Parameters
    ----------
    estimator : estimator instance
        Estimator object to test.

    Returns
    -------
    out : bool
        True if estimator is an outlier detector and False otherwise.
    
