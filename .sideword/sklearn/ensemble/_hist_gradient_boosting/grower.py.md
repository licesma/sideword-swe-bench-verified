---
style: numpy
---

## <module> {doc}

This module contains the TreeGrower class.

TreeGrowee builds a regression tree fitting a Newton-Raphson step, based on
the gradients and hessians of the training data.


## <module> {lead}
Author: Nicolas Hug

## EPS#arg:Y_DTYPE {trail}
to avoid zero division errors

## TreeNode {doc}
Tree Node class used in TreeGrower.

    This isn't used for prediction purposes, only for training (see
    TreePredictor).

    Parameters
    ----------
    depth : int
        The depth of the node, i.e. its distance from the root.
    sample_indices : ndarray of unsigned int, shape (n_samples_at_node,)
        The indices of the samples at the node.
    sum_gradients : float
        The sum of the gradients of the samples at the node.
    sum_hessians : float
        The sum of the hessians of the samples at the node.
    parent : TreeNode or None, optional (default=None)
        The parent of the node. None for root.

    Attributes
    ----------
    depth : int
        The depth of the node, i.e. its distance from the root.
    sample_indices : ndarray of unsigned int, shape (n_samples_at_node,)
        The indices of the samples at the node.
    sum_gradients : float
        The sum of the gradients of the samples at the node.
    sum_hessians : float
        The sum of the hessians of the samples at the node.
    parent : TreeNode or None
        The parent of the node. None for root.
    split_info : SplitInfo or None
        The result of the split evaluation.
    left_child : TreeNode or None
        The left child of the node. None for leaves.
    right_child : TreeNode or None
        The right child of the node. None for leaves.
    value : float or None
        The value of the leaf, as computed in finalize_leaf(). None for
        non-leaf nodes.
    partition_start : int
        start position of the node's sample_indices in splitter.partition.
    partition_stop : int
        stop position of the node's sample_indices in splitter.partition.
    

## TreeNode.partition_start {lead}
start and stop indices of the node in the splitter.partition
array. Concretely,
self.sample_indices = view(self.splitter.partition[start:stop])
Please see the comments about splitter.partition and
splitter.split_indices for more info about this design.
These 2 attributes are only used in _update_raw_prediction, because we
need to iterate over the leaves and I don't know how to efficiently
store the sample_indices views because they're all of different sizes.

## TreeNode.__lt__ {doc}
Comparison for priority queue.

        Nodes with high gain are higher priority than nodes with low gain.

        heapq.heappush only need the '<' operator.
        heapq.heappop take the smallest item first (smaller is higher
        priority).

        Parameters
        ----------
        other_node : TreeNode
            The node to compare with.
        

## TreeGrower {doc}
Tree grower class used to build a tree.

    The tree is fitted to predict the values of a Newton-Raphson step. The
    splits are considered in a best-first fashion, and the quality of a
    split is defined in splitting._split_gain.

    Parameters
    ----------
    X_binned : ndarray of int, shape (n_samples, n_features)
        The binned input samples. Must be Fortran-aligned.
    gradients : ndarray, shape (n_samples,)
        The gradients of each training sample. Those are the gradients of the
        loss w.r.t the predictions, evaluated at iteration ``i - 1``.
    hessians : ndarray, shape (n_samples,)
        The hessians of each training sample. Those are the hessians of the
        loss w.r.t the predictions, evaluated at iteration ``i - 1``.
    max_leaf_nodes : int or None, optional (default=None)
        The maximum number of leaves for each tree. If None, there is no
        maximum limit.
    max_depth : int or None, optional (default=None)
        The maximum depth of each tree. The depth of a tree is the number of
        nodes to go from the root to the deepest leaf.
    min_samples_leaf : int, optional (default=20)
        The minimum number of samples per leaf.
    min_gain_to_split : float, optional (default=0.)
        The minimum gain needed to split a node. Splits with lower gain will
        be ignored.
    n_bins : int, optional (default=256)
        The total number of bins, including the bin for missing values. Used
        to define the shape of the histograms.
    n_bins_non_missing_ : array of uint32
        For each feature, gives the number of bins actually used for
        non-missing values. For features with a lot of unique values, this
        is equal to ``n_bins - 1``. If it's an int, all features are
        considered to have the same number of bins. If None, all features
        are considered to have ``n_bins - 1`` bins.
    has_missing_values : ndarray of bool or bool, optional (default=False)
        Whether each feature contains missing values (in the training data).
        If it's a bool, the same value is used for all features.
    l2_regularization : float, optional (default=0)
        The L2 regularization parameter.
    min_hessian_to_split : float, optional (default=1e-3)
        The minimum sum of hessians needed in each node. Splits that result in
        at least one child having a sum of hessians less than
        ``min_hessian_to_split`` are discarded.
    shrinkage : float, optional (default=1)
        The shrinkage parameter to apply to the leaves values, also known as
        learning rate.
    

## TreeGrower.total_find_split_time {trail}
time spent finding the best splits

## TreeGrower.total_compute_hist_time {trail}
time spent computing histograms

## TreeGrower.total_apply_split_time {trail}
time spent splitting nodes

## TreeGrower._validate_parameters {doc}
Validate parameters passed to __init__.

        Also validate parameters passed to splitter.
        

## TreeGrower.grow {doc}
Grow the tree, from root to leaves.

## TreeGrower._intilialize_root {doc}
Initialize root node and finalize it if needed.

## TreeGrower._intilialize_root#if:self.root.n_samples < 2 * self.min_samples_leaf/call:self._finalize_leaf {lead}
Do not even bother computing any splitting statistics.

## TreeGrower._compute_best_split_and_push {doc}
Compute the best possible split (SplitInfo) of a given node.

        Also push it in the heap of splittable nodes if gain isn't zero.
        The gain of a node is 0 if either all the leaves are pure
        (best gain = 0), or if no split would satisfy the constraints,
        (min_hessians_to_split, min_gain_to_split, min_samples_leaf)
        

## TreeGrower._compute_best_split_and_push#if:node.split_info.gain <= 0 {trail}
no valid split

## TreeGrower.split_next {doc}
Split the node with highest potential gain.

        Returns
        -------
        left : TreeNode
            The resulting left child.
        right : TreeNode
            The resulting right child.
        

## TreeGrower.split_next#assign:node {lead}
Consider the node with the highest loss reduction (a.k.a. gain)

## TreeGrower.split_next#assign:left_child_node.partition_start {lead}
set start and stop indices

## TreeGrower.split_next#if:not self.has_missing_values[node.split_info.feature_idx]/assign:node.split_info.missing_go_to_left {lead}
If no missing values are encountered at fit time, then samples
with missing values during predict() will go to whichever child
has the most samples.

## TreeGrower.split_next#assign:should_split_left {lead}
Compute histograms of childs, and compute their best possible split
(if needed)

## TreeGrower.split_next#assign:should_split_left {trail}
node isn't a leaf

## TreeGrower.split_next#if:should_split_left or should_split_right/assign:n_samples_left {lead}
We will compute the histograms of both nodes even if one of them
is a leaf, since computing the second histogram is very cheap
(using histogram subtraction).

## TreeGrower.split_next#if:should_split_left or should_split_right/assign:tic~1 {lead}
We use the brute O(n_samples) method on the child that has the
smallest number of samples, and the subtraction trick O(n_bins)
on the other one.

## TreeGrower._finalize_leaf {doc}
Compute the prediction value that minimizes the objective function.

        This sets the node.value attribute (node is a leaf iff node.value is
        not None).

        See Equation 5 of:
        XGBoost: A Scalable Tree Boosting System, T. Chen, C. Guestrin, 2016
        https://arxiv.org/abs/1603.02754
        

## TreeGrower._finalize_splittable_nodes {doc}
Transform all splittable nodes into leaves.

        Used when some constraint is met e.g. maximum number of leaves or
        maximum depth.

## TreeGrower.make_predictor {doc}
Make a TreePredictor object out of the current tree.

        Parameters
        ----------
        bin_thresholds : array-like of floats, optional (default=None)
            The actual thresholds values of each bin.

        Returns
        -------
        A TreePredictor object.
        

## _fill_predictor_node_array {doc}
Helper used in make_predictor to set the TreePredictor fields.

## _fill_predictor_node_array#if:grower_node.value is not None/assign:node['is_leaf'] {lead}
Leaf node

## _fill_predictor_node_array#if:grower_node.value is not None/else/assign:split_info {lead}
Decision node

## _fill_predictor_node_array#if:grower_node.value is not None/else/if:split_info.bin_idx == n_bins_non_missing[feature_idx] - 1/assign:node['threshold'] {lead}
Split is on the last non-missing bin: it's a "split on nans". All
nans go to the right, the rest go to the left.
