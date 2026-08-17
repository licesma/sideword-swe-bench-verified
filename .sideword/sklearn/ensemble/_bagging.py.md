---
style: numpy
---

## <module> {doc}
Bagging meta-estimator.

## <module> {lead}
Author: Gilles Louppe <g.louppe@gmail.com>
License: BSD 3 clause

## _generate_indices {doc}
Draw randomly sampled indices.

## _generate_indices#if:bootstrap {lead}
Draw sample indices

## _generate_bagging_indices {doc}
Randomly draw feature and sample indices.

## _generate_bagging_indices#assign:random_state {lead}
Get valid random state

## _generate_bagging_indices#assign:feature_indices {lead}
Draw indices

## _parallel_build_estimators {doc}
Private function used to build a batch of estimators within a job.

## _parallel_build_estimators#assign:n_samples, n_features {lead}
Retrieve settings

## _parallel_build_estimators#assign:estimators {lead}
Build estimators

## _parallel_build_estimators#for:i in range(n_estimators)/assign:features, indices {lead}
Draw random feature, sample indices

## _parallel_build_estimators#for:i in range(n_estimators)/if:support_sample_weight {lead}
Draw samples, using sample weights, and then fit

## _parallel_predict_proba {doc}
Private function used to compute (proba-)predictions within a job.

## _parallel_predict_proba#for:estimator, features in zip(estimators, estimators_features)/if:hasattr(estimator, "predict_proba")/else/assign:predictions {lead}
Resort to voting

## _parallel_predict_log_proba {doc}
Private function used to compute log probabilities within a job.

## _parallel_decision_function {doc}
Private function used to compute decisions within a job.

## _parallel_predict_regression {doc}
Private function used to compute predictions within a job.

## _estimator_has {doc}
Check if we can delegate a method to the underlying estimator.

    First, we check the first fitted estimator if available, otherwise we
    check the estimator attribute.
    

## _estimator_has.check#if:hasattr(self, "estimators_")/else {trail}
TODO(1.4): Remove when the base_estimator deprecation cycle ends

## BaseBagging {doc}
Base class for Bagging meta-estimator.

    Warning: This class should not be used directly. Use derived classes
    instead.
    

## BaseBagging.fit {doc}
Build a Bagging ensemble of estimators from the training set (X, y).

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The training input samples. Sparse matrices are accepted only if
            they are supported by the base estimator.

        y : array-like of shape (n_samples,)
            The target values (class labels in classification, real numbers in
            regression).

        sample_weight : array-like of shape (n_samples,), default=None
            Sample weights. If None, then samples are equally weighted.
            Note that this is supported only if the base estimator supports
            sample weighting.

        Returns
        -------
        self : object
            Fitted estimator.
        

## BaseBagging.fit#assign:X, y {lead}
Convert data (X is required to be 2d and indexable)

## BaseBagging._fit {doc}
Build a Bagging ensemble of estimators from the training
           set (X, y).

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The training input samples. Sparse matrices are accepted only if
            they are supported by the base estimator.

        y : array-like of shape (n_samples,)
            The target values (class labels in classification, real numbers in
            regression).

        max_samples : int or float, default=None
            Argument to use instead of self.max_samples.

        max_depth : int, default=None
            Override value used when constructing base estimator. Only
            supported if the base estimator has a max_depth parameter.

        sample_weight : array-like of shape (n_samples,), default=None
            Sample weights. If None, then samples are equally weighted.
            Note that this is supported only if the base estimator supports
            sample weighting.

        check_input : bool, default=True
            Override value used when fitting base estimator. Only supported
            if the base estimator has a check_input parameter for fit function.

        Returns
        -------
        self : object
            Fitted estimator.
        

## BaseBagging._fit#assign:n_samples {lead}
Remap output

## BaseBagging._fit#call:self._validate_estimator {lead}
Check parameters

## BaseBagging._fit#if:max_samples is None {lead}
Validate max_samples

## BaseBagging._max_samples {lead}
Store validated integer row sampling value

## BaseBagging._fit#if:isinstance(self.max_features, numbers.Integral) {lead}
Validate max_features

## BaseBagging._max_features {lead}
Store validated integer feature sampling value

## BaseBagging._fit#if:not self.bootstrap and self.oob_score {lead}
Other checks

## BaseBagging.estimators_ {lead}
Free allocated memory, if any

## BaseBagging._fit#assign:n_jobs, n_estimators, starts {lead}
Parallel loop

## BaseBagging._fit#if:self.warm_start and len(self.estimators_) > 0 {lead}
Advance random state to state after training
the first n_estimators

## BaseBagging._fit#assign:self.estimators_ {lead}
Reduce

## BaseBagging._set_oob_score {doc}
Calculate out of bag predictions and score.

## BaseBagging._get_estimators_indices#for:seed in self._seeds {lead}
Get drawn indices along both sample and feature axes

## BaseBagging._get_estimators_indices#for:seed in self._seeds/assign:feature_indices, sample_indices {lead}
Operations accessing random_state must be performed identically
to those in `_parallel_build_estimators()`

## BaseBagging.estimators_samples_ {doc}

        The subset of drawn samples for each base estimator.

        Returns a dynamically generated list of indices identifying
        the samples used for fitting each member of the ensemble, i.e.,
        the in-bag samples.

        Note: the list is re-created at each call to the property in order
        to reduce the object memory footprint by not storing the sampling
        data. Thus fetching the property may be slower than expected.
        

## BaggingClassifier._validate_estimator {doc}
Check the estimator and set the estimator_ attribute.

## BaggingClassifier._set_oob_score#for:estimator, samples, features in zip( self.estimators_, self.estimators_samples_, self.estimators_features_ )/assign:mask {lead}
Create mask for OOB samples

## BaggingClassifier.predict {doc}
Predict class for X.

        The predicted class of an input sample is computed as the class with
        the highest mean predicted probability. If base estimators do not
        implement a ``predict_proba`` method, then it resorts to voting.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The training input samples. Sparse matrices are accepted only if
            they are supported by the base estimator.

        Returns
        -------
        y : ndarray of shape (n_samples,)
            The predicted classes.
        

## BaggingClassifier.predict_proba {doc}
Predict class probabilities for X.

        The predicted class probabilities of an input sample is computed as
        the mean predicted class probabilities of the base estimators in the
        ensemble. If base estimators do not implement a ``predict_proba``
        method, then it resorts to voting and the predicted class probabilities
        of an input sample represents the proportion of estimators predicting
        each class.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The training input samples. Sparse matrices are accepted only if
            they are supported by the base estimator.

        Returns
        -------
        p : ndarray of shape (n_samples, n_classes)
            The class probabilities of the input samples. The order of the
            classes corresponds to that in the attribute :term:`classes_`.
        

## BaggingClassifier.predict_proba#assign:X {lead}
Check data

## BaggingClassifier.predict_proba#assign:n_jobs, _, starts {lead}
Parallel loop

## BaggingClassifier.predict_proba#assign:proba {lead}
Reduce

## BaggingClassifier.predict_log_proba {doc}
Predict class log-probabilities for X.

        The predicted class log-probabilities of an input sample is computed as
        the log of the mean predicted class probabilities of the base
        estimators in the ensemble.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The training input samples. Sparse matrices are accepted only if
            they are supported by the base estimator.

        Returns
        -------
        p : ndarray of shape (n_samples, n_classes)
            The class log-probabilities of the input samples. The order of the
            classes corresponds to that in the attribute :term:`classes_`.
        

## BaggingClassifier.predict_log_proba#if:hasattr(self.estimator_, "predict_log_proba")/assign:X {lead}
Check data

## BaggingClassifier.predict_log_proba#if:hasattr(self.estimator_, "predict_log_proba")/assign:n_jobs, _, starts {lead}
Parallel loop

## BaggingClassifier.predict_log_proba#if:hasattr(self.estimator_, "predict_log_proba")/assign:log_proba~1 {lead}
Reduce

## BaggingClassifier.decision_function {doc}
Average of the decision functions of the base classifiers.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The training input samples. Sparse matrices are accepted only if
            they are supported by the base estimator.

        Returns
        -------
        score : ndarray of shape (n_samples, k)
            The decision function of the input samples. The columns correspond
            to the classes in sorted order, as they appear in the attribute
            ``classes_``. Regression and binary classification are special
            cases with ``k == 1``, otherwise ``k==n_classes``.
        

## BaggingClassifier.decision_function#assign:X {lead}
Check data

## BaggingClassifier.decision_function#assign:n_jobs, _, starts {lead}
Parallel loop

## BaggingClassifier.decision_function#assign:decisions {lead}
Reduce

## BaggingRegressor.predict {doc}
Predict regression target for X.

        The predicted regression target of an input sample is computed as the
        mean predicted regression targets of the estimators in the ensemble.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The training input samples. Sparse matrices are accepted only if
            they are supported by the base estimator.

        Returns
        -------
        y : ndarray of shape (n_samples,)
            The predicted values.
        

## BaggingRegressor.predict#assign:X {lead}
Check data

## BaggingRegressor.predict#assign:n_jobs, _, starts {lead}
Parallel loop

## BaggingRegressor.predict#assign:y_hat {lead}
Reduce

## BaggingRegressor._validate_estimator {doc}
Check the estimator and set the estimator_ attribute.

## BaggingRegressor._set_oob_score#for:estimator, samples, features in zip( self.estimators_, self.estimators_samples_, self.estimators_features_ )/assign:mask {lead}
Create mask for OOB samples
