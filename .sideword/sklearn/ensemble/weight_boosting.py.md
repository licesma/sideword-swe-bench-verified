---
style: numpy
---

## <module> {doc}
Weight Boosting

This module contains weight boosting estimators for both classification and
regression.

The module structure is the following:

- The ``BaseWeightBoosting`` base class implements a common ``fit`` method
  for all the estimators in the module. Regression and classification
  only differ from each other in the loss function that is optimized.

- ``AdaBoostClassifier`` implements adaptive boosting (AdaBoost-SAMME) for
  classification problems.

- ``AdaBoostRegressor`` implements adaptive boosting (AdaBoost.R2) for
  regression problems.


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
    

## BaseWeightBoosting.fit {doc}
Build a boosted classifier/regressor from the training set (X, y).

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape = [n_samples, n_features]
            The training input samples. Sparse matrix can be CSC, CSR, COO,
            DOK, or LIL. COO, DOK, and LIL are converted to CSR. The dtype is
            forced to DTYPE from tree._tree if the base classifier of this
            ensemble weighted boosting classifier is a tree or forest.

        y : array-like of shape = [n_samples]
            The target values (class labels in classification, real numbers in
            regression).

        sample_weight : array-like of shape = [n_samples], optional
            Sample weights. If None, the sample weights are initialized to
            1 / n_samples.

        Returns
        -------
        self : object
        

## BaseWeightBoosting.fit#if:self.learning_rate <= 0 {lead}
Check parameters

## BaseWeightBoosting.fit#if:sample_weight is None/assign:sample_weight {lead}
Initialize weights to 1 / n_samples

## BaseWeightBoosting.fit#if:sample_weight is None/else/assign:sample_weight~2 {lead}
Normalize existing weights

## BaseWeightBoosting.fit#if:sample_weight is None/else/if:sample_weight.sum() <= 0 {lead}
Check that the sample weights sum is positive

## BaseWeightBoosting.fit#call:self._validate_estimator {lead}
Check parameters

## BaseWeightBoosting.estimators_ {lead}
Clear any previous fit results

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

        X : {array-like, sparse matrix} of shape = [n_samples, n_features]
            The training input samples. Sparse matrix can be CSC, CSR, COO,
            DOK, or LIL. COO, DOK, and LIL are converted to CSR.

        y : array-like of shape = [n_samples]
            The target values (class labels).

        sample_weight : array-like of shape = [n_samples]
            The current sample weights.

        random_state : RandomState
            The current random number generator

        Returns
        -------
        sample_weight : array-like of shape = [n_samples] or None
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
        X : {array-like, sparse matrix} of shape = [n_samples, n_features]
            The training input samples. Sparse matrix can be CSC, CSR, COO,
            DOK, or LIL. DOK and LIL are converted to CSR.

        y : array-like, shape = [n_samples]
            Labels for X.

        sample_weight : array-like, shape = [n_samples], optional
            Sample weights.

        Returns
        -------
        z : float
        

## BaseWeightBoosting.feature_importances_ {doc}
Return the feature importances (the higher, the more important the
           feature).

        Returns
        -------
        feature_importances_ : array, shape = [n_features]
        

## BaseWeightBoosting._validate_X_predict {doc}
Ensure that X is in the proper format

## _samme_proba {doc}
Calculate algorithm 4, step 2, equation c) of Zhu et al [1].

    References
    ----------
    .. [1] J. Zhu, H. Zou, S. Rosset, T. Hastie, "Multi-class AdaBoost", 2009.

    

## _samme_proba#assign:proba[proba < np.finfo(proba.dtype).eps] {lead}
Displace zero probabilities so the log is defined.
Also fix negative elements which may occur with
negative sample weights.

## AdaBoostClassifier {doc}
An AdaBoost classifier.

    An AdaBoost [1] classifier is a meta-estimator that begins by fitting a
    classifier on the original dataset and then fits additional copies of the
    classifier on the same dataset but where the weights of incorrectly
    classified instances are adjusted such that subsequent classifiers focus
    more on difficult cases.

    This class implements the algorithm known as AdaBoost-SAMME [2].

    Read more in the :ref:`User Guide <adaboost>`.

    Parameters
    ----------
    base_estimator : object, optional (default=None)
        The base estimator from which the boosted ensemble is built.
        Support for sample weighting is required, as well as proper
        ``classes_`` and ``n_classes_`` attributes. If ``None``, then
        the base estimator is ``DecisionTreeClassifier(max_depth=1)``

    n_estimators : integer, optional (default=50)
        The maximum number of estimators at which boosting is terminated.
        In case of perfect fit, the learning procedure is stopped early.

    learning_rate : float, optional (default=1.)
        Learning rate shrinks the contribution of each classifier by
        ``learning_rate``. There is a trade-off between ``learning_rate`` and
        ``n_estimators``.

    algorithm : {'SAMME', 'SAMME.R'}, optional (default='SAMME.R')
        If 'SAMME.R' then use the SAMME.R real boosting algorithm.
        ``base_estimator`` must support calculation of class probabilities.
        If 'SAMME' then use the SAMME discrete boosting algorithm.
        The SAMME.R algorithm typically converges faster than SAMME,
        achieving a lower test error with fewer boosting iterations.

    random_state : int, RandomState instance or None, optional (default=None)
        If int, random_state is the seed used by the random number generator;
        If RandomState instance, random_state is the random number generator;
        If None, the random number generator is the RandomState instance used
        by `np.random`.

    Attributes
    ----------
    estimators_ : list of classifiers
        The collection of fitted sub-estimators.

    classes_ : array of shape = [n_classes]
        The classes labels.

    n_classes_ : int
        The number of classes.

    estimator_weights_ : array of floats
        Weights for each estimator in the boosted ensemble.

    estimator_errors_ : array of floats
        Classification error for each estimator in the boosted
        ensemble.

    feature_importances_ : array of shape = [n_features]
        The feature importances if supported by the ``base_estimator``.

    See also
    --------
    AdaBoostRegressor, GradientBoostingClassifier,
    sklearn.tree.DecisionTreeClassifier

    References
    ----------
    .. [1] Y. Freund, R. Schapire, "A Decision-Theoretic Generalization of
           on-Line Learning and an Application to Boosting", 1995.

    .. [2] J. Zhu, H. Zou, S. Rosset, T. Hastie, "Multi-class AdaBoost", 2009.

    

## AdaBoostClassifier.fit {doc}
Build a boosted classifier from the training set (X, y).

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape = [n_samples, n_features]
            The training input samples. Sparse matrix can be CSC, CSR, COO,
            DOK, or LIL. DOK and LIL are converted to CSR.

        y : array-like of shape = [n_samples]
            The target values (class labels).

        sample_weight : array-like of shape = [n_samples], optional
            Sample weights. If None, the sample weights are initialized to
            ``1 / n_samples``.

        Returns
        -------
        self : object
        

## AdaBoostClassifier.fit#if:self.algorithm not in ('SAMME', 'SAMME.R') {lead}
Check that algorithm is supported

## AdaBoostClassifier.fit#return {lead}
Fit

## AdaBoostClassifier._validate_estimator {doc}
Check the estimator and set the base_estimator_ attribute.

## AdaBoostClassifier._validate_estimator#if:self.algorithm == 'SAMME.R' {lead}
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

        X : {array-like, sparse matrix} of shape = [n_samples, n_features]
            The training input samples. Sparse matrix can be CSC, CSR, COO,
            DOK, or LIL. DOK and LIL are converted to CSR.

        y : array-like of shape = [n_samples]
            The target values (class labels).

        sample_weight : array-like of shape = [n_samples]
            The current sample weights.

        random_state : RandomState
            The current random number generator

        Returns
        -------
        sample_weight : array-like of shape = [n_samples] or None
            The reweighted sample weights.
            If None then boosting has terminated early.

        estimator_weight : float
            The weight for the current boost.
            If None then boosting has terminated early.

        estimator_error : float
            The classification error for the current boost.
            If None then boosting has terminated early.
        

## AdaBoostClassifier._boost#if:self.algorithm == 'SAMME.R'/else {trail}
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

## AdaBoostClassifier._boost_discrete#if:estimator_error >= 1. - (1. / n_classes) {lead}
Stop if the error is at least as bad as random guessing

## AdaBoostClassifier._boost_discrete#assign:estimator_weight {lead}
Boost weight using multi-class AdaBoost SAMME alg

## AdaBoostClassifier._boost_discrete#if:not iboost == self.n_estimators - 1 {lead}
Only boost the weights if I will fit again

## AdaBoostClassifier._boost_discrete#if:not iboost == self.n_estimators - 1/assign:sample_weight {lead}
Only boost positive weights

## AdaBoostClassifier.predict {doc}
Predict classes for X.

        The predicted class of an input sample is computed as the weighted mean
        prediction of the classifiers in the ensemble.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape = [n_samples, n_features]
            The training input samples. Sparse matrix can be CSC, CSR, COO,
            DOK, or LIL. DOK and LIL are converted to CSR.

        Returns
        -------
        y : array of shape = [n_samples]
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
        X : array-like of shape = [n_samples, n_features]
            The input samples.

        Returns
        -------
        y : generator of array, shape = [n_samples]
            The predicted classes.
        

## AdaBoostClassifier.decision_function {doc}
Compute the decision function of ``X``.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape = [n_samples, n_features]
            The training input samples. Sparse matrix can be CSC, CSR, COO,
            DOK, or LIL. DOK and LIL are converted to CSR.

        Returns
        -------
        score : array, shape = [n_samples, k]
            The decision function of the input samples. The order of
            outputs is the same of that of the `classes_` attribute.
            Binary classification is a special cases with ``k == 1``,
            otherwise ``k==n_classes``. For binary classification,
            values closer to -1 or 1 mean more like the first or second
            class in ``classes_``, respectively.
        

## AdaBoostClassifier.decision_function#if:self.algorithm == 'SAMME.R'/assign:pred {lead}
The weights are all 1. for SAMME.R

## AdaBoostClassifier.decision_function#if:self.algorithm == 'SAMME.R'/else {trail}
self.algorithm == "SAMME"

## AdaBoostClassifier.staged_decision_function {doc}
Compute decision function of ``X`` for each boosting iteration.

        This method allows monitoring (i.e. determine error on testing set)
        after each boosting iteration.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape = [n_samples, n_features]
            The training input samples. Sparse matrix can be CSC, CSR, COO,
            DOK, or LIL. DOK and LIL are converted to CSR.

        Returns
        -------
        score : generator of array, shape = [n_samples, k]
            The decision function of the input samples. The order of
            outputs is the same of that of the `classes_` attribute.
            Binary classification is a special cases with ``k == 1``,
            otherwise ``k==n_classes``. For binary classification,
            values closer to -1 or 1 mean more like the first or second
            class in ``classes_``, respectively.
        

## AdaBoostClassifier.staged_decision_function#for:weight, estimator in zip(self.estimator_weights_, self.estimators_)/if:self.algorithm == 'SAMME.R'/assign:current_pred {lead}
The weights are all 1. for SAMME.R

## AdaBoostClassifier.staged_decision_function#for:weight, estimator in zip(self.estimator_weights_, self.estimators_)/if:self.algorithm == 'SAMME.R'/else {trail}
elif self.algorithm == "SAMME":

## AdaBoostClassifier.predict_proba {doc}
Predict class probabilities for X.

        The predicted class probabilities of an input sample is computed as
        the weighted mean predicted class probabilities of the classifiers
        in the ensemble.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape = [n_samples, n_features]
            The training input samples. Sparse matrix can be CSC, CSR, COO,
            DOK, or LIL. DOK and LIL are converted to CSR.

        Returns
        -------
        p : array of shape = [n_samples]
            The class probabilities of the input samples. The order of
            outputs is the same of that of the `classes_` attribute.
        

## AdaBoostClassifier.predict_proba#if:self.algorithm == 'SAMME.R'/assign:proba {lead}
The weights are all 1. for SAMME.R

## AdaBoostClassifier.predict_proba#if:self.algorithm == 'SAMME.R'/else {trail}
self.algorithm == "SAMME"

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
        X : {array-like, sparse matrix} of shape = [n_samples, n_features]
            The training input samples. Sparse matrix can be CSC, CSR, COO,
            DOK, or LIL. DOK and LIL are converted to CSR.

        Returns
        -------
        p : generator of array, shape = [n_samples]
            The class probabilities of the input samples. The order of
            outputs is the same of that of the `classes_` attribute.
        

## AdaBoostClassifier.staged_predict_proba#for:weight, estimator in zip(self.estimator_weights_, self.estimators_)/if:self.algorithm == 'SAMME.R'/assign:current_proba {lead}
The weights are all 1. for SAMME.R

## AdaBoostClassifier.staged_predict_proba#for:weight, estimator in zip(self.estimator_weights_, self.estimators_)/if:self.algorithm == 'SAMME.R'/else {trail}
elif self.algorithm == "SAMME":

## AdaBoostClassifier.predict_log_proba {doc}
Predict class log-probabilities for X.

        The predicted class log-probabilities of an input sample is computed as
        the weighted mean predicted class log-probabilities of the classifiers
        in the ensemble.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape = [n_samples, n_features]
            The training input samples. Sparse matrix can be CSC, CSR, COO,
            DOK, or LIL. DOK and LIL are converted to CSR.

        Returns
        -------
        p : array of shape = [n_samples]
            The class probabilities of the input samples. The order of
            outputs is the same of that of the `classes_` attribute.
        

## AdaBoostRegressor {doc}
An AdaBoost regressor.

    An AdaBoost [1] regressor is a meta-estimator that begins by fitting a
    regressor on the original dataset and then fits additional copies of the
    regressor on the same dataset but where the weights of instances are
    adjusted according to the error of the current prediction. As such,
    subsequent regressors focus more on difficult cases.

    This class implements the algorithm known as AdaBoost.R2 [2].

    Read more in the :ref:`User Guide <adaboost>`.

    Parameters
    ----------
    base_estimator : object, optional (default=None)
        The base estimator from which the boosted ensemble is built.
        Support for sample weighting is required. If ``None``, then
        the base estimator is ``DecisionTreeRegressor(max_depth=3)``

    n_estimators : integer, optional (default=50)
        The maximum number of estimators at which boosting is terminated.
        In case of perfect fit, the learning procedure is stopped early.

    learning_rate : float, optional (default=1.)
        Learning rate shrinks the contribution of each regressor by
        ``learning_rate``. There is a trade-off between ``learning_rate`` and
        ``n_estimators``.

    loss : {'linear', 'square', 'exponential'}, optional (default='linear')
        The loss function to use when updating the weights after each
        boosting iteration.

    random_state : int, RandomState instance or None, optional (default=None)
        If int, random_state is the seed used by the random number generator;
        If RandomState instance, random_state is the random number generator;
        If None, the random number generator is the RandomState instance used
        by `np.random`.

    Attributes
    ----------
    estimators_ : list of classifiers
        The collection of fitted sub-estimators.

    estimator_weights_ : array of floats
        Weights for each estimator in the boosted ensemble.

    estimator_errors_ : array of floats
        Regression error for each estimator in the boosted ensemble.

    feature_importances_ : array of shape = [n_features]
        The feature importances if supported by the ``base_estimator``.

    See also
    --------
    AdaBoostClassifier, GradientBoostingRegressor,
    sklearn.tree.DecisionTreeRegressor

    References
    ----------
    .. [1] Y. Freund, R. Schapire, "A Decision-Theoretic Generalization of
           on-Line Learning and an Application to Boosting", 1995.

    .. [2] H. Drucker, "Improving Regressors using Boosting Techniques", 1997.

    

## AdaBoostRegressor.fit {doc}
Build a boosted regressor from the training set (X, y).

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape = [n_samples, n_features]
            The training input samples. Sparse matrix can be CSC, CSR, COO,
            DOK, or LIL. DOK and LIL are converted to CSR.

        y : array-like of shape = [n_samples]
            The target values (real numbers).

        sample_weight : array-like of shape = [n_samples], optional
            Sample weights. If None, the sample weights are initialized to
            1 / n_samples.

        Returns
        -------
        self : object
        

## AdaBoostRegressor.fit#if:self.loss not in ('linear', 'square', 'exponential') {lead}
Check loss

## AdaBoostRegressor.fit#return {lead}
Fit

## AdaBoostRegressor._validate_estimator {doc}
Check the estimator and set the base_estimator_ attribute.

## AdaBoostRegressor._boost {doc}
Implement a single boost for regression

        Perform a single boost according to the AdaBoost.R2 algorithm and
        return the updated sample weights.

        Parameters
        ----------
        iboost : int
            The index of the current boost iteration.

        X : {array-like, sparse matrix} of shape = [n_samples, n_features]
            The training input samples. Sparse matrix can be CSC, CSR, COO,
            DOK, or LIL. DOK and LIL are converted to CSR.

        y : array-like of shape = [n_samples]
            The target values (class labels in classification, real numbers in
            regression).

        sample_weight : array-like of shape = [n_samples]
            The current sample weights.

        random_state : RandomState
            The current random number generator

        Returns
        -------
        sample_weight : array-like of shape = [n_samples] or None
            The reweighted sample weights.
            If None then boosting has terminated early.

        estimator_weight : float
            The weight for the current boost.
            If None then boosting has terminated early.

        estimator_error : float
            The regression error for the current boost.
            If None then boosting has terminated early.
        

## AdaBoostRegressor._boost#assign:cdf~1 {lead}
Weighted sampling of the training set with replacement
For NumPy >= 1.7.0 use np.random.choice

## AdaBoostRegressor._boost#assign:bootstrap_idx~2 {lead}
searchsorted returns a scalar

## AdaBoostRegressor._boost#call:estimator.fit {lead}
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
        as the weighted median prediction of the classifiers in the ensemble.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape = [n_samples, n_features]
            The training input samples. Sparse matrix can be CSC, CSR, COO,
            DOK, or LIL. DOK and LIL are converted to CSR.

        Returns
        -------
        y : array of shape = [n_samples]
            The predicted regression values.
        

## AdaBoostRegressor.staged_predict {doc}
Return staged predictions for X.

        The predicted regression value of an input sample is computed
        as the weighted median prediction of the classifiers in the ensemble.

        This generator method yields the ensemble prediction after each
        iteration of boosting and therefore allows monitoring, such as to
        determine the prediction on a test set after each boost.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape = [n_samples, n_features]
            The training input samples. Sparse matrix can be CSC, CSR, COO,
            DOK, or LIL. DOK and LIL are converted to CSR.

        Returns
        -------
        y : generator of array, shape = [n_samples]
            The predicted regression values.
        
