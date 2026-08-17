---
style: numpy
---

## _estimator_has {lead}
Authors: Oliver Rausch   <rauscho@ethz.ch>
         Patrice Becker  <beckerp@ethz.ch>
License: BSD 3 clause

## _estimator_has {doc}
Check if `self.base_estimator_ `or `self.base_estimator_` has `attr`.

## SelfTrainingClassifier._parameter_constraints#key:base_estimator {lead}
We don't require `predic_proba` here to allow passing a meta-estimator
that only exposes `predict_proba` after fitting.

## SelfTrainingClassifier.fit {doc}

        Fit self-training classifier using `X`, `y` as training data.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Array representing the data.

        y : {array-like, sparse matrix} of shape (n_samples,)
            Array representing the labels. Unlabeled samples should have the
            label -1.

        Returns
        -------
        self : object
            Fitted estimator.
        

## SelfTrainingClassifier.fit#assign:X, y {lead}
we need row slicing support for sparce matrices, but costly finiteness check
can be delegated to the base estimator.

## SelfTrainingClassifier.fit#while:not np.all(has_label) and ( self.max_iter is None or self.n_iter_ < self.max_iter )/assign:prob {lead}
Predict on the unlabeled samples

## SelfTrainingClassifier.fit#while:not np.all(has_label) and ( self.max_iter is None or self.n_iter_ < self.max_iter )/if:self.criterion == "threshold" {lead}
Select new labeled samples

## SelfTrainingClassifier.fit#while:not np.all(has_label) and ( self.max_iter is None or self.n_iter_ < self.max_iter )/if:self.criterion == "threshold"/else/if:n_to_select == max_proba.shape[0]/else/assign:selected {lead}
NB these are indices, not a mask

## SelfTrainingClassifier.fit#while:not np.all(has_label) and ( self.max_iter is None or self.n_iter_ < self.max_iter )/assign:selected_full {lead}
Map selected indices into original array

## SelfTrainingClassifier.fit#while:not np.all(has_label) and ( self.max_iter is None or self.n_iter_ < self.max_iter )/assign:self.transduction_[selected_full] {lead}
Add newly labeled confident predictions to the dataset

## SelfTrainingClassifier.termination_condition_ {lead}
no changed labels

## SelfTrainingClassifier.predict {doc}
Predict the classes of `X`.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Array representing the data.

        Returns
        -------
        y : ndarray of shape (n_samples,)
            Array with predicted labels.
        

## SelfTrainingClassifier.predict_proba {doc}
Predict probability for each possible outcome.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Array representing the data.

        Returns
        -------
        y : ndarray of shape (n_samples, n_features)
            Array with prediction probabilities.
        

## SelfTrainingClassifier.decision_function {doc}
Call decision function of the `base_estimator`.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Array representing the data.

        Returns
        -------
        y : ndarray of shape (n_samples, n_features)
            Result of the decision function of the `base_estimator`.
        

## SelfTrainingClassifier.predict_log_proba {doc}
Predict log probability for each possible outcome.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Array representing the data.

        Returns
        -------
        y : ndarray of shape (n_samples, n_features)
            Array with log prediction probabilities.
        

## SelfTrainingClassifier.score {doc}
Call score on the `base_estimator`.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Array representing the data.

        y : array-like of shape (n_samples,)
            Array representing the labels.

        Returns
        -------
        score : float
            Result of calling score on the `base_estimator`.
        
