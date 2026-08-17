---
style: numpy
---

## <module> {doc}
Gradient Boosted Regression Trees.

This module contains methods for fitting gradient boosted regression trees for
both classification and regression.

The module structure is the following:

- The ``BaseGradientBoosting`` base class implements a common ``fit`` method
  for all the estimators in the module. Regression and classification
  only differ in the concrete ``LossFunction`` used.

- ``GradientBoostingClassifier`` implements gradient boosting for
  classification problems.

- ``GradientBoostingRegressor`` implements gradient boosting for
  regression problems.


## <module>#import:abc~1 {lead}
Authors: Peter Prettenhofer, Scott White, Gilles Louppe, Emanuele Olivetti,
         Arnaud Joly, Jacob Schreiber
License: BSD 3 clause

## VerboseReporter {doc}
Reports verbose output to stdout.

    Parameters
    ----------
    verbose : int
        Verbosity level. If ``verbose==1`` output is printed once in a while
        (when iteration mod verbose_mod is zero).; if larger than 1 then output
        is printed for each update.
    

## VerboseReporter.init {doc}
Initialize reporter

        Parameters
        ----------
        est : Estimator
            The estimator

        begin_at_stage : int, default=0
            stage at which to begin reporting
        

## VerboseReporter.init#assign:header_fields {lead}
header fields and line format str

## VerboseReporter.init#if:est.subsample < 1 {lead}
do oob?

## VerboseReporter.init#call:print {lead}
print the header line

## VerboseReporter.verbose_mod {lead}
plot verbose info each time i % verbose_mod == 0

## VerboseReporter.update {doc}
Update reporter with new iteration.

        Parameters
        ----------
        j : int
            The new iteration.
        est : Estimator
            The estimator.
        

## VerboseReporter.update#assign:i {lead}
we need to take into account if we fit additional estimators.

## VerboseReporter.update#assign:i {trail}
iteration relative to the start iter

## VerboseReporter.update#if:(i + 1) % self.verbose_mod == 0/if:self.verbose == 1 and ((i + 1) // (self.verbose_mod * 10) > 0)/assign:self.verbose_mod {lead}
adjust verbose frequency (powers of 10)

## BaseGradientBoosting {doc}
Abstract base class for Gradient Boosting.

## BaseGradientBoosting._validate_y {doc}
Called by fit to validate y.

## BaseGradientBoosting._fit_stage {doc}
Fit another stage of ``_n_classes`` trees to the boosting model.

## BaseGradientBoosting._fit_stage#assign:raw_predictions_copy {lead}
Need to pass a copy of raw_predictions to negative_gradient()
because raw_predictions is partially updated at the end of the loop
in update_terminal_regions(), and gradients need to be evaluated at
iteration i - 1.

## BaseGradientBoosting._fit_stage#for:k in range(loss.K)/assign:tree {lead}
induce regression tree on residuals

## BaseGradientBoosting._fit_stage#for:k in range(loss.K)/if:self.subsample < 1.0/assign:sample_weight {lead}
no inplace multiplication!

## BaseGradientBoosting._fit_stage#for:k in range(loss.K)/call:loss.update_terminal_regions {lead}
update tree leaves

## BaseGradientBoosting._fit_stage#for:k in range(loss.K)/assign:self.estimators_[i, k] {lead}
add tree to ensemble

## BaseGradientBoosting._check_params#if:self.loss == "deviance" {lead}
TODO(1.3): Remove

## BaseGradientBoosting._check_params#if:isinstance(self.max_features, str)/if:self.max_features == "auto"/else {trail}
self.max_features == "log2"

## BaseGradientBoosting._check_params#if:isinstance(self.max_features, str)/else {trail}
float

## BaseGradientBoosting._init_state {doc}
Initialize model state and allocate model state data structures.

## BaseGradientBoosting._init_state#if:self.subsample < 1.0 {lead}
do oob?

## BaseGradientBoosting._clear_state {doc}
Clear the state of the gradient boosting model.

## BaseGradientBoosting._resize_state {doc}
Add additional ``n_estimators`` entries to all attributes.

## BaseGradientBoosting._resize_state#assign:total_n_estimators {lead}
self.n_estimators is the number of additional est to fit

## BaseGradientBoosting._resize_state#if:self.subsample < 1 or hasattr(self, "oob_improvement_")/if:hasattr(self, "oob_improvement_") {lead}
if do oob resize arrays or create new if not available

## BaseGradientBoosting._check_initialized {doc}
Check that the estimator is initialized, raising an error if not.

## BaseGradientBoosting.fit {doc}
Fit the gradient boosting model.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input samples. Internally, it will be converted to
            ``dtype=np.float32`` and if a sparse matrix is provided
            to a sparse ``csr_matrix``.

        y : array-like of shape (n_samples,)
            Target values (strings or integers in classification, real numbers
            in regression)
            For classification, labels must correspond to classes.

        sample_weight : array-like of shape (n_samples,), default=None
            Sample weights. If None, then samples are equally weighted. Splits
            that would create child nodes with net zero or negative weight are
            ignored while searching for a split in each node. In the case of
            classification, splits are also ignored if they would result in any
            single class carrying a negative weight in either child node.

        monitor : callable, default=None
            The monitor is called after each iteration with the current
            iteration, a reference to the estimator and the local variables of
            ``_fit_stages`` as keyword arguments ``callable(i, self,
            locals())``. If the callable returns ``True`` the fitting procedure
            is stopped. The monitor can be used for various things such as
            computing held-out estimates, early stopping, model introspect, and
            snapshoting.

        Returns
        -------
        self : object
            Fitted estimator.
        

## BaseGradientBoosting.fit#assign:X, y {lead}
Check input
Since check_array converts both X and y to the same dtype, but the
trees use different types for X and y, checking them separately.

## BaseGradientBoosting.fit#if:self.n_iter_no_change is not None/if:is_classifier(self)/if:self._n_classes != np.unique(y).shape[0]/raise:ValueError {lead}
We choose to error here. The problem is that the init
estimator would be trained on y, which has some missing
classes now, so its predictions would not have the
correct shape.

## BaseGradientBoosting.fit#if:not self._is_initialized()/call:self._init_state {lead}
init state

## BaseGradientBoosting.fit#if:not self._is_initialized()/if:self.init_ == "zero" {lead}
fit initial model and initialize raw predictions

## BaseGradientBoosting.fit#if:not self._is_initialized()/if:self.init_ == "zero"/else/if:sample_weight_is_none {lead}
XXX clean this once we have a support_sample_weight tag

## BaseGradientBoosting.fit#if:not self._is_initialized()/if:self.init_ == "zero"/else/if:sample_weight_is_none/else/try/except:TypeError/if:"unexpected keyword argument 'sample_weight'" in str(e)/raise:ValueError {lead}
regular estimator without SW support

## BaseGradientBoosting.fit#if:not self._is_initialized()/if:self.init_ == "zero"/else/if:sample_weight_is_none/else/try/except:TypeError/if:"unexpected keyword argument 'sample_weight'" in str(e)/else {trail}
regular estimator whose input checking failed

## BaseGradientBoosting.fit#if:not self._is_initialized()/if:self.init_ == "zero"/else/if:sample_weight_is_none/else/try/except:ValueError/if:"pass parameters to specific steps of " "your pipeline using the " "stepname__parameter" in str(e) {trail}
pipeline

## BaseGradientBoosting.fit#if:not self._is_initialized()/if:self.init_ == "zero"/else/if:sample_weight_is_none/else/try/except:ValueError/if:"pass parameters to specific steps of " "your pipeline using the " "stepname__parameter" in str(e)/else {trail}
regular estimator whose input checking failed

## BaseGradientBoosting._rng {lead}
The rng state must be preserved if warm_start is True

## BaseGradientBoosting.fit#if:not self._is_initialized()/else/if:self.n_estimators < self.estimators_.shape[0] {lead}
add more estimators to fitted model
invariant: warm_start = True

## BaseGradientBoosting.fit#if:not self._is_initialized()/else/assign:X {lead}
The requirements of _raw_predict
are more constrained than fit. It accepts only CSR
matrices. Finite values have already been checked in _validate_data.

## BaseGradientBoosting.fit#assign:n_stages {lead}
fit the boosting stages

## BaseGradientBoosting.fit#if:n_stages != self.estimators_.shape[0] {lead}
change shape of arrays after fit (early-stopping or additional ests)

## BaseGradientBoosting.fit#if:n_stages != self.estimators_.shape[0]/if:hasattr(self, "oob_improvement_")/assign:self.oob_improvement_ {lead}
OOB scores were computed

## BaseGradientBoosting._fit_stages {doc}
Iteratively fits the stages.

        For each stage it computes the progress (OOB, train score)
        and delegates to ``_fit_stage``.
        Returns the number of stages fit; might differ from ``n_estimators``
        due to early stopping.
        

## BaseGradientBoosting._fit_stages#if:self.n_iter_no_change is not None/assign:y_val_pred_iter {lead}
We create a generator to get the predictions for X_val after
the addition of each successive stage

## BaseGradientBoosting._fit_stages#assign:i {lead}
perform boosting iterations

## BaseGradientBoosting._fit_stages#for:i in range(begin_at_stage, self.n_estimators)/if:do_oob~1 {lead}
subsampling

## BaseGradientBoosting._fit_stages#for:i in range(begin_at_stage, self.n_estimators)/if:do_oob~1/if:i == 0 {trail}
store the initial loss to compute the OOB score

## BaseGradientBoosting._fit_stages#for:i in range(begin_at_stage, self.n_estimators)/assign:raw_predictions {lead}
fit next stage of trees

## BaseGradientBoosting._fit_stages#for:i in range(begin_at_stage, self.n_estimators)/if:do_oob~2 {lead}
track deviance (= loss)

## BaseGradientBoosting._fit_stages#for:i in range(begin_at_stage, self.n_estimators)/if:do_oob~2/else/assign:self.train_score_[i] {lead}
no need to fancy index w/ no subsampling

## BaseGradientBoosting._fit_stages#for:i in range(begin_at_stage, self.n_estimators)/if:self.n_iter_no_change is not None {lead}
We also provide an early stopping based on the score from
validation set (X_val, y_val), if n_iter_no_change is set

## BaseGradientBoosting._fit_stages#for:i in range(begin_at_stage, self.n_estimators)/if:self.n_iter_no_change is not None/assign:validation_loss {lead}
By calling next(y_val_pred_iter), we get the predictions
for X_val after the addition of the current stage

## BaseGradientBoosting._fit_stages#for:i in range(begin_at_stage, self.n_estimators)/if:self.n_iter_no_change is not None/if:np.any(validation_loss + self.tol < loss_history) {lead}
Require validation_score to be better (less) than at least
one of the last n_iter_no_change evaluations

## BaseGradientBoosting._make_estimator#raise:NotImplementedError {lead}
we don't need _make_estimator

## BaseGradientBoosting._raw_predict_init {doc}
Check input and compute raw predictions of the init estimator.

## BaseGradientBoosting._raw_predict {doc}
Return the sum of the trees raw predictions (+ init estimator).

## BaseGradientBoosting._staged_raw_predict {doc}
Compute raw predictions of ``X`` for each iteration.

        This method allows monitoring (i.e. determine error on testing set)
        after each stage.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input samples. Internally, it will be converted to
            ``dtype=np.float32`` and if a sparse matrix is provided
            to a sparse ``csr_matrix``.

        check_input : bool, default=True
            If False, the input arrays X will not be checked.

        Returns
        -------
        raw_predictions : generator of ndarray of shape (n_samples, k)
            The raw predictions of the input samples. The order of the
            classes corresponds to that in the attribute :term:`classes_`.
            Regression and binary classification are special cases with
            ``k == 1``, otherwise ``k==n_classes``.
        

## BaseGradientBoosting.feature_importances_ {doc}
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
            The values of this array sum to 1, unless all trees are single node
            trees consisting of only the root node, in which case it will be an
            array of zeros.
        

## BaseGradientBoosting.feature_importances_#if:not relevant_trees/return {lead}
degenerate case where all trees have only one node

## BaseGradientBoosting._compute_partial_dependence_recursion {doc}
Fast partial dependence computation.

        Parameters
        ----------
        grid : ndarray of shape (n_samples, n_target_features)
            The grid points on which the partial dependence should be
            evaluated.
        target_features : ndarray of shape (n_target_features,)
            The set of target features for which the partial dependence
            should be evaluated.

        Returns
        -------
        averaged_predictions : ndarray of shape \
                (n_trees_per_iteration, n_samples)
            The value of the partial dependence function on each grid point.
        

## BaseGradientBoosting.apply {doc}
Apply trees in the ensemble to X, return leaf indices.

        .. versionadded:: 0.17

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input samples. Internally, its dtype will be converted to
            ``dtype=np.float32``. If a sparse matrix is provided, it will
            be converted to a sparse ``csr_matrix``.

        Returns
        -------
        X_leaves : array-like of shape (n_samples, n_estimators, n_classes)
            For each datapoint x in X and for each tree in the ensemble,
            return the index of the leaf x ends up in each estimator.
            In the case of binary classification n_classes is 1.
        

## BaseGradientBoosting.apply#assign:n_estimators, n_classes {lead}
n_classes will be equal to 1 in the binary classification or the
regression case.

## BaseGradientBoosting.loss_#decorator:deprecated {lead}
TODO(1.3): Remove
mypy error: Decorated property not supported

## GradientBoostingClassifier._parameter_constraints {lead}
TODO(1.3): remove "deviance"

## GradientBoostingClassifier.n_classes_ {lead}
expose n_classes_ attribute

## GradientBoostingClassifier.decision_function {doc}
Compute the decision function of ``X``.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input samples. Internally, it will be converted to
            ``dtype=np.float32`` and if a sparse matrix is provided
            to a sparse ``csr_matrix``.

        Returns
        -------
        score : ndarray of shape (n_samples, n_classes) or (n_samples,)
            The decision function of the input samples, which corresponds to
            the raw values predicted from the trees of the ensemble . The
            order of the classes corresponds to that in the attribute
            :term:`classes_`. Regression and binary classification produce an
            array of shape (n_samples,).
        

## GradientBoostingClassifier.staged_decision_function {doc}
Compute decision function of ``X`` for each iteration.

        This method allows monitoring (i.e. determine error on testing set)
        after each stage.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input samples. Internally, it will be converted to
            ``dtype=np.float32`` and if a sparse matrix is provided
            to a sparse ``csr_matrix``.

        Yields
        ------
        score : generator of ndarray of shape (n_samples, k)
            The decision function of the input samples, which corresponds to
            the raw values predicted from the trees of the ensemble . The
            classes corresponds to that in the attribute :term:`classes_`.
            Regression and binary classification are special cases with
            ``k == 1``, otherwise ``k==n_classes``.
        

## GradientBoostingClassifier.predict {doc}
Predict class for X.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input samples. Internally, it will be converted to
            ``dtype=np.float32`` and if a sparse matrix is provided
            to a sparse ``csr_matrix``.

        Returns
        -------
        y : ndarray of shape (n_samples,)
            The predicted values.
        

## GradientBoostingClassifier.staged_predict {doc}
Predict class at each stage for X.

        This method allows monitoring (i.e. determine error on testing set)
        after each stage.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input samples. Internally, it will be converted to
            ``dtype=np.float32`` and if a sparse matrix is provided
            to a sparse ``csr_matrix``.

        Yields
        ------
        y : generator of ndarray of shape (n_samples,)
            The predicted value of the input samples.
        

## GradientBoostingClassifier.predict_proba {doc}
Predict class probabilities for X.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input samples. Internally, it will be converted to
            ``dtype=np.float32`` and if a sparse matrix is provided
            to a sparse ``csr_matrix``.

        Returns
        -------
        p : ndarray of shape (n_samples, n_classes)
            The class probabilities of the input samples. The order of the
            classes corresponds to that in the attribute :term:`classes_`.

        Raises
        ------
        AttributeError
            If the ``loss`` does not support probabilities.
        

## GradientBoostingClassifier.predict_log_proba {doc}
Predict class log-probabilities for X.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input samples. Internally, it will be converted to
            ``dtype=np.float32`` and if a sparse matrix is provided
            to a sparse ``csr_matrix``.

        Returns
        -------
        p : ndarray of shape (n_samples, n_classes)
            The class log-probabilities of the input samples. The order of the
            classes corresponds to that in the attribute :term:`classes_`.

        Raises
        ------
        AttributeError
            If the ``loss`` does not support probabilities.
        

## GradientBoostingClassifier.staged_predict_proba {doc}
Predict class probabilities at each stage for X.

        This method allows monitoring (i.e. determine error on testing set)
        after each stage.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input samples. Internally, it will be converted to
            ``dtype=np.float32`` and if a sparse matrix is provided
            to a sparse ``csr_matrix``.

        Yields
        ------
        y : generator of ndarray of shape (n_samples,)
            The predicted value of the input samples.
        

## GradientBoostingRegressor.predict {doc}
Predict regression target for X.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input samples. Internally, it will be converted to
            ``dtype=np.float32`` and if a sparse matrix is provided
            to a sparse ``csr_matrix``.

        Returns
        -------
        y : ndarray of shape (n_samples,)
            The predicted values.
        

## GradientBoostingRegressor.predict#return {lead}
In regression we can directly return the raw value from the trees.

## GradientBoostingRegressor.staged_predict {doc}
Predict regression target at each stage for X.

        This method allows monitoring (i.e. determine error on testing set)
        after each stage.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input samples. Internally, it will be converted to
            ``dtype=np.float32`` and if a sparse matrix is provided
            to a sparse ``csr_matrix``.

        Yields
        ------
        y : generator of ndarray of shape (n_samples,)
            The predicted value of the input samples.
        

## GradientBoostingRegressor.apply {doc}
Apply trees in the ensemble to X, return leaf indices.

        .. versionadded:: 0.17

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input samples. Internally, its dtype will be converted to
            ``dtype=np.float32``. If a sparse matrix is provided, it will
            be converted to a sparse ``csr_matrix``.

        Returns
        -------
        X_leaves : array-like of shape (n_samples, n_estimators)
            For each datapoint x in X and for each tree in the ensemble,
            return the index of the leaf x ends up in each estimator.
        
