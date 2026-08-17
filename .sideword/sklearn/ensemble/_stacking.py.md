---
style: numpy
---

## <module> {doc}
Stacking classifier and regressor.

## <module>#import:abc {lead}
Authors: Guillaume Lemaitre <g.lemaitre58@gmail.com>
License: BSD 3 clause

## _estimator_has {doc}
Check if we can delegate a method to the underlying estimator.

    First, we check the first fitted final estimator if available, otherwise we
    check the unfitted final estimator.
    

## _BaseStacking {doc}
Base class for stacking method.

## _BaseStacking._concatenate_predictions {doc}
Concatenate the predictions of each first layer learner and
        possibly the input dataset `X`.

        If `X` is sparse and `self.passthrough` is False, the output of
        `transform` will be dense (the predictions). If `X` is sparse
        and `self.passthrough` is True, the output of `transform` will
        be sparse.

        This helper is in charge of ensuring the predictions are 2D arrays and
        it will drop one of the probability column when using probabilities
        in the binary case. Indeed, the p(y|c=0) = 1 - p(y|c=1)

        When `y` type is `"multilabel-indicator"`` and the method used is
        `predict_proba`, `preds` can be either a `ndarray` of shape
        `(n_samples, n_class)` or for some estimators a list of `ndarray`.
        This function will drop one of the probability column in this situation as well.
        

## _BaseStacking._concatenate_predictions#for:est_idx, preds in enumerate(predictions)/if:isinstance(preds, list)/for:pred in preds {lead}
`preds` is here a list of `n_targets` 2D ndarrays of
`n_classes` columns. The k-th column contains the
probabilities of the samples belonging the k-th class.

Since those probabilities must sum to one for each sample,
we can work with probabilities of `n_classes - 1` classes.
Hence we drop the first column.

## _BaseStacking._concatenate_predictions#for:est_idx, preds in enumerate(predictions)/if:isinstance(preds, list)/elif:preds.ndim == 1/call:X_meta.append {lead}
Some estimator return a 1D array for predictions
which must be 2-dimensional arrays.

## _BaseStacking._concatenate_predictions#for:est_idx, preds in enumerate(predictions)/if:isinstance(preds, list)/elif:self.stack_method_[est_idx] == "predict_proba" and len(self.classes_) == 2/call:X_meta.append {lead}
Remove the first column when using probabilities in
binary classification because both features `preds` are perfectly
collinear.

## _BaseStacking.fit {doc}
Fit the estimators.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training vectors, where `n_samples` is the number of samples and
            `n_features` is the number of features.

        y : array-like of shape (n_samples,)
            Target values.

        sample_weight : array-like of shape (n_samples,) or default=None
            Sample weights. If None, then samples are equally weighted.
            Note that this is supported only if all underlying estimators
            support sample weights.

            .. versionchanged:: 0.23
               when not None, `sample_weight` is passed to all underlying
               estimators

        Returns
        -------
        self : object
        

## _BaseStacking.fit#assign:names, all_estimators {lead}
all_estimators contains all estimators, the one to be fitted and the
'drop' string.

## _BaseStacking.fit#if:self.cv == "prefit"~1/else/assign:self.estimators_ {lead}
Fit the base estimators on the whole training data. Those
base estimators will be used in transform, predict, and
predict_proba. They are exposed publicly.

## _BaseStacking.fit#if:self.cv == "prefit"~2/assign:predictions {lead}
Generate predictions from prefit models

## _BaseStacking.fit#if:self.cv == "prefit"~2/else/assign:cv {lead}
To train the meta-classifier using the most data as possible, we use
a cross-validation to obtain the output of the stacked estimators.
To ensure that the data provided to each estimator are the same,
we need to set the random state of the cv if there is one and we
need to take a copy.

## _BaseStacking.fit#assign:self.stack_method_~2 {lead}
Only not None or not 'drop' estimators will be used in transform.
Remove the None from the method as well.

## _BaseStacking.n_features_in_ {doc}
Number of features seen during :term:`fit`.

## _BaseStacking._transform {doc}
Concatenate and return the predictions of the estimators.

## _BaseStacking.get_feature_names_out {doc}
Get output feature names for transformation.

        Parameters
        ----------
        input_features : array-like of str or None, default=None
            Input features. The input feature names are only used when `passthrough` is
            `True`.

            - If `input_features` is `None`, then `feature_names_in_` is
              used as feature names in. If `feature_names_in_` is not defined,
              then names are generated: `[x0, x1, ..., x(n_features_in_ - 1)]`.
            - If `input_features` is an array-like, then `input_features` must
              match `feature_names_in_` if `feature_names_in_` is defined.

            If `passthrough` is `False`, then only the names of `estimators` are used
            to generate the output feature names.

        Returns
        -------
        feature_names_out : ndarray of str objects
            Transformed feature names.
        

## _BaseStacking.predict {doc}
Predict target for X.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training vectors, where `n_samples` is the number of samples and
            `n_features` is the number of features.

        **predict_params : dict of str -> obj
            Parameters to the `predict` called by the `final_estimator`. Note
            that this may be used to return uncertainties from some estimators
            with `return_std` or `return_cov`. Be aware that it will only
            accounts for uncertainty in the final estimator.

        Returns
        -------
        y_pred : ndarray of shape (n_samples,) or (n_samples, n_output)
            Predicted targets.
        

## _BaseStacking._sk_visual_block_with_final_estimator#assign:final_block {lead}
final estimator is wrapped in a parallel block to show the label:
'final_estimator' in the html repr

## StackingClassifier._validate_estimators {doc}
Overload the method of `_BaseHeterogeneousEnsemble` to be more
        lenient towards the type of `estimators`.

        Regressors can be accepted for some cases such as ordinal regression.
        

## StackingClassifier.fit {doc}
Fit the estimators.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training vectors, where `n_samples` is the number of samples and
            `n_features` is the number of features.

        y : array-like of shape (n_samples,)
            Target values. Note that `y` will be internally encoded in
            numerically increasing order or lexicographic order. If the order
            matter (e.g. for ordinal regression), one should numerically encode
            the target `y` before calling :term:`fit`.

        sample_weight : array-like of shape (n_samples,), default=None
            Sample weights. If None, then samples are equally weighted.
            Note that this is supported only if all underlying estimators
            support sample weights.

        Returns
        -------
        self : object
            Returns a fitted instance of estimator.
        

## StackingClassifier.predict {doc}
Predict target for X.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training vectors, where `n_samples` is the number of samples and
            `n_features` is the number of features.

        **predict_params : dict of str -> obj
            Parameters to the `predict` called by the `final_estimator`. Note
            that this may be used to return uncertainties from some estimators
            with `return_std` or `return_cov`. Be aware that it will only
            accounts for uncertainty in the final estimator.

        Returns
        -------
        y_pred : ndarray of shape (n_samples,) or (n_samples, n_output)
            Predicted targets.
        

## StackingClassifier.predict#if:isinstance(self._label_encoder, list)/assign:y_pred {lead}
Handle the multilabel-indicator case

## StackingClassifier.predict_proba {doc}
Predict class probabilities for `X` using the final estimator.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training vectors, where `n_samples` is the number of samples and
            `n_features` is the number of features.

        Returns
        -------
        probabilities : ndarray of shape (n_samples, n_classes) or \
            list of ndarray of shape (n_output,)
            The class probabilities of the input samples.
        

## StackingClassifier.predict_proba#if:isinstance(self._label_encoder, list)/assign:y_pred {lead}
Handle the multilabel-indicator cases

## StackingClassifier.decision_function {doc}
Decision function for samples in `X` using the final estimator.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training vectors, where `n_samples` is the number of samples and
            `n_features` is the number of features.

        Returns
        -------
        decisions : ndarray of shape (n_samples,), (n_samples, n_classes), \
            or (n_samples, n_classes * (n_classes-1) / 2)
            The decision function computed the final estimator.
        

## StackingClassifier.transform {doc}
Return class labels or probabilities for X for each estimator.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training vectors, where `n_samples` is the number of samples and
            `n_features` is the number of features.

        Returns
        -------
        y_preds : ndarray of shape (n_samples, n_estimators) or \
                (n_samples, n_classes * n_estimators)
            Prediction outputs for each estimator.
        

## StackingClassifier._sk_visual_block_#if:self.final_estimator is None {lead}
If final_estimator's default changes then this should be
updated.

## StackingRegressor.fit {doc}
Fit the estimators.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training vectors, where `n_samples` is the number of samples and
            `n_features` is the number of features.

        y : array-like of shape (n_samples,)
            Target values.

        sample_weight : array-like of shape (n_samples,), default=None
            Sample weights. If None, then samples are equally weighted.
            Note that this is supported only if all underlying estimators
            support sample weights.

        Returns
        -------
        self : object
            Returns a fitted instance.
        

## StackingRegressor.transform {doc}
Return the predictions for X for each estimator.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training vectors, where `n_samples` is the number of samples and
            `n_features` is the number of features.

        Returns
        -------
        y_preds : ndarray of shape (n_samples, n_estimators)
            Prediction outputs for each estimator.
        

## StackingRegressor._sk_visual_block_#if:self.final_estimator is None {lead}
If final_estimator's default changes then this should be
updated.
