---
style: numpy
---

## <module> {doc}

Soft Voting/Majority Rule classifier and Voting regressor.

This module contains:
 - A Soft Voting/Majority Rule classifier for classification estimators.
 - A Voting regressor for regression estimators.


## <module>#import:abc {lead}
Authors: Sebastian Raschka <se.raschka@gmail.com>,
         Gilles Louppe <g.louppe@gmail.com>,
         Ramil Nugmanov <stsouko@live.ru>
         Mohamed Ali Jamaoui <m.ali.jamaoui@gmail.com>

License: BSD 3 clause

## _BaseVoting {doc}
Base class for voting.

    Warning: This class should not be used directly. Use derived classes
    instead.
    

## _BaseVoting._weights_not_none {doc}
Get the weights of not `None` estimators.

## _BaseVoting._predict {doc}
Collect results from clf.predict calls.

## _BaseVoting.fit {doc}
Get common fit operations.

## _BaseVoting.fit#assign:est_iter {lead}
Uses 'drop' as placeholder for dropped estimators

## _BaseVoting.fit_transform {doc}
Return class labels or probabilities for each estimator.

        Return predictions for X for each estimator.

        Parameters
        ----------
        X : {array-like, sparse matrix, dataframe} of shape \
                (n_samples, n_features)
            Input samples.

        y : ndarray of shape (n_samples,), default=None
            Target values (None for unsupervised transformations).

        **fit_params : dict
            Additional fit parameters.

        Returns
        -------
        X_new : ndarray array of shape (n_samples, n_features_new)
            Transformed array.
        

## _BaseVoting.n_features_in_ {doc}
Number of features seen during :term:`fit`.

## _BaseVoting.n_features_in_#try {lead}
For consistency with other estimators we raise a AttributeError so
that hasattr() fails if the estimator isn't fitted.

## VotingClassifier.fit {doc}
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

            .. versionadded:: 0.18

        Returns
        -------
        self : object
            Returns the instance itself.
        

## VotingClassifier.predict {doc}
Predict class labels for X.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input samples.

        Returns
        -------
        maj : array-like of shape (n_samples,)
            Predicted class labels.
        

## VotingClassifier.predict#if:self.voting == "soft"/else {trail}
'hard' voting

## VotingClassifier._collect_probas {doc}
Collect results from clf.predict calls.

## VotingClassifier.predict_proba {doc}
Compute probabilities of possible outcomes for samples in X.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input samples.

        Returns
        -------
        avg : array-like of shape (n_samples, n_classes)
            Weighted average probability for each class per sample.
        

## VotingClassifier.transform {doc}
Return class labels or probabilities for X for each estimator.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training vectors, where `n_samples` is the number of samples and
            `n_features` is the number of features.

        Returns
        -------
        probabilities_or_labels
            If `voting='soft'` and `flatten_transform=True`:
                returns ndarray of shape (n_samples, n_classifiers * n_classes),
                being class probabilities calculated by each classifier.
            If `voting='soft' and `flatten_transform=False`:
                ndarray of shape (n_classifiers, n_samples, n_classes)
            If `voting='hard'`:
                ndarray of shape (n_samples, n_classifiers), being
                class labels predicted by each classifier.
        

## VotingClassifier.get_feature_names_out {doc}
Get output feature names for transformation.

        Parameters
        ----------
        input_features : array-like of str or None, default=None
            Not used, present here for API consistency by convention.

        Returns
        -------
        feature_names_out : ndarray of str objects
            Transformed feature names.
        

## VotingClassifier.get_feature_names_out#assign:n_classes {lead}
voting == "soft"

## VotingRegressor.fit {doc}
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
            Fitted estimator.
        

## VotingRegressor.predict {doc}
Predict regression target for X.

        The predicted regression target of an input sample is computed as the
        mean predicted regression targets of the estimators in the ensemble.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input samples.

        Returns
        -------
        y : ndarray of shape (n_samples,)
            The predicted values.
        

## VotingRegressor.transform {doc}
Return predictions for X for each estimator.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input samples.

        Returns
        -------
        predictions : ndarray of shape (n_samples, n_classifiers)
            Values predicted by each regressor.
        

## VotingRegressor.get_feature_names_out {doc}
Get output feature names for transformation.

        Parameters
        ----------
        input_features : array-like of str or None, default=None
            Not used, present here for API consistency by convention.

        Returns
        -------
        feature_names_out : ndarray of str objects
            Transformed feature names.
        
