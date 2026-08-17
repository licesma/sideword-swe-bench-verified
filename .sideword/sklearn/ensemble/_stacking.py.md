---
style: numpy
---

## <module> {doc}
Stacking classifier and regressor.

## <module>#import:abc {lead}
Authors: Guillaume Lemaitre <g.lemaitre58@gmail.com>
License: BSD 3 clause

## _BaseStacking {doc}
Base class for stacking method.

## _BaseStacking.get_params {doc}
Get the parameters of the stacking estimator.

        Parameters
        ----------
        deep : bool
            Setting it to True gets the various classifiers and the parameters
            of the classifiers as well.
        

## _BaseStacking._concatenate_predictions {doc}
Concatenate the predictions of each first layer learner.

        This helper is in charge of ensuring the preditions are 2D arrays and
        it will drop one of the probability column when using probabilities
        in the binary case. Indeed, the p(y|c=0) = 1 - p(y|c=1)
        

## _BaseStacking._concatenate_predictions#for:est_idx, preds in enumerate(predictions)/if:preds.ndim == 1 {lead}
case where the the estimator returned a 1D array

## _BaseStacking._concatenate_predictions#for:est_idx, preds in enumerate(predictions)/if:preds.ndim == 1/else/if:self.stack_method_[est_idx] == 'predict_proba' and len(self.classes_) == 2/call:X_meta.append {lead}
Remove the first column when using probabilities in
binary classification because both features are perfectly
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

        sample_weight : array-like of shape (n_samples,) or None
            Sample weights. If None, then samples are equally weighted.
            Note that this is supported only if all underlying estimators
            support sample weights.

        Returns
        -------
        self : object
        

## _BaseStacking.fit#assign:names, all_estimators {lead}
all_estimators contains all estimators, the one to be fitted and the
'drop' string.

## _BaseStacking.estimators_ {lead}
Fit the base estimators on the whole training data. Those
base estimators will be used in transform, predict, and
predict_proba. They are exposed publicly.

## _BaseStacking.fit#assign:cv {lead~1}
To train the meta-classifier using the most data as possible, we use
a cross-validation to obtain the output of the stacked estimators.

## _BaseStacking.fit#assign:cv {lead~2}
To ensure that the data provided to each estimator are the same, we
need to set the random state of the cv if there is one and we need to
take a copy.

## _BaseStacking.fit#assign:self.stack_method_~2 {lead}
Only not None or not 'drop' estimators will be used in transform.
Remove the None from the method as well.

## _BaseStacking._transform {doc}
Concatenate and return the predictions of the estimators.

## _BaseStacking.predict {doc}
Predict target for X.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training vectors, where n_samples is the number of samples and
            n_features is the number of features.

        **predict_params : dict of str -> obj
            Parameters to the `predict` called by the `final_estimator`. Note
            that this may be used to return uncertainties from some estimators
            with `return_std` or `return_cov`. Be aware that it will only
            accounts for uncertainty in the final estimator.

        Returns
        -------
        y_pred : ndarray of shape (n_samples,) or (n_samples, n_output)
            Predicted targets.
        

## StackingClassifier.fit {doc}
Fit the estimators.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training vectors, where `n_samples` is the number of samples and
            `n_features` is the number of features.

        y : array-like of shape (n_samples,)
            Target values.

        sample_weight : array-like of shape (n_samples,) or None
            Sample weights. If None, then samples are equally weighted.
            Note that this is supported only if all underlying estimators
            support sample weights.

        Returns
        -------
        self : object
        

## StackingClassifier.predict {doc}
Predict target for X.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training vectors, where n_samples is the number of samples and
            n_features is the number of features.

        **predict_params : dict of str -> obj
            Parameters to the `predict` called by the `final_estimator`. Note
            that this may be used to return uncertainties from some estimators
            with `return_std` or `return_cov`. Be aware that it will only
            accounts for uncertainty in the final estimator.

        Returns
        -------
        y_pred : ndarray of shape (n_samples,) or (n_samples, n_output)
            Predicted targets.
        

## StackingClassifier.predict_proba {doc}
Predict class probabilities for X using
        `final_estimator_.predict_proba`.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training vectors, where n_samples is the number of samples and
            n_features is the number of features.

        Returns
        -------
        probabilities : ndarray of shape (n_samples, n_classes) or \
            list of ndarray of shape (n_output,)
            The class probabilities of the input samples.
        

## StackingClassifier.decision_function {doc}
Predict decision function for samples in X using
        `final_estimator_.decision_function`.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training vectors, where n_samples is the number of samples and
            n_features is the number of features.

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
        

## StackingRegressor.fit {doc}
Fit the estimators.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training vectors, where n_samples is the number of samples and
            n_features is the number of features.

        y : array-like of shape (n_samples,)
            Target values.

        sample_weight : array-like of shape (n_samples,) or None
            Sample weights. If None, then samples are equally weighted.
            Note that this is supported only if all underlying estimators
            support sample weights.

        Returns
        -------
        self : object
        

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
        
