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



## n_nodes {lead~1}
The decision estimator has an attribute called tree_  which stores the entire
tree structure and allows access to low level attributes. The binary tree
tree_ is represented as a number of parallel arrays. The i-th element of each
array holds information about the node `i`. Node 0 is the tree's root. NOTE:
Some of the arrays only apply to either leaves or split nodes, resp. In this
case the values of nodes of the other type are arbitrary!

Among those arrays, we have:
  - left_child, id of the left child of the node
  - right_child, id of the right child of the node
  - feature, feature used for splitting the node
  - threshold, threshold value at the node


## n_nodes {lead~2}
Using those arrays, we can parse the tree structure:

## node_depth {lead}
The tree structure can be traversed to compute various properties such
as the depth of each node and whether or not it is a leaf.

## stack#item:(0, -1)/item:0 {trail}
seed is the root node id and its parent depth

## <module>#while:len(stack) > 0/if:children_left[node_id] != children_right[node_id] {lead}
If we have a test node

## node_indicator {lead}
First let's retrieve the decision path of each sample. The decision_path
method allows to retrieve the node indicator functions. A non zero element of
indicator matrix at the position (i, j) indicates that the sample i goes
through the node j.

## leave_id {lead}
Similarly, we can also have the leaves ids reached by each sample.

## sample_id {lead}
Now, it's possible to get the tests that were used to predict a sample or
a group of samples. First, let's make it for the sample.

## sample_ids {lead}
For a group of samples, we have the following common node.
