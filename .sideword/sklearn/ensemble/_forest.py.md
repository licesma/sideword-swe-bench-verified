---
style: numpy
---

## <module> {doc}

Forest of trees-based ensemble methods.

Those methods include random forests and extremely randomized trees.

The module structure is the following:

- The ``BaseForest`` base class implements a common ``fit`` method for all
  the estimators in the module. The ``fit`` method of the base ``Forest``
  class calls the ``fit`` method of each sub-estimator on random samples
  (with replacement, a.k.a. bootstrap) of the training set.

  The init of the sub-estimator is further delegated to the
  ``BaseEnsemble`` constructor.

- The ``ForestClassifier`` and ``ForestRegressor`` base classes further
  implement the prediction logic by computing an average of the predicted
  outcomes of the sub-estimators.

- The ``RandomForestClassifier`` and ``RandomForestRegressor`` derived
  classes provide the user with concrete implementations of
  the forest ensemble method using classical, deterministic
  ``DecisionTreeClassifier`` and ``DecisionTreeRegressor`` as
  sub-estimator implementations.

- The ``ExtraTreesClassifier`` and ``ExtraTreesRegressor`` derived
  classes provide the user with concrete implementations of the
  forest ensemble method using the extremely randomized trees
  ``ExtraTreeClassifier`` and ``ExtraTreeRegressor`` as
  sub-estimator implementations.

Single and multi-output problems are both handled.


## <module> {lead}
Authors: Gilles Louppe <g.louppe@gmail.com>
         Brian Holt <bdholt1@gmail.com>
         Joly Arnaud <arnaud.v.joly@gmail.com>
         Fares Hedayati <fares.hedayati@gmail.com>

License: BSD 3 clause

## _get_n_samples_bootstrap {doc}

    Get the number of samples in a bootstrap sample.

    Parameters
    ----------
    n_samples : int
        Number of samples in the dataset.
    max_samples : int or float
        The maximum number of samples to draw from the total available:
            - if float, this indicates a fraction of the total and should be
              the interval `(0.0, 1.0]`;
            - if int, this indicates the exact number of samples;
            - if None, this indicates the total number of samples.

    Returns
    -------
    n_samples_bootstrap : int
        The total number of samples to draw for the bootstrap sample.
    

## _generate_sample_indices {doc}

    Private function used to _parallel_build_trees function.

## _generate_unsampled_indices {doc}

    Private function used to forest._set_oob_score function.

## _parallel_build_trees {doc}

    Private function used to fit a single tree in parallel.

## BaseForest {doc}

    Base class for forests of trees.

    Warning: This class should not be used directly. Use derived classes
    instead.
    

## BaseForest.apply {doc}

        Apply trees in the forest to X, return leaf indices.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input samples. Internally, its dtype will be converted to
            ``dtype=np.float32``. If a sparse matrix is provided, it will be
            converted into a sparse ``csr_matrix``.

        Returns
        -------
        X_leaves : ndarray of shape (n_samples, n_estimators)
            For each datapoint x in X and for each tree in the forest,
            return the index of the leaf x ends up in.
        

## BaseForest.decision_path {doc}

        Return the decision path in the forest.

        .. versionadded:: 0.18

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input samples. Internally, its dtype will be converted to
            ``dtype=np.float32``. If a sparse matrix is provided, it will be
            converted into a sparse ``csr_matrix``.

        Returns
        -------
        indicator : sparse matrix of shape (n_samples, n_nodes)
            Return a node indicator matrix where non zero elements indicates
            that the samples goes through the nodes. The matrix is of CSR
            format.

        n_nodes_ptr : ndarray of shape (n_estimators + 1,)
            The columns from indicator[n_nodes_ptr[i]:n_nodes_ptr[i+1]]
            gives the indicator value for the i-th estimator.
        

## BaseForest.fit {doc}

        Build a forest of trees from the training set (X, y).

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The training input samples. Internally, its dtype will be converted
            to ``dtype=np.float32``. If a sparse matrix is provided, it will be
            converted into a sparse ``csc_matrix``.

        y : array-like of shape (n_samples,) or (n_samples, n_outputs)
            The target values (class labels in classification, real numbers in
            regression).

        sample_weight : array-like of shape (n_samples,), default=None
            Sample weights. If None, then samples are equally weighted. Splits
            that would create child nodes with net zero or negative weight are
            ignored while searching for a split in each node. In the case of
            classification, splits are also ignored if they would result in any
            single class carrying a negative weight in either child node.

        Returns
        -------
        self : object
            Fitted estimator.
        

## BaseForest.fit#if:issparse(y) {lead}
Validate or convert input data

## BaseForest.fit#if:issparse(X)/call:X.sort_indices {lead}
Pre-sort indices to avoid that each individual tree of the
ensemble sorts the indices.

## BaseForest.fit#if:y.ndim == 1/assign:y {lead}
reshape is necessary to preserve the data contiguity against vs
[:, np.newaxis] that does not.

## BaseForest.fit#if:isinstance(self, (RandomForestRegressor, ExtraTreesRegressor))/if:self.max_features == "auto" {lead}
TODO(1.3): Remove "auto"

## BaseForest.fit#if:isinstance(self, (RandomForestRegressor, ExtraTreesRegressor))/elif:isinstance(self, (RandomForestClassifier, ExtraTreesClassifier))/if:self.max_features == "auto" {lead}
TODO(1.3): Remove "auto"

## BaseForest.estimators_ {lead}
Free allocated memory, if any

## BaseForest.fit#if:n_more_estimators < 0/else/if:self.warm_start and len(self.estimators_) > 0/call:random_state.randint {lead}
We draw from the random state to get the random state we
would have got if we hadn't used a warm_start.

## BaseForest.fit#if:n_more_estimators < 0/else/assign:trees~2 {lead}
Parallel loop: we prefer the threading backend as the Cython code
for fitting the trees is internally releasing the Python GIL
making threading more efficient than multiprocessing in
that case. However, for joblib 0.12+ we respect any
parallel_backend contexts set at a higher level,
since correctness does not rely on using threads.

## BaseForest.fit#if:n_more_estimators < 0/else/call:self.estimators_.extend {lead}
Collect newly grown trees

## BaseForest.fit#if:self.oob_score/if:y_type in ("multiclass-multioutput", "unknown")/raise:ValueError {lead}
FIXME: we could consider to support multiclass-multioutput if
we introduce or reuse a constructor parameter (e.g.
oob_score) allowing our user to pass a callable defining the
scoring strategy on OOB sample.

## BaseForest.fit#if:hasattr(self, "classes_") and self.n_outputs_ == 1 {lead}
Decapsulate classes_ attributes

## BaseForest._set_oob_score_and_attributes {doc}
Compute and set the OOB score and attributes.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The data matrix.
        y : ndarray of shape (n_samples, n_outputs)
            The target matrix.
        scoring_function : callable, default=None
            Scoring function for OOB score. Default depends on whether
            this is a regression (R2 score) or classification problem
            (accuracy score).
        

## BaseForest._compute_oob_predictions {doc}
Compute and set the OOB score.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The data matrix.
        y : ndarray of shape (n_samples, n_outputs)
            The target matrix.

        Returns
        -------
        oob_pred : ndarray of shape (n_samples, n_classes, n_outputs) or \
                (n_samples, 1, n_outputs)
            The OOB predictions.
        

## BaseForest._compute_oob_predictions#if:issparse(X) {lead}
Prediction requires X to be in CSR format

## BaseForest._compute_oob_predictions#if:is_classifier(self) and hasattr(self, "n_classes_")/assign:oob_pred_shape {lead}
n_classes_ is a ndarray at this stage
all the supported type of target will have the same number of
classes in all outputs

## BaseForest._compute_oob_predictions#if:is_classifier(self) and hasattr(self, "n_classes_")/else/assign:oob_pred_shape {lead}
for regression, n_classes_ does not exist and we create an empty
axis to be consistent with the classification case and make
the array operations compatible with the 2 settings

## BaseForest._validate_y_class_weight#return {lead}
Default implementation

## BaseForest._validate_X_predict {doc}

        Validate X whenever one tries to predict, apply, predict_proba.

## BaseForest.feature_importances_ {doc}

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
        

## _accumulate_prediction {doc}

    This is a utility function for joblib's Parallel.

    It can't go locally in ForestClassifier or ForestRegressor, because joblib
    complains that it cannot pickle it when placed there.
    

## ForestClassifier {doc}

    Base class for forest of trees-based classifiers.

    Warning: This class should not be used directly. Use derived classes
    instead.
    

## ForestClassifier._get_oob_predictions {doc}
Compute the OOB predictions for an individual tree.

        Parameters
        ----------
        tree : DecisionTreeClassifier object
            A single decision tree classifier.
        X : ndarray of shape (n_samples, n_features)
            The OOB samples.

        Returns
        -------
        y_pred : ndarray of shape (n_samples, n_classes, n_outputs)
            The OOB associated predictions.
        

## ForestClassifier._get_oob_predictions#if:y_pred.ndim == 2/assign:y_pred {lead}
binary and multiclass

## ForestClassifier._get_oob_predictions#if:y_pred.ndim == 2/else/assign:y_pred {lead}
Roll the first `n_outputs` axis to the last axis. We will reshape
from a shape of (n_outputs, n_samples, n_classes) to a shape of
(n_samples, n_classes, n_outputs).

## ForestClassifier._set_oob_score_and_attributes {doc}
Compute and set the OOB score and attributes.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The data matrix.
        y : ndarray of shape (n_samples, n_outputs)
            The target matrix.
        scoring_function : callable, default=None
            Scoring function for OOB score. Defaults to `accuracy_score`.
        

## ForestClassifier._set_oob_score_and_attributes#if:self.oob_decision_function_.shape[-1] == 1/assign:self.oob_decision_function_ {lead}
drop the n_outputs axis if there is a single output

## ForestClassifier.predict {doc}

        Predict class for X.

        The predicted class of an input sample is a vote by the trees in
        the forest, weighted by their probability estimates. That is,
        the predicted class is the one with highest mean probability
        estimate across the trees.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input samples. Internally, its dtype will be converted to
            ``dtype=np.float32``. If a sparse matrix is provided, it will be
            converted into a sparse ``csr_matrix``.

        Returns
        -------
        y : ndarray of shape (n_samples,) or (n_samples, n_outputs)
            The predicted classes.
        

## ForestClassifier.predict#if:self.n_outputs_ == 1/else/assign:class_type {lead}
all dtypes should be the same, so just take the first

## ForestClassifier.predict_proba {doc}

        Predict class probabilities for X.

        The predicted class probabilities of an input sample are computed as
        the mean predicted class probabilities of the trees in the forest.
        The class probability of a single tree is the fraction of samples of
        the same class in a leaf.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input samples. Internally, its dtype will be converted to
            ``dtype=np.float32``. If a sparse matrix is provided, it will be
            converted into a sparse ``csr_matrix``.

        Returns
        -------
        p : ndarray of shape (n_samples, n_classes), or a list of such arrays
            The class probabilities of the input samples. The order of the
            classes corresponds to that in the attribute :term:`classes_`.
        

## ForestClassifier.predict_proba#assign:X {lead}
Check data

## ForestClassifier.predict_proba#assign:n_jobs, _, _ {lead}
Assign chunk of trees to jobs

## ForestClassifier.predict_proba#assign:all_proba {lead}
avoid storing the output of every estimator by summing them here

## ForestClassifier.predict_log_proba {doc}

        Predict class log-probabilities for X.

        The predicted class log-probabilities of an input sample is computed as
        the log of the mean predicted class probabilities of the trees in the
        forest.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input samples. Internally, its dtype will be converted to
            ``dtype=np.float32``. If a sparse matrix is provided, it will be
            converted into a sparse ``csr_matrix``.

        Returns
        -------
        p : ndarray of shape (n_samples, n_classes), or a list of such arrays
            The class probabilities of the input samples. The order of the
            classes corresponds to that in the attribute :term:`classes_`.
        

## ForestRegressor {doc}

    Base class for forest of trees-based regressors.

    Warning: This class should not be used directly. Use derived classes
    instead.
    

## ForestRegressor.predict {doc}

        Predict regression target for X.

        The predicted regression target of an input sample is computed as the
        mean predicted regression targets of the trees in the forest.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input samples. Internally, its dtype will be converted to
            ``dtype=np.float32``. If a sparse matrix is provided, it will be
            converted into a sparse ``csr_matrix``.

        Returns
        -------
        y : ndarray of shape (n_samples,) or (n_samples, n_outputs)
            The predicted values.
        

## ForestRegressor.predict#assign:X {lead}
Check data

## ForestRegressor.predict#assign:n_jobs, _, _ {lead}
Assign chunk of trees to jobs

## ForestRegressor.predict#if:self.n_outputs_ > 1 {lead}
avoid storing the output of every estimator by summing them here

## ForestRegressor.predict#assign:lock {lead}
Parallel loop

## ForestRegressor._get_oob_predictions {doc}
Compute the OOB predictions for an individual tree.

        Parameters
        ----------
        tree : DecisionTreeRegressor object
            A single decision tree regressor.
        X : ndarray of shape (n_samples, n_features)
            The OOB samples.

        Returns
        -------
        y_pred : ndarray of shape (n_samples, 1, n_outputs)
            The OOB associated predictions.
        

## ForestRegressor._get_oob_predictions#if:y_pred.ndim == 1/assign:y_pred {lead}
single output regression

## ForestRegressor._get_oob_predictions#if:y_pred.ndim == 1/else/assign:y_pred {lead}
multioutput regression

## ForestRegressor._set_oob_score_and_attributes {doc}
Compute and set the OOB score and attributes.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The data matrix.
        y : ndarray of shape (n_samples, n_outputs)
            The target matrix.
        scoring_function : callable, default=None
            Scoring function for OOB score. Defaults to `r2_score`.
        

## ForestRegressor._set_oob_score_and_attributes#if:self.oob_prediction_.shape[-1] == 1/assign:self.oob_prediction_ {lead}
drop the n_outputs axis if there is a single output

## ForestRegressor._compute_partial_dependence_recursion {doc}
Fast partial dependence computation.

        Parameters
        ----------
        grid : ndarray of shape (n_samples, n_target_features)
            The grid points on which the partial dependence should be
            evaluated.
        target_features : ndarray of shape (n_target_features)
            The set of target features for which the partial dependence
            should be evaluated.

        Returns
        -------
        averaged_predictions : ndarray of shape (n_samples,)
            The value of the partial dependence function on each grid point.
        

## ForestRegressor._compute_partial_dependence_recursion#for:tree in self.estimators_/call:tree.tree_.compute_partial_dependence {lead}
Note: we don't sum in parallel because the GIL isn't released in
the fast method.

## ForestRegressor._compute_partial_dependence_recursion#assign:averaged_predictions~2 {lead}
Average over the forest

## RandomTreesEmbedding.fit {doc}

        Fit estimator.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input samples. Use ``dtype=np.float32`` for maximum
            efficiency. Sparse matrices are also supported, use sparse
            ``csc_matrix`` for maximum efficiency.

        y : Ignored
            Not used, present for API consistency by convention.

        sample_weight : array-like of shape (n_samples,), default=None
            Sample weights. If None, then samples are equally weighted. Splits
            that would create child nodes with net zero or negative weight are
            ignored while searching for a split in each node. In the case of
            classification, splits are also ignored if they would result in any
            single class carrying a negative weight in either child node.

        Returns
        -------
        self : object
            Returns the instance itself.
        

## RandomTreesEmbedding.fit#call:self.fit_transform {lead}
Parameters are validated in fit_transform

## RandomTreesEmbedding.fit_transform {doc}

        Fit estimator and transform dataset.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Input data used to build forests. Use ``dtype=np.float32`` for
            maximum efficiency.

        y : Ignored
            Not used, present for API consistency by convention.

        sample_weight : array-like of shape (n_samples,), default=None
            Sample weights. If None, then samples are equally weighted. Splits
            that would create child nodes with net zero or negative weight are
            ignored while searching for a split in each node. In the case of
            classification, splits are also ignored if they would result in any
            single class carrying a negative weight in either child node.

        Returns
        -------
        X_transformed : sparse matrix of shape (n_samples, n_out)
            Transformed dataset.
        

## RandomTreesEmbedding.get_feature_names_out {doc}
Get output feature names for transformation.

        Parameters
        ----------
        input_features : array-like of str or None, default=None
            Only used to validate feature names with the names seen in :meth:`fit`.

        Returns
        -------
        feature_names_out : ndarray of str objects
            Transformed feature names, in the format of
            `randomtreesembedding_{tree}_{leaf}`, where `tree` is the tree used
            to generate the leaf and `leaf` is the index of a leaf node
            in that tree. Note that the node indexing scheme is used to
            index both nodes with children (split nodes) and leaf nodes.
            Only the latter can be present as output features.
            As a consequence, there are missing indices in the output
            feature names.
        

## RandomTreesEmbedding.transform {doc}

        Transform dataset.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Input data to be transformed. Use ``dtype=np.float32`` for maximum
            efficiency. Sparse matrices are also supported, use sparse
            ``csr_matrix`` for maximum efficiency.

        Returns
        -------
        X_transformed : sparse matrix of shape (n_samples, n_out)
            Transformed dataset.
        
