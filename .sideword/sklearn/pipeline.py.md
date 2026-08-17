---
style: numpy
---

## <module> {doc}

The :mod:`sklearn.pipeline` module implements utilities to build a composite
estimator, as a chain of transforms and estimators.


## <module> {lead}
Author: Edouard Duchesnay
        Gael Varoquaux
        Virgile Fritsch
        Alexandre Gramfort
        Lars Buitinck
License: BSD

## _final_estimator_has {doc}
Check that final_estimator has `attr`.

    Used together with `available_if` in `Pipeline`.

## _final_estimator_has.check#call:getattr {lead}
raise original `AttributeError` if `attr` does not exist

## Pipeline._required_parameters {lead}
BaseEstimator interface

## Pipeline.set_output {doc}
Set the output container when `"transform"` and `"fit_transform"` are called.

        Calling `set_output` will set the output of all estimators in `steps`.

        Parameters
        ----------
        transform : {"default", "pandas"}, default=None
            Configure output of `transform` and `fit_transform`.

            - `"default"`: Default output format of a transformer
            - `"pandas"`: DataFrame output
            - `None`: Transform configuration is unchanged

        Returns
        -------
        self : estimator instance
            Estimator instance.
        

## Pipeline.get_params {doc}
Get parameters for this estimator.

        Returns the parameters given in the constructor as well as the
        estimators contained within the `steps` of the `Pipeline`.

        Parameters
        ----------
        deep : bool, default=True
            If True, will return the parameters for this estimator and
            contained subobjects that are estimators.

        Returns
        -------
        params : mapping of string to any
            Parameter names mapped to their values.
        

## Pipeline.set_params {doc}
Set the parameters of this estimator.

        Valid parameter keys can be listed with ``get_params()``. Note that
        you can directly set the parameters of the estimators contained in
        `steps`.

        Parameters
        ----------
        **kwargs : dict
            Parameters of this estimator or parameters of estimators contained
            in `steps`. Parameters of the steps may be set using its name and
            the parameter name separated by a '__'.

        Returns
        -------
        self : object
            Pipeline class instance.
        

## Pipeline._validate_steps#call:self._validate_names {lead}
validate names

## Pipeline._validate_steps#assign:transformers {lead}
validate estimators

## Pipeline._validate_steps#if:estimator is not None and estimator != "passthrough" and not hasattr(estimator, "fit") {lead}
We allow last estimator to be None as an identity transformation

## Pipeline._iter {doc}

        Generate (idx, (name, trans)) tuples from self.steps

        When filter_passthrough is True, 'passthrough' and None transformers
        are filtered out.
        

## Pipeline.__len__ {doc}

        Returns the length of the Pipeline
        

## Pipeline.__getitem__ {doc}
Returns a sub-pipeline or a single estimator in the pipeline

        Indexing with an integer will return an estimator; using a slice
        returns another Pipeline instance which copies a slice of this
        Pipeline. This copy is shallow: modifying (or fitting) estimators in
        the sub-pipeline will affect the larger pipeline and vice-versa.
        However, replacing a value in `step` will not affect a copy.
        

## Pipeline.__getitem__#try/except:TypeError/return {lead}
Not an int, try get step by name

## Pipeline.named_steps {doc}
Access the steps by name.

        Read-only attribute to access any step by given name.
        Keys are steps names and values are the steps objects.

## Pipeline.named_steps#return {lead}
Use Bunch object to improve autocomplete

## Pipeline._final_estimator#try/except:(ValueError, AttributeError, TypeError)/return {lead}
This condition happens when a call to a method is first calling
`_available_if` and `fit` did not validate `steps` yet. We
return `None` and an `InvalidParameterError` will be raised
right after.

## Pipeline._fit {lead}
Estimator interface

## Pipeline._fit#assign:self.steps {lead}
shallow copy of steps - this should really be steps_

## Pipeline._fit#assign:memory {lead}
Setup the memory

## Pipeline._fit#for:step_idx, name, transformer in self._iter( with_final=False, filter_passthrough=False )/if:hasattr(memory, "location") and memory.location is None/assign:cloned_transformer {lead}
we do not clone when caching is disabled to
preserve backward compatibility

## Pipeline._fit#for:step_idx, name, transformer in self._iter( with_final=False, filter_passthrough=False )/assign:X, fitted_transformer {lead}
Fit or load from cache the current transformer

## Pipeline._fit#for:step_idx, name, transformer in self._iter( with_final=False, filter_passthrough=False )/assign:self.steps[step_idx] {lead}
Replace the transformer of the step with the fitted
transformer. This is necessary when loading the transformer
from the cache.

## Pipeline.fit {doc}
Fit the model.

        Fit all the transformers one after the other and transform the
        data. Finally, fit the transformed data using the final estimator.

        Parameters
        ----------
        X : iterable
            Training data. Must fulfill input requirements of first step of the
            pipeline.

        y : iterable, default=None
            Training targets. Must fulfill label requirements for all steps of
            the pipeline.

        **fit_params : dict of string -> object
            Parameters passed to the ``fit`` method of each step, where
            each parameter name is prefixed such that parameter ``p`` for step
            ``s`` has key ``s__p``.

        Returns
        -------
        self : object
            Pipeline with fitted steps.
        

## Pipeline.fit_transform {doc}
Fit the model and transform with the final estimator.

        Fits all the transformers one after the other and transform the
        data. Then uses `fit_transform` on transformed data with the final
        estimator.

        Parameters
        ----------
        X : iterable
            Training data. Must fulfill input requirements of first step of the
            pipeline.

        y : iterable, default=None
            Training targets. Must fulfill label requirements for all steps of
            the pipeline.

        **fit_params : dict of string -> object
            Parameters passed to the ``fit`` method of each step, where
            each parameter name is prefixed such that parameter ``p`` for step
            ``s`` has key ``s__p``.

        Returns
        -------
        Xt : ndarray of shape (n_samples, n_transformed_features)
            Transformed samples.
        

## Pipeline.predict {doc}
Transform the data, and apply `predict` with the final estimator.

        Call `transform` of each transformer in the pipeline. The transformed
        data are finally passed to the final estimator that calls `predict`
        method. Only valid if the final estimator implements `predict`.

        Parameters
        ----------
        X : iterable
            Data to predict on. Must fulfill input requirements of first step
            of the pipeline.

        **predict_params : dict of string -> object
            Parameters to the ``predict`` called at the end of all
            transformations in the pipeline. Note that while this may be
            used to return uncertainties from some models with return_std
            or return_cov, uncertainties that are generated by the
            transformations in the pipeline are not propagated to the
            final estimator.

            .. versionadded:: 0.20

        Returns
        -------
        y_pred : ndarray
            Result of calling `predict` on the final estimator.
        

## Pipeline.fit_predict {doc}
Transform the data, and apply `fit_predict` with the final estimator.

        Call `fit_transform` of each transformer in the pipeline. The
        transformed data are finally passed to the final estimator that calls
        `fit_predict` method. Only valid if the final estimator implements
        `fit_predict`.

        Parameters
        ----------
        X : iterable
            Training data. Must fulfill input requirements of first step of
            the pipeline.

        y : iterable, default=None
            Training targets. Must fulfill label requirements for all steps
            of the pipeline.

        **fit_params : dict of string -> object
            Parameters passed to the ``fit`` method of each step, where
            each parameter name is prefixed such that parameter ``p`` for step
            ``s`` has key ``s__p``.

        Returns
        -------
        y_pred : ndarray
            Result of calling `fit_predict` on the final estimator.
        

## Pipeline.predict_proba {doc}
Transform the data, and apply `predict_proba` with the final estimator.

        Call `transform` of each transformer in the pipeline. The transformed
        data are finally passed to the final estimator that calls
        `predict_proba` method. Only valid if the final estimator implements
        `predict_proba`.

        Parameters
        ----------
        X : iterable
            Data to predict on. Must fulfill input requirements of first step
            of the pipeline.

        **predict_proba_params : dict of string -> object
            Parameters to the `predict_proba` called at the end of all
            transformations in the pipeline.

        Returns
        -------
        y_proba : ndarray of shape (n_samples, n_classes)
            Result of calling `predict_proba` on the final estimator.
        

## Pipeline.decision_function {doc}
Transform the data, and apply `decision_function` with the final estimator.

        Call `transform` of each transformer in the pipeline. The transformed
        data are finally passed to the final estimator that calls
        `decision_function` method. Only valid if the final estimator
        implements `decision_function`.

        Parameters
        ----------
        X : iterable
            Data to predict on. Must fulfill input requirements of first step
            of the pipeline.

        Returns
        -------
        y_score : ndarray of shape (n_samples, n_classes)
            Result of calling `decision_function` on the final estimator.
        

## Pipeline.score_samples {doc}
Transform the data, and apply `score_samples` with the final estimator.

        Call `transform` of each transformer in the pipeline. The transformed
        data are finally passed to the final estimator that calls
        `score_samples` method. Only valid if the final estimator implements
        `score_samples`.

        Parameters
        ----------
        X : iterable
            Data to predict on. Must fulfill input requirements of first step
            of the pipeline.

        Returns
        -------
        y_score : ndarray of shape (n_samples,)
            Result of calling `score_samples` on the final estimator.
        

## Pipeline.predict_log_proba {doc}
Transform the data, and apply `predict_log_proba` with the final estimator.

        Call `transform` of each transformer in the pipeline. The transformed
        data are finally passed to the final estimator that calls
        `predict_log_proba` method. Only valid if the final estimator
        implements `predict_log_proba`.

        Parameters
        ----------
        X : iterable
            Data to predict on. Must fulfill input requirements of first step
            of the pipeline.

        **predict_log_proba_params : dict of string -> object
            Parameters to the ``predict_log_proba`` called at the end of all
            transformations in the pipeline.

        Returns
        -------
        y_log_proba : ndarray of shape (n_samples, n_classes)
            Result of calling `predict_log_proba` on the final estimator.
        

## Pipeline.transform {doc}
Transform the data, and apply `transform` with the final estimator.

        Call `transform` of each transformer in the pipeline. The transformed
        data are finally passed to the final estimator that calls
        `transform` method. Only valid if the final estimator
        implements `transform`.

        This also works where final estimator is `None` in which case all prior
        transformations are applied.

        Parameters
        ----------
        X : iterable
            Data to transform. Must fulfill input requirements of first step
            of the pipeline.

        Returns
        -------
        Xt : ndarray of shape (n_samples, n_transformed_features)
            Transformed data.
        

## Pipeline.inverse_transform {doc}
Apply `inverse_transform` for each step in a reverse order.

        All estimators in the pipeline must support `inverse_transform`.

        Parameters
        ----------
        Xt : array-like of shape (n_samples, n_transformed_features)
            Data samples, where ``n_samples`` is the number of samples and
            ``n_features`` is the number of features. Must fulfill
            input requirements of last step of pipeline's
            ``inverse_transform`` method.

        Returns
        -------
        Xt : ndarray of shape (n_samples, n_features)
            Inverse transformed data, that is, data in the original feature
            space.
        

## Pipeline.score {doc}
Transform the data, and apply `score` with the final estimator.

        Call `transform` of each transformer in the pipeline. The transformed
        data are finally passed to the final estimator that calls
        `score` method. Only valid if the final estimator implements `score`.

        Parameters
        ----------
        X : iterable
            Data to predict on. Must fulfill input requirements of first step
            of the pipeline.

        y : iterable, default=None
            Targets used for scoring. Must fulfill label requirements for all
            steps of the pipeline.

        sample_weight : array-like, default=None
            If not None, this argument is passed as ``sample_weight`` keyword
            argument to the ``score`` method of the final estimator.

        Returns
        -------
        score : float
            Result of calling `score` on the final estimator.
        

## Pipeline.classes_ {doc}
The classes labels. Only exist if the last step is a classifier.

## Pipeline._more_tags#try/except:(ValueError, AttributeError, TypeError)/return {lead}
This happens when the `steps` is not a list of (name, estimator)
tuples and `fit` is not called yet to validate the steps.

## Pipeline.get_feature_names_out {doc}
Get output feature names for transformation.

        Transform input features using the pipeline.

        Parameters
        ----------
        input_features : array-like of str or None, default=None
            Input features.

        Returns
        -------
        feature_names_out : ndarray of str objects
            Transformed feature names.
        

## Pipeline.n_features_in_ {doc}
Number of features seen during first step `fit` method.

## Pipeline.n_features_in_#return {lead}
delegate to first step (which will call _check_is_fitted)

## Pipeline.feature_names_in_ {doc}
Names of features seen during first step `fit` method.

## Pipeline.feature_names_in_#return {lead}
delegate to first step (which will call _check_is_fitted)

## Pipeline.__sklearn_is_fitted__ {doc}
Indicate whether pipeline has been fit.

## Pipeline.__sklearn_is_fitted__#try/call:check_is_fitted {lead}
check if the last step of the pipeline is fitted
we only check the last step since if the last step is fit, it
means the previous steps should also be fit. This is faster than
checking if every step of the pipeline is fit.

## Pipeline._sk_visual_block_._get_name#return {lead}
Is an estimator

## _name_estimators {doc}
Generate names for estimators.

## _transform_one#if:weight is None {lead}
if we have a weight for this transformer, multiply output

## _fit_transform_one {doc}

    Fits ``transformer`` to ``X`` and ``y``. The transformed result is returned
    with the fitted transformer. If ``weight`` is not ``None``, the result will
    be multiplied by ``weight``.
    

## _fit_one {doc}

    Fits ``transformer`` to ``X`` and ``y``.
    

## FeatureUnion.set_output {doc}
Set the output container when `"transform"` and `"fit_transform"` are called.

        `set_output` will set the output of all estimators in `transformer_list`.

        Parameters
        ----------
        transform : {"default", "pandas"}, default=None
            Configure output of `transform` and `fit_transform`.

            - `"default"`: Default output format of a transformer
            - `"pandas"`: DataFrame output
            - `None`: Transform configuration is unchanged

        Returns
        -------
        self : estimator instance
            Estimator instance.
        

## FeatureUnion.named_transformers#return {lead}
Use Bunch object to improve autocomplete

## FeatureUnion.get_params {doc}
Get parameters for this estimator.

        Returns the parameters given in the constructor as well as the
        estimators contained within the `transformer_list` of the
        `FeatureUnion`.

        Parameters
        ----------
        deep : bool, default=True
            If True, will return the parameters for this estimator and
            contained subobjects that are estimators.

        Returns
        -------
        params : mapping of string to any
            Parameter names mapped to their values.
        

## FeatureUnion.set_params {doc}
Set the parameters of this estimator.

        Valid parameter keys can be listed with ``get_params()``. Note that
        you can directly set the parameters of the estimators contained in
        `transformer_list`.

        Parameters
        ----------
        **kwargs : dict
            Parameters of this estimator or parameters of estimators contained
            in `transform_list`. Parameters of the transformers may be set
            using its name and the parameter name separated by a '__'.

        Returns
        -------
        self : object
            FeatureUnion class instance.
        

## FeatureUnion._validate_transformers#call:self._validate_names {lead}
validate names

## FeatureUnion._validate_transformers#for:t in transformers {lead}
validate estimators

## FeatureUnion._iter {doc}

        Generate (name, trans, weight) tuples excluding None and
        'drop' transformers.
        

## FeatureUnion.get_feature_names_out {doc}
Get output feature names for transformation.

        Parameters
        ----------
        input_features : array-like of str or None, default=None
            Input features.

        Returns
        -------
        feature_names_out : ndarray of str objects
            Transformed feature names.
        

## FeatureUnion.fit {doc}
Fit all transformers using X.

        Parameters
        ----------
        X : iterable or array-like, depending on transformers
            Input data, used to fit transformers.

        y : array-like of shape (n_samples, n_outputs), default=None
            Targets for supervised learning.

        **fit_params : dict, default=None
            Parameters to pass to the fit method of the estimator.

        Returns
        -------
        self : object
            FeatureUnion class instance.
        

## FeatureUnion.fit#if:not transformers/return {lead}
All transformers are None

## FeatureUnion.fit_transform {doc}
Fit all transformers, transform the data and concatenate results.

        Parameters
        ----------
        X : iterable or array-like, depending on transformers
            Input data to be transformed.

        y : array-like of shape (n_samples, n_outputs), default=None
            Targets for supervised learning.

        **fit_params : dict, default=None
            Parameters to pass to the fit method of the estimator.

        Returns
        -------
        X_t : array-like or sparse matrix of \
                shape (n_samples, sum_n_components)
            The `hstack` of results of transformers. `sum_n_components` is the
            sum of `n_components` (output dimension) over transformers.
        

## FeatureUnion.fit_transform#if:not results/return {lead}
All transformers are None

## FeatureUnion._parallel_func {doc}
Runs func in parallel on X and y

## FeatureUnion.transform {doc}
Transform X separately by each transformer, concatenate results.

        Parameters
        ----------
        X : iterable or array-like, depending on transformers
            Input data to be transformed.

        Returns
        -------
        X_t : array-like or sparse matrix of \
                shape (n_samples, sum_n_components)
            The `hstack` of results of transformers. `sum_n_components` is the
            sum of `n_components` (output dimension) over transformers.
        

## FeatureUnion.transform#if:not Xs/return {lead}
All transformers are None

## FeatureUnion.n_features_in_ {doc}
Number of features seen during :term:`fit`.

## FeatureUnion.n_features_in_#return {lead}
X is passed to all transformers so we just delegate to the first one

## FeatureUnion.feature_names_in_ {doc}
Names of features seen during :term:`fit`.

## FeatureUnion.feature_names_in_#return {lead}
X is passed to all transformers -- delegate to the first one

## FeatureUnion.__sklearn_is_fitted__#for:_, transformer, _ in self._iter() {lead}
Delegate whether feature union was fitted

## FeatureUnion.__getitem__ {doc}
Return transformer with name.
