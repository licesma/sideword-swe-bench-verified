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
Get the weights of not `None` estimators

## _BaseVoting._predict {doc}
Collect results from clf.predict calls. 

## _BaseVoting.fit {doc}

        common fit operations.
        

## _BaseVoting.get_params {doc}
 Get the parameters of the ensemble estimator

        Parameters
        ----------
        deep : bool
            Setting it to True gets the various estimators and the parameters
            of the estimators as well
        

## VotingClassifier.fit {doc}
 Fit the estimators.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            Training vectors, where n_samples is the number of samples and
            n_features is the number of features.

        y : array-like, shape (n_samples,)
            Target values.

        sample_weight : array-like, shape (n_samples,) or None
            Sample weights. If None, then samples are equally weighted.
            Note that this is supported only if all underlying estimators
            support sample weights.

        Returns
        -------
        self : object
        

## VotingClassifier.predict {doc}
 Predict class labels for X.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            The input samples.

        Returns
        -------
        maj : array-like, shape (n_samples,)
            Predicted class labels.
        

## VotingClassifier.predict#if:self.voting == 'soft'/else {trail}
'hard' voting

## VotingClassifier._collect_probas {doc}
Collect results from clf.predict calls. 

## VotingClassifier._predict_proba {doc}
Predict class probabilities for X in 'soft' voting 

## VotingClassifier.predict_proba {doc}
Compute probabilities of possible outcomes for samples in X.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            The input samples.

        Returns
        -------
        avg : array-like, shape (n_samples, n_classes)
            Weighted average probability for each class per sample.
        

## VotingClassifier.transform {doc}
Return class labels or probabilities for X for each estimator.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            Training vectors, where n_samples is the number of samples and
            n_features is the number of features.

        Returns
        -------
        probabilities_or_labels
            If `voting='soft'` and `flatten_transform=True`:
                returns array-like of shape (n_classifiers, n_samples *
                n_classes), being class probabilities calculated by each
                classifier.
            If `voting='soft' and `flatten_transform=False`:
                array-like of shape (n_classifiers, n_samples, n_classes)
            If `voting='hard'`:
                array-like of shape (n_samples, n_classifiers), being
                class labels predicted by each classifier.
        

## VotingRegressor.fit {doc}
 Fit the estimators.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            Training vectors, where n_samples is the number of samples and
            n_features is the number of features.

        y : array-like, shape (n_samples,)
            Target values.

        sample_weight : array-like, shape (n_samples,) or None
            Sample weights. If None, then samples are equally weighted.
            Note that this is supported only if all underlying estimators
            support sample weights.

        Returns
        -------
        self : object
        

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
        y : array of shape (n_samples,)
            The predicted values.
        

## VotingRegressor.transform {doc}
Return predictions for X for each estimator.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            The input samples.

        Returns
        -------
        predictions
            array-like of shape (n_samples, n_classifiers), being
            values predicted by each regressor.
        
