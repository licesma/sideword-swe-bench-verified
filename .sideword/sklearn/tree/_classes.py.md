---
style: numpy
---

## <module> {doc}

This module gathers tree-based methods, including decision, regression and
randomized trees. Single and multi-output problems are both handled.


## <module>#import:numbers~1 {lead}
Authors: Gilles Louppe <g.louppe@gmail.com>
         Peter Prettenhofer <peter.prettenhofer@gmail.com>
         Brian Holt <bdholt1@gmail.com>
         Noel Dawe <noel@dawe.me>
         Satrajit Gosh <satrajit.ghosh@gmail.com>
         Joly Arnaud <arnaud.v.joly@gmail.com>
         Fares Hedayati <fares.hedayati@gmail.com>
         Nelson Liu <nelson@nelsonliu.me>

License: BSD 3 clause

## DTYPE {lead}
=============================================================================
Types and constants
=============================================================================

## BaseDecisionTree {lead}
=============================================================================
Base decision tree
=============================================================================

## BaseDecisionTree {doc}
Base class for decision trees.

    Warning: This class should not be used directly.
    Use derived classes instead.
    

## BaseDecisionTree.get_depth {doc}
Return the depth of the decision tree.

        The depth of a tree is the maximum distance between the root
        and any leaf.

        Returns
        -------
        self.tree_.max_depth : int
            The maximum depth of the tree.
        

## BaseDecisionTree.get_n_leaves {doc}
Return the number of leaves of the decision tree.

        Returns
        -------
        self.tree_.n_leaves : int
            Number of leaves.
        

## BaseDecisionTree.fit#if:check_input/assign:check_X_params {lead}
Need to validate separately here.
We can't pass multi_output=True because that would allow y to be
csr.

## BaseDecisionTree.fit#assign:n_samples, self.n_features_in_ {lead}
Determine output settings

## BaseDecisionTree.fit#if:y.ndim == 1/assign:y {lead}
reshape is necessary to preserve the data contiguity against vs
[:, np.newaxis] that does not.

## BaseDecisionTree.fit#if:isinstance(self.min_samples_leaf, numbers.Integral)/else {trail}
float

## BaseDecisionTree.fit#if:isinstance(self.min_samples_split, numbers.Integral)/else {trail}
float

## BaseDecisionTree.fit#if:isinstance(self.max_features, str)/else {trail}
float

## BaseDecisionTree.fit#if:sample_weight is None {lead}
Set min_weight_leaf from min_weight_fraction_leaf

## BaseDecisionTree.fit#assign:criterion {lead}
Build tree

## BaseDecisionTree.fit#if:not isinstance(criterion, Criterion)/else/assign:criterion {lead}
Make a deepcopy in case the criterion has mutable attributes that
might be shared and modified concurrently during parallel fitting

## BaseDecisionTree.fit#if:is_classifier(self)/else/assign:self.tree_/arg:np.array([1] * self.n_outputs_, dtype=np.intp) {lead}
TODO: tree shouldn't need this in this case

## BaseDecisionTree.fit#if:max_leaf_nodes < 0 {lead}
Use BestFirst if max_leaf_nodes given; use DepthFirst otherwise

## BaseDecisionTree._validate_X_predict {doc}
Validate the training data on predict (probabilities).

## BaseDecisionTree._validate_X_predict#if:check_input/else/call:self._check_n_features {lead}
The number of features is checked regardless of `check_input`

## BaseDecisionTree.predict {doc}
Predict class or regression value for X.

        For a classification model, the predicted class for each sample in X is
        returned. For a regression model, the predicted value based on X is
        returned.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input samples. Internally, it will be converted to
            ``dtype=np.float32`` and if a sparse matrix is provided
            to a sparse ``csr_matrix``.

        check_input : bool, default=True
            Allow to bypass several input checking.
            Don't use this parameter unless you know what you're doing.

        Returns
        -------
        y : array-like of shape (n_samples,) or (n_samples, n_outputs)
            The predicted classes, or the predict values.
        

## BaseDecisionTree.predict#if:is_classifier(self) {lead}
Classification

## BaseDecisionTree.predict#if:is_classifier(self)/else {lead}
Regression

## BaseDecisionTree.apply {doc}
Return the index of the leaf that each sample is predicted as.

        .. versionadded:: 0.17

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input samples. Internally, it will be converted to
            ``dtype=np.float32`` and if a sparse matrix is provided
            to a sparse ``csr_matrix``.

        check_input : bool, default=True
            Allow to bypass several input checking.
            Don't use this parameter unless you know what you're doing.

        Returns
        -------
        X_leaves : array-like of shape (n_samples,)
            For each datapoint x in X, return the index of the leaf x
            ends up in. Leaves are numbered within
            ``[0; self.tree_.node_count)``, possibly with gaps in the
            numbering.
        

## BaseDecisionTree.decision_path {doc}
Return the decision path in the tree.

        .. versionadded:: 0.18

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input samples. Internally, it will be converted to
            ``dtype=np.float32`` and if a sparse matrix is provided
            to a sparse ``csr_matrix``.

        check_input : bool, default=True
            Allow to bypass several input checking.
            Don't use this parameter unless you know what you're doing.

        Returns
        -------
        indicator : sparse matrix of shape (n_samples, n_nodes)
            Return a node indicator CSR matrix where non zero elements
            indicates that the samples goes through the nodes.
        

## BaseDecisionTree._prune_tree {doc}
Prune tree using Minimal Cost-Complexity Pruning.

## BaseDecisionTree._prune_tree#if:is_classifier(self) {lead}
build pruned tree

## BaseDecisionTree._prune_tree#if:is_classifier(self)/else/assign:pruned_tree/arg:np.array([1] * self.n_outputs_, dtype=np.intp) {lead}
TODO: the tree shouldn't need this param

## BaseDecisionTree.cost_complexity_pruning_path {doc}
Compute the pruning path during Minimal Cost-Complexity Pruning.

        See :ref:`minimal_cost_complexity_pruning` for details on the pruning
        process.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The training input samples. Internally, it will be converted to
            ``dtype=np.float32`` and if a sparse matrix is provided
            to a sparse ``csc_matrix``.

        y : array-like of shape (n_samples,) or (n_samples, n_outputs)
            The target values (class labels) as integers or strings.

        sample_weight : array-like of shape (n_samples,), default=None
            Sample weights. If None, then samples are equally weighted. Splits
            that would create child nodes with net zero or negative weight are
            ignored while searching for a split in each node. Splits are also
            ignored if they would result in any single class carrying a
            negative weight in either child node.

        Returns
        -------
        ccp_path : :class:`~sklearn.utils.Bunch`
            Dictionary-like object, with the following attributes.

            ccp_alphas : ndarray
                Effective alphas of subtree during pruning.

            impurities : ndarray
                Sum of the impurities of the subtree leaves for the
                corresponding alpha value in ``ccp_alphas``.
        

## BaseDecisionTree.feature_importances_ {doc}
Return the feature importances.

        The importance of a feature is computed as the (normalized) total
        reduction of the criterion brought by that feature.
        It is also known as the Gini importance.

        Warning: impurity-based feature importances can be misleading for
        high cardinality features (many unique values). See
        :func:`sklearn.inspection.permutation_importance` as an alternative.

        Returns
        -------
        feature_importances_ : ndarray of shape (n_features,)
            Normalized total reduction of criteria by feature
            (Gini importance).
        

## DecisionTreeClassifier {lead}
=============================================================================
Public estimators
=============================================================================

## DecisionTreeClassifier.fit {doc}
Build a decision tree classifier from the training set (X, y).

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The training input samples. Internally, it will be converted to
            ``dtype=np.float32`` and if a sparse matrix is provided
            to a sparse ``csc_matrix``.

        y : array-like of shape (n_samples,) or (n_samples, n_outputs)
            The target values (class labels) as integers or strings.

        sample_weight : array-like of shape (n_samples,), default=None
            Sample weights. If None, then samples are equally weighted. Splits
            that would create child nodes with net zero or negative weight are
            ignored while searching for a split in each node. Splits are also
            ignored if they would result in any single class carrying a
            negative weight in either child node.

        check_input : bool, default=True
            Allow to bypass several input checking.
            Don't use this parameter unless you know what you're doing.

        Returns
        -------
        self : DecisionTreeClassifier
            Fitted estimator.
        

## DecisionTreeClassifier.predict_proba {doc}
Predict class probabilities of the input samples X.

        The predicted class probability is the fraction of samples of the same
        class in a leaf.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input samples. Internally, it will be converted to
            ``dtype=np.float32`` and if a sparse matrix is provided
            to a sparse ``csr_matrix``.

        check_input : bool, default=True
            Allow to bypass several input checking.
            Don't use this parameter unless you know what you're doing.

        Returns
        -------
        proba : ndarray of shape (n_samples, n_classes) or list of n_outputs \
            such arrays if n_outputs > 1
            The class probabilities of the input samples. The order of the
            classes corresponds to that in the attribute :term:`classes_`.
        

## DecisionTreeClassifier.predict_log_proba {doc}
Predict class log-probabilities of the input samples X.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input samples. Internally, it will be converted to
            ``dtype=np.float32`` and if a sparse matrix is provided
            to a sparse ``csr_matrix``.

        Returns
        -------
        proba : ndarray of shape (n_samples, n_classes) or list of n_outputs \
            such arrays if n_outputs > 1
            The class log-probabilities of the input samples. The order of the
            classes corresponds to that in the attribute :term:`classes_`.
        

## DecisionTreeRegressor.fit {doc}
Build a decision tree regressor from the training set (X, y).

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The training input samples. Internally, it will be converted to
            ``dtype=np.float32`` and if a sparse matrix is provided
            to a sparse ``csc_matrix``.

        y : array-like of shape (n_samples,) or (n_samples, n_outputs)
            The target values (real numbers). Use ``dtype=np.float64`` and
            ``order='C'`` for maximum efficiency.

        sample_weight : array-like of shape (n_samples,), default=None
            Sample weights. If None, then samples are equally weighted. Splits
            that would create child nodes with net zero or negative weight are
            ignored while searching for a split in each node.

        check_input : bool, default=True
            Allow to bypass several input checking.
            Don't use this parameter unless you know what you're doing.

        Returns
        -------
        self : DecisionTreeRegressor
            Fitted estimator.
        

## DecisionTreeRegressor._compute_partial_dependence_recursion {doc}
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
        
