---
style: numpy
---

## <module> {doc}

Multiclass classification strategies
====================================

This module implements multiclass learning algorithms:
    - one-vs-the-rest / one-vs-all
    - one-vs-one
    - error correcting output codes

The estimators provided in this module are meta-estimators: they require a base
estimator to be provided in their constructor. For example, it is possible to
use these estimators to turn a binary classifier or a regressor into a
multiclass classifier. It is also possible to use these estimators with
multiclass estimators in the hope that their accuracy or runtime performance
improves.

All classifiers in scikit-learn implement multiclass classification; you
only need to use this module if you want to experiment with custom multiclass
strategies.

The one-vs-the-rest meta-classifier also implements a `predict_proba` method,
so long as such a method is implemented by the base classifier. This method
returns probabilities of class membership in both the single label and
multilabel case.  Note that in the multilabel case, probabilities are the
marginal probability that a given sample falls in the given class. As such, in
the multilabel case the sum of these probabilities over all possible labels
for a given sample *will not* sum to unity, as they do in the single label
case.


## <module>#import:array {lead}
Author: Mathieu Blondel <mathieu@mblondel.org>
Author: Hamzeh Alsalhi <93hamsal@gmail.com>

License: BSD 3 clause

## _fit_binary {doc}
Fit a single binary estimator.

## _partial_fit_binary {doc}
Partially fit a single binary estimator.

## _predict_binary {doc}
Make predictions using a single binary estimator.

## _predict_binary#try/except:(AttributeError, NotImplementedError)/assign:score {lead}
probabilities of the positive class

## _threshold_for_binary_predict {doc}
Threshold for predictions from binary estimator.

## _threshold_for_binary_predict#if:hasattr(estimator, "decision_function") and is_classifier(estimator)/else/return {lead}
predict_proba threshold

## _estimators_has {doc}
Check if self.estimator or self.estimators_[0] has attr.

    If `self.estimators_[0]` has the attr, then its safe to assume that other
    values has it too. This function is used together with `avaliable_if`.
    

## OneVsRestClassifier.fit {doc}
Fit underlying estimators.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Data.

        y : {array-like, sparse matrix} of shape (n_samples,) or (n_samples, n_classes)
            Multi-class targets. An indicator matrix turns on multilabel
            classification.

        Returns
        -------
        self : object
            Instance of fitted estimator.
        

## OneVsRestClassifier.label_binarizer_ {lead}
A sparse LabelBinarizer, with sparse_output=True, has been shown to
outperform or match a dense label binarizer in all cases and has also
resulted in less or equal memory consumption in the fit_ovr function
overall.

## OneVsRestClassifier.estimators_ {lead}
In cases where individual estimators are very fast to train setting
n_jobs > 1 in can results in slower performance due to the overhead
of spawning threads.  See joblib issue #112.

## OneVsRestClassifier.partial_fit {doc}
Partially fit underlying estimators.

        Should be used when memory is inefficient to train all data.
        Chunks of data can be passed in several iteration.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Data.

        y : {array-like, sparse matrix} of shape (n_samples,) or (n_samples, n_classes)
            Multi-class targets. An indicator matrix turns on multilabel
            classification.

        classes : array, shape (n_classes, )
            Classes across all calls to partial_fit.
            Can be obtained via `np.unique(y_all)`, where y_all is the
            target vector of the entire dataset.
            This argument is only required in the first call of partial_fit
            and can be omitted in the subsequent calls.

        Returns
        -------
        self : object
            Instance of partially fitted estimator.
        

## OneVsRestClassifier.partial_fit#if:_check_partial_fit_first_call(self, classes)/assign:self.label_binarizer_ {lead}
A sparse LabelBinarizer, with sparse_output=True, has been
shown to outperform or match a dense label binarizer in all
cases and has also resulted in less or equal memory consumption
in the fit_ovr function overall.

## OneVsRestClassifier.predict {doc}
Predict multi-class targets using underlying estimators.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Data.

        Returns
        -------
        y : {array-like, sparse matrix} of shape (n_samples,) or (n_samples, n_classes)
            Predicted multi-class targets.
        

## OneVsRestClassifier.predict_proba {doc}
Probability estimates.

        The returned estimates for all classes are ordered by label of classes.

        Note that in the multilabel case, each sample can have any number of
        labels. This returns the marginal probability that the given sample has
        the label in question. For example, it is entirely consistent that two
        labels both have a 90% probability of applying to a given sample.

        In the single label multiclass case, the rows of the returned matrix
        sum to 1.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Input data.

        Returns
        -------
        T : array-like of shape (n_samples, n_classes)
            Returns the probability of the sample for each class in the model,
            where classes are ordered as they are in `self.classes_`.
        

## OneVsRestClassifier.predict_proba#assign:Y {lead}
Y[i, j] gives the probability that sample i has the label j.
In the multi-label case, these are not disjoint.

## OneVsRestClassifier.predict_proba#if:len(self.estimators_) == 1/assign:Y {lead}
Only one estimator, but we still want to return probabilities
for two classes.

## OneVsRestClassifier.predict_proba#if:not self.multilabel_/assign:Y {lead}
Then, probabilities should be normalized to 1.

## OneVsRestClassifier.decision_function {doc}
Decision function for the OneVsRestClassifier.

        Return the distance of each sample from the decision boundary for each
        class. This can only be used with estimators which implement the
        `decision_function` method.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Input data.

        Returns
        -------
        T : array-like of shape (n_samples, n_classes) or (n_samples,) for \
            binary classification.
            Result of calling `decision_function` on the final estimator.

            .. versionchanged:: 0.19
                output shape changed to ``(n_samples,)`` to conform to
                scikit-learn conventions for binary classification.
        

## OneVsRestClassifier.multilabel_ {doc}
Whether this is a multilabel classifier.

## OneVsRestClassifier.n_classes_ {doc}
Number of classes.

## OneVsRestClassifier._more_tags {doc}
Indicate if wrapped estimator is using a precomputed Gram matrix

## _fit_ovo_binary {doc}
Fit a single binary estimator (one-vs-one).

## _partial_fit_ovo_binary {doc}
Partially fit a single binary estimator(one-vs-one).

## OneVsOneClassifier.fit {doc}
Fit underlying estimators.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Data.

        y : array-like of shape (n_samples,)
            Multi-class targets.

        Returns
        -------
        self : object
            The fitted underlying estimator.
        

## OneVsOneClassifier.fit#assign:X, y {lead}
We need to validate the data because we do a safe_indexing later.

## OneVsOneClassifier.partial_fit {doc}
Partially fit underlying estimators.

        Should be used when memory is inefficient to train all data. Chunks
        of data can be passed in several iteration, where the first call
        should have an array of all target variables.

        Parameters
        ----------
        X : {array-like, sparse matrix) of shape (n_samples, n_features)
            Data.

        y : array-like of shape (n_samples,)
            Multi-class targets.

        classes : array, shape (n_classes, )
            Classes across all calls to partial_fit.
            Can be obtained via `np.unique(y_all)`, where y_all is the
            target vector of the entire dataset.
            This argument is only required in the first call of partial_fit
            and can be omitted in the subsequent calls.

        Returns
        -------
        self : object
            The partially fitted underlying estimator.
        

## OneVsOneClassifier.predict {doc}
Estimate the best class label for each sample in X.

        This is implemented as ``argmax(decision_function(X), axis=1)`` which
        will return the label of the class with most votes by estimators
        predicting the outcome of a decision for each possible class pair.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Data.

        Returns
        -------
        y : numpy array of shape [n_samples]
            Predicted multi-class targets.
        

## OneVsOneClassifier.decision_function {doc}
Decision function for the OneVsOneClassifier.

        The decision values for the samples are computed by adding the
        normalized sum of pair-wise classification confidence levels to the
        votes in order to disambiguate between the decision values when the
        votes for all the classes are equal leading to a tie.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Input data.

        Returns
        -------
        Y : array-like of shape (n_samples, n_classes) or (n_samples,)
            Result of calling `decision_function` on the final estimator.

            .. versionchanged:: 0.19
                output shape changed to ``(n_samples,)`` to conform to
                scikit-learn conventions for binary classification.
        

## OneVsOneClassifier.n_classes_ {doc}
Number of classes.

## OneVsOneClassifier._more_tags {doc}
Indicate if wrapped estimator is using a precomputed Gram matrix

## OutputCodeClassifier.fit {doc}
Fit underlying estimators.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Data.

        y : array-like of shape (n_samples,)
            Multi-class targets.

        Returns
        -------
        self : object
            Returns a fitted instance of self.
        

## OutputCodeClassifier.code_book_ {lead}
FIXME: there are more elaborate methods than generating the codebook
randomly.

## OutputCodeClassifier.predict {doc}
Predict multi-class targets using underlying estimators.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Data.

        Returns
        -------
        y : ndarray of shape (n_samples,)
            Predicted multi-class targets.
        

## OutputCodeClassifier.predict#assign:Y {lead}
ArgKmin only accepts C-contiguous array. The aggregated predictions need to be
transposed. We therefore create a F-contiguous array to avoid a copy and have
a C-contiguous array after the transpose operation.
