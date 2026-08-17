---
style: numpy
---

## <module> {doc}

This module contains the TreeGrower class.

TreeGrower builds a regression tree fitting a Newton-Raphson step, based on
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
    sample_indices : ndarray of shape (n_samples_at_node,), dtype=np.uint
        The indices of the samples at the node.
    sum_gradients : float
        The sum of the gradients of the samples at the node.
    sum_hessians : float
        The sum of the hessians of the samples at the node.

    Attributes
    ----------
    depth : int
        The depth of the node, i.e. its distance from the root.
    sample_indices : ndarray of shape (n_samples_at_node,), dtype=np.uint
        The indices of the samples at the node.
    sum_gradients : float
        The sum of the gradients of the samples at the node.
    sum_hessians : float
        The sum of the hessians of the samples at the node.
    split_info : SplitInfo or None
        The result of the split evaluation.
    is_leaf : bool
        True if node is a leaf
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
    allowed_features : None or ndarray, dtype=int
        Indices of features allowed to split for children.
    interaction_cst_indices : None or list of ints
        Indices of the interaction sets that have to be applied on splits of
        child nodes. The fewer sets the stronger the constraint as fewer sets
        contain fewer features.
    children_lower_bound : float
    children_upper_bound : float
    

## TreeNode.partition_start {lead}
start and stop indices of the node in the splitter.partition
array. Concretely,
self.sample_indices = view(self.splitter.partition[start:stop])
Please see the comments about splitter.partition and
splitter.split_indices for more info about this design.
These 2 attributes are only used in _update_raw_prediction, because we
need to iterate over the leaves and I don't know how to efficiently
store the sample_indices views because they're all of different sizes.

## TreeNode.set_children_bounds {doc}
Set children values bounds to respect monotonic constraints.

## TreeNode.children_lower_bound {lead}
These are bounds for the node's *children* values, not the node's
value. The bounds are used in the splitter when considering potential
left and right child.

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
    X_binned : ndarray of shape (n_samples, n_features), dtype=np.uint8
        The binned input samples. Must be Fortran-aligned.
    gradients : ndarray of shape (n_samples,)
        The gradients of each training sample. Those are the gradients of the
        loss w.r.t the predictions, evaluated at iteration ``i - 1``.
    hessians : ndarray of shape (n_samples,)
        The hessians of each training sample. Those are the hessians of the
        loss w.r.t the predictions, evaluated at iteration ``i - 1``.
    max_leaf_nodes : int, default=None
        The maximum number of leaves for each tree. If None, there is no
        maximum limit.
    max_depth : int, default=None
        The maximum depth of each tree. The depth of a tree is the number of
        edges to go from the root to the deepest leaf.
        Depth isn't constrained by default.
    min_samples_leaf : int, default=20
        The minimum number of samples per leaf.
    min_gain_to_split : float, default=0.
        The minimum gain needed to split a node. Splits with lower gain will
        be ignored.
    n_bins : int, default=256
        The total number of bins, including the bin for missing values. Used
        to define the shape of the histograms.
    n_bins_non_missing : ndarray, dtype=np.uint32, default=None
        For each feature, gives the number of bins actually used for
        non-missing values. For features with a lot of unique values, this
        is equal to ``n_bins - 1``. If it's an int, all features are
        considered to have the same number of bins. If None, all features
        are considered to have ``n_bins - 1`` bins.
    has_missing_values : bool or ndarray, dtype=bool, default=False
        Whether each feature contains missing values (in the training data).
        If it's a bool, the same value is used for all features.
    is_categorical : ndarray of bool of shape (n_features,), default=None
        Indicates categorical features.
    monotonic_cst : array-like of int of shape (n_features,), dtype=int, default=None
        Indicates the monotonic constraint to enforce on each feature.
          - 1: monotonic increase
          - 0: no constraint
          - -1: monotonic decrease

        Read more in the :ref:`User Guide <monotonic_cst_gbdt>`.
    interaction_cst : list of sets of integers, default=None
        List of interaction constraints.
    l2_regularization : float, default=0.
        The L2 regularization parameter.
    min_hessian_to_split : float, default=1e-3
        The minimum sum of hessians needed in each node. Splits that result in
        at least one child having a sum of hessians less than
        ``min_hessian_to_split`` are discarded.
    shrinkage : float, default=1.
        The shrinkage parameter to apply to the leaves values, also known as
        learning rate.
    n_threads : int, default=None
        Number of OpenMP threads to use. `_openmp_effective_n_threads` is called
        to determine the effective number of threads use, which takes cgroups CPU
        quotes into account. See the docstring of `_openmp_effective_n_threads`
        for details.

    Attributes
    ----------
    histogram_builder : HistogramBuilder
    splitter : Splitter
    root : TreeNode
    finalized_leaves : list of TreeNode
    splittable_nodes : list of TreeNode
    missing_values_bin_idx : int
        Equals n_bins - 1
    n_categorical_splits : int
    n_features : int
    n_nodes : int
    total_find_split_time : float
        Time spent finding the best splits
    total_compute_hist_time : float
        Time spent computing histograms
    total_apply_split_time : float
        Time spent splitting nodes
    with_monotonic_cst : bool
        Whether there are monotonic constraints that apply. False iff monotonic_cst is
        None.
    

## TreeGrower.__init__#if:monotonic_cst is None {lead}
`monotonic_cst` validation is done in _validate_monotonic_cst
at the estimator level and therefore the following should not be
needed when using the public API.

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

## TreeGrower._apply_shrinkage {doc}
Multiply leaves values by shrinkage parameter.

        This must be done at the very end of the growing process. If this were
        done during the growing process e.g. in finalize_leaf(), then a leaf
        would be shrunk but its sibling would potentially not be (if it's a
        non-leaf), which would lead to a wrong computation of the 'middle'
        value needed to enforce the monotonic constraints.
        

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

## TreeGrower.split_next#if:self.interaction_cst is not None {lead}
set interaction constraints (the indices of the constraints sets)

## TreeGrower.split_next#if:self.interaction_cst is not None/assign:( left_child_node.allowed_features, left_child_node.interaction_cst_indices, ) {lead}
Calculate allowed_features and interaction_cst_indices only once. Child
nodes inherit them before they get split.

## TreeGrower.split_next#if:not self.has_missing_values[node.split_info.feature_idx]/assign:node.split_info.missing_go_to_left {lead}
If no missing values are encountered at fit time, then samples
with missing values during predict() will go to whichever child
has the most samples.

## TreeGrower.split_next#if:self.with_monotonic_cst/if:self.monotonic_cst[node.split_info.feature_idx] == MonotonicConstraint.NO_CST {lead}
Set value bounds for respecting monotonic constraints
See test_nodes_values() for details

## TreeGrower.split_next#if:self.with_monotonic_cst/if:self.monotonic_cst[node.split_info.feature_idx] == MonotonicConstraint.NO_CST/else/if:self.monotonic_cst[node.split_info.feature_idx] == MonotonicConstraint.POS/else {trail}
NEG

## TreeGrower.split_next#assign:should_split_left {lead}
Compute histograms of children, and compute their best possible split
(if needed)

## TreeGrower.split_next#if:should_split_left or should_split_right/assign:n_samples_left {lead}
We will compute the histograms of both nodes even if one of them
is a leaf, since computing the second histogram is very cheap
(using histogram subtraction).

## TreeGrower.split_next#if:should_split_left or should_split_right/assign:tic~1 {lead}
We use the brute O(n_samples) method on the child that has the
smallest number of samples, and the subtraction trick O(n_bins)
on the other one.
Note that both left and right child have the same allowed_features.

## TreeGrower.split_next#if:should_split_left or should_split_right/for:child in (left_child_node, right_child_node) {lead}
Release memory used by histograms as they are no longer needed
for leaf nodes since they won't be split.

## TreeGrower.split_next#del:node.histograms {lead}
Release memory used by histograms as they are no longer needed for
internal nodes once children histograms have been computed.

## TreeGrower._compute_interactions {doc}
Compute features allowed by interactions to be inherited by child nodes.

        Example: Assume constraints [{0, 1}, {1, 2}].
           1      <- Both constraint groups could be applied from now on
          / \
         1   2    <- Left split still fulfills both constraint groups.
        / \ / \      Right split at feature 2 has only group {1, 2} from now on.

        LightGBM uses the same logic for overlapping groups. See
        https://github.com/microsoft/LightGBM/issues/4481 for details.

        Parameters:
        ----------
        node : TreeNode
            A node that might have children. Based on its feature_idx, the interaction
            constraints for possible child nodes are computed.

        Returns
        -------
        allowed_features : ndarray, dtype=uint32
            Indices of features allowed to split for children.
        interaction_cst_indices : list of ints
            Indices of the interaction sets that have to be applied on splits of
            child nodes. The fewer sets the stronger the constraint as fewer sets
            contain fewer features.
        

## TreeGrower._compute_interactions#assign:allowed_features {lead}
Note:
 - Case of no interactions is already captured before function call.
 - This is for nodes that are already split and have a
   node.split_info.feature_idx.

## TreeGrower._finalize_leaf {doc}
Make node a leaf of the tree being grown.

## TreeGrower._finalize_splittable_nodes {doc}
Transform all splittable nodes into leaves.

        Used when some constraint is met e.g. maximum number of leaves or
        maximum depth.

## TreeGrower.make_predictor {doc}
Make a TreePredictor object out of the current tree.

        Parameters
        ----------
        binning_thresholds : array-like of floats
            Corresponds to the bin_thresholds_ attribute of the BinMapper.
            For each feature, this stores:

            - the bin frontiers for continuous features
            - the unique raw category values for categorical features

        Returns
        -------
        A TreePredictor object.
        

## _fill_predictor_arrays {doc}
Helper used in make_predictor to set the TreePredictor fields.

## _fill_predictor_arrays#if:grower_node.is_leaf/assign:node["is_leaf"] {lead}
Leaf node

## _fill_predictor_arrays#if:split_info.bin_idx == n_bins_non_missing[feature_idx] - 1/assign:node["num_threshold"] {lead}
Split is on the last non-missing bin: it's a "split on nans".
All nans go to the right, the rest go to the left.
Note: for categorical splits, bin_idx is 0 and we rely on the bitset
