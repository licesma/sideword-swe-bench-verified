---
style: plain
---

## <module> {doc}

=========================================
Understanding the decision tree structure
=========================================

The decision tree structure can be analysed to gain further insight on the
relation between the features and the target to predict. In this example, we
show how to retrieve:

- the binary tree structure;
- the depth of each node and whether or not it's a leaf;
- the nodes that were reached by a sample using the ``decision_path`` method;
- the leaf that was reached by a sample using the apply method;
- the rules that were used to predict a sample;
- the decision path shared by a group of samples.



## iris {lead}
\#############################################################################
Train tree classifier
---------------------
First, we fit a :class:`~sklearn.tree.DecisionTreeClassifier` using the
:func:`~sklearn.datasets.load_iris` dataset.

## n_nodes {lead}
\#############################################################################
Tree structure
--------------

The decision classifier has an attribute called ``tree_`` which allows access
to low level attributes such as ``node_count``, the total number of nodes,
and ``max_depth``, the maximal depth of the tree. It also stores the
entire binary tree structure, represented as a number of parallel arrays. The
i-th element of each array holds information about the node ``i``. Node 0 is
the tree's root. Some of the arrays only apply to either leaves or split
nodes. In this case the values of the nodes of the other type is arbitrary.
For example, the arrays ``feature`` and ``threshold`` only apply to split
nodes. The values for leaf nodes in these arrays are therefore arbitrary.

Among these arrays, we have:

  - ``children_left[i]``: id of the left child of node ``i`` or -1 if leaf
    node
  - ``children_right[i]``: id of the right child of node ``i`` or -1 if leaf
    node
  - ``feature[i]``: feature used for splitting node ``i``
  - ``threshold[i]``: threshold value at node ``i``
  - ``n_node_samples[i]``: the number of training samples reaching node
    ``i``
  - ``impurity[i]``: the impurity at node ``i``

Using the arrays, we can traverse the tree structure to compute various
properties. Below, we will compute the depth of each node and whether or not
it is a leaf.

## stack#item:(0, 0)/item:0~1 {trail}
start with the root node id (0) and its depth (0)

## <module>#while:len(stack) > 0/assign:node_id, depth {lead}
`pop` ensures each node is only visited once

## is_split_node {lead}
If the left and right child of a node is not the same we have a split
node

## <module>#while:len(stack) > 0/if:is_split_node {lead}
If a split node, append left and right children and depth to `stack`
so we can loop through them

## <module>#call:tree.plot_tree {lead}
\#############################################################################
We can compare the above output to the plot of the decision tree.

## node_indicator {lead}
\#############################################################################
Decision path
-------------

We can also retrieve the decision path of samples of interest. The
``decision_path`` method outputs an indicator matrix that allows us to
retrieve the nodes the samples of interest traverse through. A non zero
element in the indicator matrix at position ``(i, j)`` indicates that
the sample ``i`` goes through the node ``j``. Or, for one sample ``i``, the
positions of the non zero elements in row ``i`` of the indicator matrix
designate the ids of the nodes that sample goes through.

The leaf ids reached by samples of interest can be obtained with the
``apply`` method. This returns an array of the node ids of the leaves
reached by each sample of interest. Using the leaf ids and the
``decision_path`` we can obtain the splitting conditions that were used to
predict a sample or a group of samples. First, let's do it for one sample.
Note that ``node_index`` is a sparse matrix.

## node_index {lead}
obtain ids of the nodes `sample_id` goes through, i.e., row `sample_id`

## <module>#for:node_id in node_index/if:leaf_id[sample_id] == node_id {lead}
continue to the next node if it is a leaf node

## <module>#for:node_id in node_index/if:X_test[sample_id, feature[node_id]] <= threshold[node_id] {lead}
check if value of the split feature for sample 0 is below threshold

## sample_ids {lead}
\#############################################################################
For a group of samples, we can determine the common nodes the samples go
through.

## common_nodes {lead}
boolean array indicating the nodes both samples go through

## common_node_id {lead}
obtain node ids using position in array
