---
style: plain
---

## <module> {doc}

=======================================================================
Plot the decision surface of decision trees trained on the iris dataset
=======================================================================

Plot the decision surface of a decision tree trained on pairs
of features of the iris dataset.

See :ref:`decision tree <tree>` for more information on the estimator.

For each pair of iris features, the decision tree learns decision
boundaries made of combinations of simple thresholding rules inferred from
the training samples.

We also show the tree structure of a model built on all of the features.


## <module>#import:sklearn.datasets~1 {lead}
First load the copy of the Iris dataset shipped with scikit-learn:

## <module>#import:numpy {lead}
Display the decision functions of trees trained on all pairs of features.

## n_classes {lead}
Parameters

## X {lead}
We only take the two corresponding features

## clf {lead}
Train

## ax {lead}
Plot the decision boundary

## <module>#for:pairidx, pair in enumerate([[0, 1], [0, 2], [0, 3], [1, 2], [1, 3], [2, 3]])/for:i, color in zip(range(n_classes), plot_colors) {lead}
Plot the training points

## <module>#import:sklearn.tree~2 {lead}
Display the structure of a single decision tree trained on all the features
together.
