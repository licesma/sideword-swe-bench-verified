---
style: numpy
---

## <module> {doc}
Weight Boosting.

This module contains weight boosting estimators for both classification and
regression.

The module structure is the following:

- The `BaseWeightBoosting` base class implements a common ``fit`` method
  for all the estimators in the module. Regression and classification
  only differ from each other in the loss function that is optimized.

- :class:`~sklearn.ensemble.AdaBoostClassifier` implements adaptive boosting
  (AdaBoost-SAMME) for classification problems.

- :class:`~sklearn.ensemble.AdaBoostRegressor` implements adaptive boosting
  (AdaBoost.R2) for regression problems.


## <module>#import:abc {lead}
Authors: Noel Dawe <noel@dawe.me>
         Gilles Louppe <g.louppe@gmail.com>
         Hamzeh Alsalhi <ha258@cornell.edu>
         Arnaud Joly <arnaud.v.joly@gmail.com>

License: BSD 3 clause

## BaseWeightBoosting {doc}
Base class for AdaBoost estimators.

    Warning: This class should not be used directly. Use derived classes
    instead.
    

## BaseWeightBoosting._check_X#return {lead}
Only called to validate X in non-fit methods, therefore reset=False

## BaseWeightBoosting.fit {doc}
Build a boosted classifier/regressor from the training set (X, y).

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The training input samples. Sparse matrix can be CSC, CSR, COO,
            DOK, or LIL. COO, DOK, and LIL are converted to CSR.

        y : array-like of shape (n_samples,)
            The target values.

        sample_weight : array-like of shape (n_samples,), default=None
            Sample weights. If None, the sample weights are initialized to
            1 / n_samples.

        Returns
        -------
        self : object
            Fitted estimator.
        

## BaseWeightBoosting.fit#call:self._validate_estimator {lead}
Check parameters

## BaseWeightBoosting.estimators_ {lead}
Clear any previous fit results

## BaseWeightBoosting.fit#assign:random_state {lead}
Initialization of the random number instance that will be used to
generate a seed at each iteration

## BaseWeightBoosting.fit#for:iboost in range(self.n_estimators)/assign:sample_weight {lead}
avoid extremely small sample weight, for details see issue #20320

## BaseWeightBoosting.fit#for:iboost in range(self.n_estimators)/assign:sample_weight[zero_weight_mask] {lead}
do not clip sample weights that were exactly zero originally

## BaseWeightBoosting.fit#for:iboost in range(self.n_estimators)/assign:sample_weight, estimator_weight, estimator_error {lead}
Boosting step

## BaseWeightBoosting.fit#for:iboost in range(self.n_estimators)/if:sample_weight is None {lead}
Early termination

## BaseWeightBoosting.fit#for:iboost in range(self.n_estimators)/if:estimator_error == 0 {lead}
Stop if error is zero

## BaseWeightBoosting.fit#for:iboost in range(self.n_estimators)/if:sample_weight_sum <= 0 {lead}
Stop if the sum of sample weights has become non-positive

## BaseWeightBoosting.fit#for:iboost in range(self.n_estimators)/if:iboost < self.n_estimators - 1/assign:sample_weight {lead}
Normalize

## BaseWeightBoosting._boost {doc}
Implement a single boost.

        Warning: This method needs to be overridden by subclasses.

        Parameters
        ----------
        iboost : int
            The index of the current boost iteration.

        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The training input samples. Sparse matrix can be CSC, CSR, COO,
            DOK, or LIL. COO, DOK, and LIL are converted to CSR.

        y : array-like of shape (n_samples,)
            The target values (class labels).

        sample_weight : array-like of shape (n_samples,)
            The current sample weights.

        random_state : RandomState
            The current random number generator

        Returns
        -------
        sample_weight : array-like of shape (n_samples,) or None
            The reweighted sample weights.
            If None then boosting has terminated early.

        estimator_weight : float
            The weight for the current boost.
            If None then boosting has terminated early.

        error : float
            The classification error for the current boost.
            If None then boosting has terminated early.
        

## BaseWeightBoosting.staged_score {doc}
Return staged scores for X, y.

        This generator method yields the ensemble score after each iteration of
        boosting and therefore allows monitoring, such as to determine the
        score on a test set after each boost.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The training input samples. Sparse matrix can be CSC, CSR, COO,
            DOK, or LIL. COO, DOK, and LIL are converted to CSR.

        y : array-like of shape (n_samples,)
            Labels for X.

        sample_weight : array-like of shape (n_samples,), default=None
            Sample weights.

        Yields
        ------
        z : float
        

## BaseWeightBoosting.feature_importances_ {doc}
The impurity-based feature importances.

        The higher, the more important the feature.
        The importance of a feature is computed as the (normalized)
        total reduction of the criterion brought by that feature.  It is also
        known as the Gini importance.

        Warning: impurity-based feature importances can be misleading for
        high cardinality features (many unique values). See
        :func:`sklearn.inspection.permutation_importance` as an alternative.

        Returns
        -------
        feature_importances_ : ndarray of shape (n_features,)
            The feature importances.
        

## _samme_proba {doc}
Calculate algorithm 4, step 2, equation c) of Zhu et al [1].

    References
    ----------
    .. [1] J. Zhu, H. Zou, S. Rosset, T. Hastie, "Multi-class AdaBoost", 2009.

    

## _samme_proba#call:np.clip {lead}
Displace zero probabilities so the log is defined.
Also fix negative elements which may occur with
negative sample weights.

## AdaBoostClassifier._validate_estimator {doc}
Check the estimator and set the estimator_ attribute.

## AdaBoostClassifier._validate_estimator#if:self.algorithm == "SAMME.R" {lead}
 SAMME-R requires predict_proba-enabled base estimators

## AdaBoostClassifier._boost {doc}
Implement a single boost.

        Perform a single boost according to the real multi-class SAMME.R
        algorithm or to the discrete SAMME algorithm and return the updated
        sample weights.

        Parameters
        ----------
        iboost : int
            The index of the current boost iteration.

        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The training input samples.

        y : array-like of shape (n_samples,)
            The target values (class labels).

        sample_weight : array-like of shape (n_samples,)
            The current sample weights.

        random_state : RandomState instance
            The RandomState instance used if the base estimator accepts a
            `random_state` attribute.

        Returns
        -------
        sample_weight : array-like of shape (n_samples,) or None
            The reweighted sample weights.
            If None then boosting has terminated early.

        estimator_weight : float
            The weight for the current boost.
            If None then boosting has terminated early.

        estimator_error : float
            The classification error for the current boost.
            If None then boosting has terminated early.
        

## AdaBoostClassifier._boost#if:self.algorithm == "SAMME.R"/else {trail}
elif self.algorithm == "SAMME":

## AdaBoostClassifier._boost_real {doc}
Implement a single boost using the SAMME.R real algorithm.

## AdaBoostClassifier._boost_real#assign:incorrect {lead}
Instances incorrectly classified

## AdaBoostClassifier._boost_real#assign:estimator_error {lead}
Error fraction

## AdaBoostClassifier._boost_real#if:estimator_error <= 0 {lead}
Stop if classification is perfect

## AdaBoostClassifier._boost_real#assign:n_classes {lead}
Construct y coding as described in Zhu et al [2]:

   y_k = 1 if c == k else -1 / (K - 1)

where K == n_classes_ and c, k in [0, K) are indices along the second
axis of the y coding with c being the index corresponding to the true
class label.

## AdaBoostClassifier._boost_real#assign:proba {lead}
Displace zero probabilities so the log is defined.
Also fix negative elements which may occur with
negative sample weights.

## AdaBoostClassifier._boost_real#assign:proba {trail}
alias for readability

## AdaBoostClassifier._boost_real#assign:estimator_weight {lead}
Boost weight using multi-class AdaBoost SAMME.R alg

## AdaBoostClassifier._boost_real#if:not iboost == self.n_estimators - 1 {lead}
Only boost the weights if it will fit again

## AdaBoostClassifier._boost_real#if:not iboost == self.n_estimators - 1/assign:sample_weight {lead}
Only boost positive weights

## AdaBoostClassifier._boost_discrete {doc}
Implement a single boost using the SAMME discrete algorithm.

## AdaBoostClassifier._boost_discrete#assign:incorrect {lead}
Instances incorrectly classified

## AdaBoostClassifier._boost_discrete#assign:estimator_error {lead}
Error fraction

## AdaBoostClassifier._boost_discrete#if:estimator_error <= 0 {lead}
Stop if classification is perfect

## AdaBoostClassifier._boost_discrete#if:estimator_error >= 1.0 - (1.0 / n_classes) {lead}
Stop if the error is at least as bad as random guessing

## AdaBoostClassifier._boost_discrete#assign:estimator_weight {lead}
Boost weight using multi-class AdaBoost SAMME alg

## AdaBoostClassifier._boost_discrete#if:not iboost == self.n_estimators - 1 {lead}
Only boost the weights if it will fit again

## AdaBoostClassifier._boost_discrete#if:not iboost == self.n_estimators - 1/assign:sample_weight {lead}
Only boost positive weights

## AdaBoostClassifier.predict {doc}
Predict classes for X.

        The predicted class of an input sample is computed as the weighted mean
        prediction of the classifiers in the ensemble.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The training input samples. Sparse matrix can be CSC, CSR, COO,
            DOK, or LIL. COO, DOK, and LIL are converted to CSR.

        Returns
        -------
        y : ndarray of shape (n_samples,)
            The predicted classes.
        

## AdaBoostClassifier.staged_predict {doc}
Return staged predictions for X.

        The predicted class of an input sample is computed as the weighted mean
        prediction of the classifiers in the ensemble.

        This generator method yields the ensemble prediction after each
        iteration of boosting and therefore allows monitoring, such as to
        determine the prediction on a test set after each boost.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The input samples. Sparse matrix can be CSC, CSR, COO,
            DOK, or LIL. COO, DOK, and LIL are converted to CSR.

        Yields
        ------
        y : generator of ndarray of shape (n_samples,)
            The predicted classes.
        

## AdaBoostClassifier.decision_function {doc}
Compute the decision function of ``X``.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The training input samples. Sparse matrix can be CSC, CSR, COO,
            DOK, or LIL. COO, DOK, and LIL are converted to CSR.

        Returns
        -------
        score : ndarray of shape of (n_samples, k)
            The decision function of the input samples. The order of
            outputs is the same of that of the :term:`classes_` attribute.
            Binary classification is a special cases with ``k == 1``,
            otherwise ``k==n_classes``. For binary classification,
            values closer to -1 or 1 mean more like the first or second
            class in ``classes_``, respectively.
        

## AdaBoostClassifier.decision_function#if:self.algorithm == "SAMME.R"/assign:pred {lead}
The weights are all 1. for SAMME.R

## AdaBoostClassifier.decision_function#if:self.algorithm == "SAMME.R"/else {trail}
self.algorithm == "SAMME"

## AdaBoostClassifier.staged_decision_function {doc}
Compute decision function of ``X`` for each boosting iteration.

        This method allows monitoring (i.e. determine error on testing set)
        after each boosting iteration.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The training input samples. Sparse matrix can be CSC, CSR, COO,
            DOK, or LIL. COO, DOK, and LIL are converted to CSR.

        Yields
        ------
        score : generator of ndarray of shape (n_samples, k)
            The decision function of the input samples. The order of
            outputs is the same of that of the :term:`classes_` attribute.
            Binary classification is a special cases with ``k == 1``,
            otherwise ``k==n_classes``. For binary classification,
            values closer to -1 or 1 mean more like the first or second
            class in ``classes_``, respectively.
        

## AdaBoostClassifier.staged_decision_function#for:weight, estimator in zip(self.estimator_weights_, self.estimators_)/if:self.algorithm == "SAMME.R"/assign:current_pred {lead}
The weights are all 1. for SAMME.R

## AdaBoostClassifier.staged_decision_function#for:weight, estimator in zip(self.estimator_weights_, self.estimators_)/if:self.algorithm == "SAMME.R"/else {trail}
elif self.algorithm == "SAMME":

## AdaBoostClassifier._compute_proba_from_decision {doc}
Compute probabilities from the decision function.

        This is based eq. (4) of [1] where:
            p(y=c|X) = exp((1 / K-1) f_c(X)) / sum_k(exp((1 / K-1) f_k(X)))
                     = softmax((1 / K-1) * f(X))

        References
        ----------
        .. [1] J. Zhu, H. Zou, S. Rosset, T. Hastie, "Multi-class AdaBoost",
               2009.
        

## AdaBoostClassifier.predict_proba {doc}
Predict class probabilities for X.

        The predicted class probabilities of an input sample is computed as
        the weighted mean predicted class probabilities of the classifiers
        in the ensemble.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The training input samples. Sparse matrix can be CSC, CSR, COO,
            DOK, or LIL. COO, DOK, and LIL are converted to CSR.

        Returns
        -------
        p : ndarray of shape (n_samples, n_classes)
            The class probabilities of the input samples. The order of
            outputs is the same of that of the :term:`classes_` attribute.
        

## AdaBoostClassifier.staged_predict_proba {doc}
Predict class probabilities for X.

        The predicted class probabilities of an input sample is computed as
        the weighted mean predicted class probabilities of the classifiers
        in the ensemble.

        This generator method yields the ensemble predicted class probabilities
        after each iteration of boosting and therefore allows monitoring, such
        as to determine the predicted class probabilities on a test set after
        each boost.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The training input samples. Sparse matrix can be CSC, CSR, COO,
            DOK, or LIL. COO, DOK, and LIL are converted to CSR.

        Yields
        ------
        p : generator of ndarray of shape (n_samples,)
            The class probabilities of the input samples. The order of
            outputs is the same of that of the :term:`classes_` attribute.
        

## AdaBoostClassifier.predict_log_proba {doc}
Predict class log-probabilities for X.

        The predicted class log-probabilities of an input sample is computed as
        the weighted mean predicted class log-probabilities of the classifiers
        in the ensemble.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The training input samples. Sparse matrix can be CSC, CSR, COO,
            DOK, or LIL. COO, DOK, and LIL are converted to CSR.

        Returns
        -------
        p : ndarray of shape (n_samples, n_classes)
            The class probabilities of the input samples. The order of
            outputs is the same of that of the :term:`classes_` attribute.
        

## AdaBoostRegressor._validate_estimator {doc}
Check the estimator and set the estimator_ attribute.

## AdaBoostRegressor._boost {doc}
Implement a single boost for regression

        Perform a single boost according to the AdaBoost.R2 algorithm and
        return the updated sample weights.

        Parameters
        ----------
        iboost : int
            The index of the current boost iteration.

        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The training input samples.

        y : array-like of shape (n_samples,)
            The target values (class labels in classification, real numbers in
            regression).

        sample_weight : array-like of shape (n_samples,)
            The current sample weights.

        random_state : RandomState
            The RandomState instance used if the base estimator accepts a
            `random_state` attribute.
            Controls also the bootstrap of the weights used to train the weak
            learner.
            replacement.

        Returns
        -------
        sample_weight : array-like of shape (n_samples,) or None
            The reweighted sample weights.
            If None then boosting has terminated early.

        estimator_weight : float
            The weight for the current boost.
            If None then boosting has terminated early.

        estimator_error : float
            The regression error for the current boost.
            If None then boosting has terminated early.
        

## AdaBoostRegressor._boost#assign:bootstrap_idx {lead}
Weighted sampling of the training set with replacement

## AdaBoostRegressor._boost#assign:X_ {lead}
Fit on the bootstrapped sample and obtain a prediction
for all samples in the training set

## AdaBoostRegressor._boost#assign:estimator_error {lead}
Calculate the average loss

## AdaBoostRegressor._boost#if:estimator_error <= 0/return {lead}
Stop if fit is perfect

## AdaBoostRegressor._boost#if:estimator_error <= 0/elif:estimator_error >= 0.5/if:len(self.estimators_) > 1 {lead}
Discard current estimator only if it isn't the only one

## AdaBoostRegressor._boost#assign:estimator_weight {lead}
Boost weight using AdaBoost.R2 alg

## AdaBoostRegressor._get_median_predict#assign:predictions {lead}
Evaluate predictions of all estimators

## AdaBoostRegressor._get_median_predict#assign:sorted_idx {lead}
Sort the predictions

## AdaBoostRegressor._get_median_predict#assign:weight_cdf {lead}
Find index of median prediction for each sample

## AdaBoostRegressor._get_median_predict#return {lead}
Return median predictions

## AdaBoostRegressor.predict {doc}
Predict regression value for X.

        The predicted regression value of an input sample is computed
        as the weighted median prediction of the regressors in the ensemble.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The training input samples. Sparse matrix can be CSC, CSR, COO,
            DOK, or LIL. COO, DOK, and LIL are converted to CSR.

        Returns
        -------
        y : ndarray of shape (n_samples,)
            The predicted regression values.
        

## AdaBoostRegressor.staged_predict {doc}
Return staged predictions for X.

        The predicted regression value of an input sample is computed
        as the weighted median prediction of the regressors in the ensemble.

        This generator method yields the ensemble prediction after each
        iteration of boosting and therefore allows monitoring, such as to
        determine the prediction on a test set after each boost.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The training input samples.

        Yields
        ------
        y : generator of ndarray of shape (n_samples,)
            The predicted regression values.
        
