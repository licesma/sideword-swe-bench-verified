---
style: numpy
---

## <module> {doc}
Fast Gradient Boosting decision trees for classification and regression.

## <module> {lead}
Author: Nicolas Hug

## <module>#call:_LOSSES.update {lead}
TODO(1.3): Remove "binary_crossentropy" and "categorical_crossentropy"

## _update_leaves_values {doc}
Update the leaf values to be predicted by the tree.

    Update equals:
        loss.fit_intercept_only(y_true - raw_prediction)

    This is only applied if loss.need_update_leaves_values is True.
    Note: It only works, if the loss is a function of the residual, as is the
    case for AbsoluteError and PinballLoss. Otherwise, one would need to get
    the minimum of loss(y_true, raw_prediction + x) in x. A few examples:
      - AbsoluteError: median(y_true - raw_prediction).
      - PinballLoss: quantile(y_true - raw_prediction).
    See also notes about need_update_leaves_values in BaseLoss.
    

## _update_leaves_values#for:leaf in grower.finalized_leaves {lead}
TODO: Ideally this should be computed in parallel over the leaves using something
similar to _update_raw_predictions(), but this requires a cython version of
median().

## _update_leaves_values#for:leaf in grower.finalized_leaves/assign:leaf.value {post}
Note that the regularization is ignored here

## BaseHistGradientBoosting {doc}
Base class for histogram-based gradient boosting estimators.

## BaseHistGradientBoosting._validate_parameters {doc}
Validate parameters passed to __init__.

        The parameters that are directly passed to the grower are checked in
        TreeGrower.

## BaseHistGradientBoosting._finalize_sample_weight {doc}
Finalize sample weight.

        Used by subclasses to adjust sample_weights. This is useful for implementing
        class weights.
        

## BaseHistGradientBoosting._check_categories {doc}
Check and validate categorical features in X

        Return
        ------
        is_categorical : ndarray of shape (n_features,) or None, dtype=bool
            Indicates whether a feature is categorical. If no feature is
            categorical, this is None.
        known_categories : list of size n_features or None
            The list contains, for each feature:
                - an array of shape (n_categories,) with the unique cat values
                - None if the feature is not categorical
            None if no feature is categorical.
        

## BaseHistGradientBoosting._check_categories#if:categorical_features.dtype.kind in ("U", "O")/if:not hasattr(self, "feature_names_in_") {lead}
check for feature names

## BaseHistGradientBoosting._check_categories#if:categorical_features.dtype.kind in ("U", "O")/elif:categorical_features.dtype.kind == "i"/if:np.max(categorical_features) >= n_features or np.min(categorical_features) < 0 {lead}
check for categorical features as indices

## BaseHistGradientBoosting._check_categories#assign:known_categories {lead}
Compute the known categories in the training data. We cannot do this
in the BinMapper because it only gets a fraction of the training data
when early stopping is enabled.

## BaseHistGradientBoosting._check_interaction_cst {doc}
Check and validation for interaction constraints.

## BaseHistGradientBoosting._check_interaction_cst#assign:rest {lead}
Add all not listed features as own group by default.

## BaseHistGradientBoosting.fit {doc}
Fit the gradient boosting model.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The input samples.

        y : array-like of shape (n_samples,)
            Target values.

        sample_weight : array-like of shape (n_samples,) default=None
            Weights of training data.

            .. versionadded:: 0.23

        Returns
        -------
        self : object
            Fitted estimator.
        

## BaseHistGradientBoosting.fit#assign:acc_find_split_time {trail}
time spent finding the best splits

## BaseHistGradientBoosting.fit#assign:acc_apply_split_time {trail}
time spent splitting nodes

## BaseHistGradientBoosting.fit#assign:acc_compute_hist_time {trail}
time spent computing histograms

## BaseHistGradientBoosting.fit#assign:acc_prediction_time {lead}
time spent predicting X for gradient and hessians update

## BaseHistGradientBoosting.fit#if:sample_weight is not None {lead}
Do not create unit sample weights by default to later skip some
computation

## BaseHistGradientBoosting._fitted_with_sw {lead}
TODO: remove when PDP supports sample weights

## BaseHistGradientBoosting.fit#if:not (self.warm_start and self._is_fitted()) {lead}
When warm starting, we want to re-use the same seed that was used
the first time fit was called (e.g. for subsampling or for the
train/val split).

## BaseHistGradientBoosting.fit#assign:n_samples, self._n_features {lead}
used for validation in predict

## BaseHistGradientBoosting.fit#assign:interaction_cst {lead}
Encode constraints into a list of sets of features indices (integers).

## BaseHistGradientBoosting._in_fit {lead}
we need this stateful variable to tell raw_predict() that it was
called from fit() (this current method), and that the data it has
received is pre-binned.
predicting is faster on pre-binned data, so we want early stopping
predictions to be made on pre-binned data. Unfortunately the _scorer
can only call predict() or predict_proba(), not raw_predict(), and
there's no way to tell the scorer that it needs to predict binned
data.

## BaseHistGradientBoosting.fit#assign:n_threads {lead}
`_openmp_effective_n_threads` is used to take cgroups CPU quotes
into account when determine the maximum number of threads to use.

## BaseHistGradientBoosting._use_validation_data {lead}
create validation data if needed

## BaseHistGradientBoosting.fit#if:self.do_early_stopping_ and self._use_validation_data/assign:stratify {lead}
stratify for classification
instead of checking predict_proba, loss.n_classes >= 2 would also work

## BaseHistGradientBoosting.fit#if:self.do_early_stopping_ and self._use_validation_data/if:sample_weight is None {lead}
Save the state of the RNG for the training and validation split.
This is needed in order to have the same split when using
warm starting.

## BaseHistGradientBoosting.fit#if:self.do_early_stopping_ and self._use_validation_data/if:sample_weight is None/else/assign:( X_train, X_val, y_train, y_val, sample_weight_train, sample_weight_val, ) {lead}
TODO: incorporate sample_weight in sampling here, as well as
stratify

## BaseHistGradientBoosting.fit#assign:n_bins {lead}
Bin the data
For ease of use of the API, the user-facing GBDT classes accept the
parameter max_bins, which doesn't take into account the bin for
missing values (which is always allocated). However, since max_bins
isn't the true maximal number of bins, all other private classes
(binmapper, histbuilder...) accept n_bins instead, which is the
actual total number of bins. Everywhere in the code, the
convention is that n_bins == max_bins + 1

## BaseHistGradientBoosting.fit#assign:n_bins {trail}
+ 1 for missing values

## BaseHistGradientBoosting.fit#assign:has_missing_values {lead}
Uses binned data to check for missing values

## BaseHistGradientBoosting.fit#if:not (self._is_fitted() and self.warm_start) {lead}
First time calling fit, or no warm start

## BaseHistGradientBoosting.fit#if:not (self._is_fitted() and self.warm_start)/call:self._clear_state {lead}
Clear random state and score attributes

## BaseHistGradientBoosting._baseline_prediction {lead}
initialize raw_predictions: those are the accumulated values
predicted by the trees for the training data. raw_predictions has
shape (n_samples, n_trees_per_iteration) where
n_trees_per_iterations is n_classes in multiclass classification,
else 1.
self._baseline_prediction has shape (1, n_trees_per_iteration)

## BaseHistGradientBoosting.fit#if:not (self._is_fitted() and self.warm_start)/assign:self._predictors {lead}
predictors is a matrix (list of lists) of TreePredictor objects
with shape (n_iter_, n_trees_per_iteration)

## BaseHistGradientBoosting._scorer {lead}
Initialize structures and attributes related to early stopping

## BaseHistGradientBoosting._scorer {trail}
set if scoring != loss

## BaseHistGradientBoosting.fit#if:not (self._is_fitted() and self.warm_start)/assign:raw_predictions_val {trail}
set if scoring == loss and use val

## BaseHistGradientBoosting.fit#if:not (self._is_fitted() and self.warm_start)/if:self.do_early_stopping_/if:self.scoring == "loss" {lead}
populate train_score and validation_score with the
predictions of the initial model (before the first tree)

## BaseHistGradientBoosting.fit#if:not (self._is_fitted() and self.warm_start)/if:self.do_early_stopping_/if:self.scoring == "loss"/if:self._use_validation_data {lead}
we're going to compute scoring w.r.t the loss. As losses
take raw predictions as input (unlike the scorers), we
can optimize a bit and avoid repeating computing the
predictions of the previous trees. We'll re-use
raw_predictions (as it's needed for training anyway) for
evaluating the training loss, and create
raw_predictions_val for storing the raw predictions of
the validation data.

## BaseHistGradientBoosting.fit#if:not (self._is_fitted() and self.warm_start)/if:self.do_early_stopping_/if:self.scoring == "loss"/else/assign:self._scorer/arg:self {post}
_scorer is a callable with signature (est, X, y) and
calls est.predict() or est.predict_proba() depending on
its nature.
Unfortunately, each call to _scorer() will compute
the predictions of all the trees. So we use a subset of
the training set to compute train scores.

## BaseHistGradientBoosting.fit#if:not (self._is_fitted() and self.warm_start)/if:self.do_early_stopping_/if:self.scoring == "loss"/else/assign:( X_binned_small_train, y_small_train, sample_weight_small_train, ) {lead}
Compute the subsample set

## BaseHistGradientBoosting.fit#if:not (self._is_fitted() and self.warm_start)/else {lead}
warm start: this is not the first time fit was called

## BaseHistGradientBoosting.fit#if:not (self._is_fitted() and self.warm_start)/else/if:self.max_iter < self.n_iter_ {lead}
Check that the maximum number of iterations is not smaller
than the number of iterations from the previous fit

## BaseHistGradientBoosting.fit#if:not (self._is_fitted() and self.warm_start)/else/assign:self.train_score_ {lead}
Convert array attributes to lists

## BaseHistGradientBoosting.fit#if:not (self._is_fitted() and self.warm_start)/else/assign:raw_predictions {lead}
Compute raw predictions

## BaseHistGradientBoosting.fit#if:not (self._is_fitted() and self.warm_start)/else/if:self.do_early_stopping_ and self.scoring != "loss"/assign:( X_binned_small_train, y_small_train, sample_weight_small_train, ) {lead}
Compute the subsample set

## BaseHistGradientBoosting.fit#if:not (self._is_fitted() and self.warm_start)/else/assign:predictors {lead}
Get the predictors from the previous fit

## BaseHistGradientBoosting.fit#assign:gradient, hessian {lead}
initialize gradients and hessians (empty arrays).
shape = (n_samples, n_trees_per_iteration).

## BaseHistGradientBoosting.fit#for:iteration in range(begin_at_stage, self.max_iter)/if:self._loss.constant_hessian {lead}
Update gradients and hessians, inplace
Note that self._loss expects shape (n_samples,) for
n_trees_per_iteration = 1 else shape (n_samples, n_trees_per_iteration).

## BaseHistGradientBoosting.fit#for:iteration in range(begin_at_stage, self.max_iter)/call:predictors.append {lead}
Append a list since there may be more than 1 predictor per iter

## BaseHistGradientBoosting.fit#for:iteration in range(begin_at_stage, self.max_iter)/if:gradient.ndim == 1 {lead}
2-d views of shape (n_samples, n_trees_per_iteration_) or (n_samples, 1)
on gradient and hessian to simplify the loop over n_trees_per_iteration_.

## BaseHistGradientBoosting.fit#for:iteration in range(begin_at_stage, self.max_iter)/for:k in range(self.n_trees_per_iteration_) {lead}
Build `n_trees_per_iteration` trees.

## BaseHistGradientBoosting.fit#for:iteration in range(begin_at_stage, self.max_iter)/for:k in range(self.n_trees_per_iteration_)/assign:tic_pred {lead}
Update raw_predictions with the predictions of the newly
created tree.

## BaseHistGradientBoosting.fit#for:iteration in range(begin_at_stage, self.max_iter)/if:self.do_early_stopping_/if:self.scoring == "loss"/if:self._use_validation_data {lead}
Update raw_predictions_val with the newest tree(s)

## BaseHistGradientBoosting.fit#for:iteration in range(begin_at_stage, self.max_iter)/if:should_early_stop {lead}
maybe we could also early stop if all the trees are stumps?

## BaseHistGradientBoosting.fit#del:self._in_fit {trail}
hard delete so we're sure it can't be used anymore

## BaseHistGradientBoosting._clear_state {doc}
Clear the state of the gradient boosting model.

## BaseHistGradientBoosting._get_small_trainset {doc}
Compute the indices of the subsample set and return this set.

        For efficiency, we need to subsample the training set to compute scores
        with scorers.
        

## BaseHistGradientBoosting._get_small_trainset#assign:subsample_size {lead}
TODO: incorporate sample_weights here in `resample`

## BaseHistGradientBoosting._check_early_stopping_scorer {doc}
Check if fitting should be early-stopped based on scorer.

        Scores are computed on validation data or on training data.
        

## BaseHistGradientBoosting._check_early_stopping_loss {doc}
Check if fitting should be early-stopped based on loss.

        Scores are computed on validation data or on training data.
        

## BaseHistGradientBoosting._should_stop {doc}

        Return True (do early stopping) if the last n scores aren't better
        than the (n-1)th-to-last score, up to some tolerance.
        

## BaseHistGradientBoosting._should_stop#assign:reference_score {lead}
A higher score is always better. Higher tol means that it will be
harder for subsequent iteration to be considered an improvement upon
the reference score, and therefore it is more likely to early stop
because of the lack of significant improvement.

## BaseHistGradientBoosting._bin_data {doc}
Bin data X.

        If is_training_data, then fit the _bin_mapper attribute.
        Else, the binned data is converted to a C-contiguous array.
        

## BaseHistGradientBoosting._bin_data#if:is_training_data/assign:X_binned/arg:X {trail}
F-aligned array

## BaseHistGradientBoosting._bin_data#if:is_training_data/else/assign:X_binned~1/arg:X {trail}
F-aligned array

## BaseHistGradientBoosting._bin_data#if:is_training_data/else/assign:X_binned~2 {lead}
We convert the array to C-contiguous since predicting is faster
with this layout (training is faster on F-arrays though)

## BaseHistGradientBoosting._print_iteration_stats {doc}
Print info about the current fitting iteration.

## BaseHistGradientBoosting._print_iteration_stats#if:self.do_early_stopping_/if:self.scoring == "loss"/assign:factor {trail}
score_ arrays contain the negative loss

## BaseHistGradientBoosting._raw_predict {doc}
Return the sum of the leaves values over all predictors.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The input samples.
        n_threads : int, default=None
            Number of OpenMP threads to use. `_openmp_effective_n_threads` is called
            to determine the effective number of threads use, which takes cgroups CPU
            quotes into account. See the docstring of `_openmp_effective_n_threads`
            for details.

        Returns
        -------
        raw_predictions : array, shape (n_samples, n_trees_per_iteration)
            The raw predicted values.
        

## BaseHistGradientBoosting._raw_predict#assign:n_threads {lead}
We intentionally decouple the number of threads used at prediction
time from the number of threads used at fit time because the model
can be deployed on a different machine for prediction purposes.

## BaseHistGradientBoosting._predict_iterations {doc}
Add the predictions of the predictors to raw_predictions.

## BaseHistGradientBoosting._staged_raw_predict {doc}
Compute raw predictions of ``X`` for each iteration.

        This method allows monitoring (i.e. determine error on testing set)
        after each stage.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The input samples.

        Yields
        ------
        raw_predictions : generator of ndarray of shape \
            (n_samples, n_trees_per_iteration)
            The raw predictions of the input samples. The order of the
            classes corresponds to that in the attribute :term:`classes_`.
        

## BaseHistGradientBoosting._staged_raw_predict#assign:n_threads {lead}
We intentionally decouple the number of threads used at prediction
time from the number of threads used at fit time because the model
can be deployed on a different machine for prediction purposes.

## BaseHistGradientBoosting._compute_partial_dependence_recursion {doc}
Fast partial dependence computation.

        Parameters
        ----------
        grid : ndarray, shape (n_samples, n_target_features)
            The grid points on which the partial dependence should be
            evaluated.
        target_features : ndarray, shape (n_target_features)
            The set of target features for which the partial dependence
            should be evaluated.

        Returns
        -------
        averaged_predictions : ndarray, shape \
                (n_trees_per_iteration, n_samples)
            The value of the partial dependence function on each grid point.
        

## BaseHistGradientBoosting._compute_partial_dependence_recursion#for:predictors_of_ith_iteration in self._predictors {post}
Note that the learning rate is already accounted for in the leaves
values.

## BaseHistGradientBoosting.n_iter_ {doc}
Number of iterations of the boosting process.

## HistGradientBoostingRegressor.predict {doc}
Predict values for X.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            The input samples.

        Returns
        -------
        y : ndarray, shape (n_samples,)
            The predicted values.
        

## HistGradientBoostingRegressor.predict#return {lead}
Return inverse link of raw predictions after converting
shape (n_samples, 1) to (n_samples,)

## HistGradientBoostingRegressor.staged_predict {doc}
Predict regression target for each iteration.

        This method allows monitoring (i.e. determine error on testing set)
        after each stage.

        .. versionadded:: 0.24

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The input samples.

        Yields
        ------
        y : generator of ndarray of shape (n_samples,)
            The predicted values of the input samples, for each iteration.
        

## HistGradientBoostingRegressor.n_trees_per_iteration_ {lead}
Just convert y to the expected dtype

## HistGradientBoostingRegressor._encode_y#if:self.loss == "gamma"/if:not np.all(y > 0) {lead}
Ensure y > 0

## HistGradientBoostingRegressor._encode_y#if:self.loss == "gamma"/elif:self.loss == "poisson"/if:not (np.all(y >= 0) and np.sum(y) > 0) {lead}
Ensure y >= 0 and sum(y) > 0

## HistGradientBoostingClassifier._parameter_constraints {lead}
TODO(1.3): Remove "binary_crossentropy", "categorical_crossentropy", "auto"

## HistGradientBoostingClassifier._finalize_sample_weight {doc}
Adjust sample_weights with class_weights.

## HistGradientBoostingClassifier.predict {doc}
Predict classes for X.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            The input samples.

        Returns
        -------
        y : ndarray, shape (n_samples,)
            The predicted classes.
        

## HistGradientBoostingClassifier.predict#assign:encoded_classes {lead}
TODO: This could be done in parallel

## HistGradientBoostingClassifier.staged_predict {doc}
Predict classes at each iteration.

        This method allows monitoring (i.e. determine error on testing set)
        after each stage.

        .. versionadded:: 0.24

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The input samples.

        Yields
        ------
        y : generator of ndarray of shape (n_samples,)
            The predicted classes of the input samples, for each iteration.
        

## HistGradientBoostingClassifier.predict_proba {doc}
Predict class probabilities for X.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            The input samples.

        Returns
        -------
        p : ndarray, shape (n_samples, n_classes)
            The class probabilities of the input samples.
        

## HistGradientBoostingClassifier.staged_predict_proba {doc}
Predict class probabilities at each iteration.

        This method allows monitoring (i.e. determine error on testing set)
        after each stage.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The input samples.

        Yields
        ------
        y : generator of ndarray of shape (n_samples,)
            The predicted class probabilities of the input samples,
            for each iteration.
        

## HistGradientBoostingClassifier.decision_function {doc}
Compute the decision function of ``X``.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            The input samples.

        Returns
        -------
        decision : ndarray, shape (n_samples,) or \
                (n_samples, n_trees_per_iteration)
            The raw predicted values (i.e. the sum of the trees leaves) for
            each sample. n_trees_per_iteration is equal to the number of
            classes in multiclass classification.
        

## HistGradientBoostingClassifier.staged_decision_function {doc}
Compute decision function of ``X`` for each iteration.

        This method allows monitoring (i.e. determine error on testing set)
        after each stage.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The input samples.

        Yields
        ------
        decision : generator of ndarray of shape (n_samples,) or \
                (n_samples, n_trees_per_iteration)
            The decision function of the input samples, which corresponds to
            the raw values predicted from the trees of the ensemble . The
            classes corresponds to that in the attribute :term:`classes_`.
        

## HistGradientBoostingClassifier._encode_y#call:check_classification_targets {lead}
encode classes into 0 ... n_classes - 1 and sets attributes classes_
and n_trees_per_iteration_

## HistGradientBoostingClassifier.n_trees_per_iteration_ {lead}
only 1 tree for binary classification. For multiclass classification,
we build 1 tree per class.

## HistGradientBoostingClassifier._get_loss#if:self.loss in ("auto", "binary_crossentropy", "categorical_crossentropy") {lead}
TODO(1.3): Remove "auto", "binary_crossentropy", "categorical_crossentropy"
