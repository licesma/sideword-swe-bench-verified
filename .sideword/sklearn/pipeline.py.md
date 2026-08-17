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

## Pipeline._required_parameters {lead}
BaseEstimator interface

## Pipeline.get_params {doc}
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
        

## Pipeline.set_params {doc}
Set the parameters of this estimator.

        Valid parameter keys can be listed with ``get_params()``.

        Returns
        -------
        self
        

## Pipeline._validate_steps#call:self._validate_names {lead}
validate names

## Pipeline._validate_steps#assign:transformers {lead}
validate estimators

## Pipeline._validate_steps#if:estimator is not None and estimator != 'passthrough' and not hasattr(estimator, "fit") {lead}
We allow last estimator to be None as an identity transformation

## Pipeline._iter {doc}

        Generate (idx, (name, trans)) tuples from self.steps

        When filter_passthrough is True, 'passthrough' and None transformers
        are filtered out.
        

## Pipeline.__len__ {doc}

        Returns the length of the Pipeline
        

## Pipeline.__getitem__ {doc}
Returns a sub-pipeline or a single esimtator in the pipeline

        Indexing with an integer will return an estimator; using a slice
        returns another Pipeline instance which copies a slice of this
        Pipeline. This copy is shallow: modifying (or fitting) estimators in
        the sub-pipeline will affect the larger pipeline and vice-versa.
        However, replacing a value in `step` will not affect a copy.
        

## Pipeline.__getitem__#try/except:TypeError/return {lead}
Not an int, try get step by name

## Pipeline.named_steps#return {lead}
Use Bunch object to improve autocomplete

## Pipeline._fit {lead}
Estimator interface

## Pipeline._fit#assign:self.steps {lead}
shallow copy of steps - this should really be steps_

## Pipeline._fit#assign:memory {lead}
Setup the memory

## Pipeline._fit#for:(step_idx, name, transformer) in self._iter(with_final=False, filter_passthrough=False)/if:hasattr(memory, 'location')/if:memory.location is None {lead}
joblib >= 0.12

## Pipeline._fit#for:(step_idx, name, transformer) in self._iter(with_final=False, filter_passthrough=False)/if:hasattr(memory, 'location')/if:memory.location is None/assign:cloned_transformer {lead}
we do not clone when caching is disabled to
preserve backward compatibility

## Pipeline._fit#for:(step_idx, name, transformer) in self._iter(with_final=False, filter_passthrough=False)/if:hasattr(memory, 'location')/elif:hasattr(memory, 'cachedir')/if:memory.cachedir is None {lead}
joblib < 0.11

## Pipeline._fit#for:(step_idx, name, transformer) in self._iter(with_final=False, filter_passthrough=False)/if:hasattr(memory, 'location')/elif:hasattr(memory, 'cachedir')/if:memory.cachedir is None/assign:cloned_transformer {lead}
we do not clone when caching is disabled to
preserve backward compatibility

## Pipeline._fit#for:(step_idx, name, transformer) in self._iter(with_final=False, filter_passthrough=False)/assign:X, fitted_transformer {lead}
Fit or load from cache the current transfomer

## Pipeline._fit#for:(step_idx, name, transformer) in self._iter(with_final=False, filter_passthrough=False)/assign:self.steps[step_idx] {lead}
Replace the transformer of the step with the fitted
transformer. This is necessary when loading the transformer
from the cache.

## Pipeline.fit {doc}
Fit the model

        Fit all the transforms one after the other and transform the
        data, then fit the transformed data using the final estimator.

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
        self : Pipeline
            This estimator
        

## Pipeline.fit_transform {doc}
Fit the model and transform with the final estimator

        Fits all the transforms one after the other and transforms the
        data, then uses fit_transform on transformed data with the final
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
        Xt : array-like, shape = [n_samples, n_transformed_features]
            Transformed samples
        

## Pipeline.predict {doc}
Apply transforms to the data, and predict with the final estimator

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

        Returns
        -------
        y_pred : array-like
        

## Pipeline.fit_predict {doc}
Applies fit_predict of last step in pipeline after transforms.

        Applies fit_transforms of a pipeline to the data, followed by the
        fit_predict method of the final estimator in the pipeline. Valid
        only if the final estimator implements fit_predict.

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
        y_pred : array-like
        

## Pipeline.predict_proba {doc}
Apply transforms, and predict_proba of the final estimator

        Parameters
        ----------
        X : iterable
            Data to predict on. Must fulfill input requirements of first step
            of the pipeline.

        Returns
        -------
        y_proba : array-like, shape = [n_samples, n_classes]
        

## Pipeline.decision_function {doc}
Apply transforms, and decision_function of the final estimator

        Parameters
        ----------
        X : iterable
            Data to predict on. Must fulfill input requirements of first step
            of the pipeline.

        Returns
        -------
        y_score : array-like, shape = [n_samples, n_classes]
        

## Pipeline.score_samples {doc}
Apply transforms, and score_samples of the final estimator.

        Parameters
        ----------
        X : iterable
            Data to predict on. Must fulfill input requirements of first step
            of the pipeline.

        Returns
        -------
        y_score : ndarray, shape (n_samples,)
        

## Pipeline.predict_log_proba {doc}
Apply transforms, and predict_log_proba of the final estimator

        Parameters
        ----------
        X : iterable
            Data to predict on. Must fulfill input requirements of first step
            of the pipeline.

        Returns
        -------
        y_score : array-like, shape = [n_samples, n_classes]
        

## Pipeline.transform {doc}
Apply transforms, and transform with the final estimator

        This also works where final estimator is ``None``: all prior
        transformations are applied.

        Parameters
        ----------
        X : iterable
            Data to transform. Must fulfill input requirements of first step
            of the pipeline.

        Returns
        -------
        Xt : array-like, shape = [n_samples, n_transformed_features]
        

## Pipeline.transform#if:self._final_estimator != 'passthrough' {lead}
_final_estimator is None or has transform, otherwise attribute error
XXX: Handling the None case means we can't use if_delegate_has_method

## Pipeline.inverse_transform {doc}
Apply inverse transformations in reverse order

        All estimators in the pipeline must support ``inverse_transform``.

        Parameters
        ----------
        Xt : array-like, shape = [n_samples, n_transformed_features]
            Data samples, where ``n_samples`` is the number of samples and
            ``n_features`` is the number of features. Must fulfill
            input requirements of last step of pipeline's
            ``inverse_transform`` method.

        Returns
        -------
        Xt : array-like, shape = [n_samples, n_features]
        

## Pipeline.inverse_transform#for:_, _, transform in self._iter() {lead}
raise AttributeError if necessary for hasattr behaviour
XXX: Handling the None case means we can't use if_delegate_has_method

## Pipeline.score {doc}
Apply transforms, and score with the final estimator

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
        

## Pipeline._pairwise#return {lead}
check if first estimator expects pairwise input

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
    

## FeatureUnion.get_params {doc}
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
        

## FeatureUnion.set_params {doc}
Set the parameters of this estimator.

        Valid parameter keys can be listed with ``get_params()``.

        Returns
        -------
        self
        

## FeatureUnion._validate_transformers#call:self._validate_names {lead}
validate names

## FeatureUnion._validate_transformers#for:t in transformers {lead}
validate estimators

## FeatureUnion._iter {doc}

        Generate (name, trans, weight) tuples excluding None and
        'drop' transformers.
        

## FeatureUnion.get_feature_names {doc}
Get feature names from all transformers.

        Returns
        -------
        feature_names : list of strings
            Names of the features produced by transform.
        

## FeatureUnion.fit {doc}
Fit all transformers using X.

        Parameters
        ----------
        X : iterable or array-like, depending on transformers
            Input data, used to fit transformers.

        y : array-like, shape (n_samples, ...), optional
            Targets for supervised learning.

        Returns
        -------
        self : FeatureUnion
            This estimator
        

## FeatureUnion.fit#if:not transformers/return {lead}
All transformers are None

## FeatureUnion.fit_transform {doc}
Fit all transformers, transform the data and concatenate results.

        Parameters
        ----------
        X : iterable or array-like, depending on transformers
            Input data to be transformed.

        y : array-like, shape (n_samples, ...), optional
            Targets for supervised learning.

        Returns
        -------
        X_t : array-like or sparse matrix, shape (n_samples, sum_n_components)
            hstack of results of transformers. sum_n_components is the
            sum of n_components (output dimension) over transformers.
        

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
        X_t : array-like or sparse matrix, shape (n_samples, sum_n_components)
            hstack of results of transformers. sum_n_components is the
            sum of n_components (output dimension) over transformers.
        

## FeatureUnion.transform#if:not Xs/return {lead}
All transformers are None

## make_union#if:kwargs/raise:TypeError {lead}
We do not currently support `transformer_weights` as we may want to
change its type spec in make_union
