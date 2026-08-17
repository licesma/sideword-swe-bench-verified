---
style: plain
---

## <module> {doc}

==================
Two-class AdaBoost
==================

This example fits an AdaBoosted decision stump on a non-linearly separable
classification dataset composed of two "Gaussian quantiles" clusters
(see :func:`sklearn.datasets.make_gaussian_quantiles`) and plots the decision
boundary and decision scores. The distributions of decision scores are shown
separately for samples of class A and B. The predicted class label for each
sample is determined by the sign of the decision score. Samples with decision
scores greater than zero are classified as B, and are otherwise classified
as A. The magnitude of a decision score determines the degree of likeness with
the predicted class label. Additionally, a new dataset could be constructed
containing a desired purity of class B, for example, by only selecting samples
with a decision score above some value.



## <module>#import:numpy {lead}
Author: Noel Dawe <noel.dawe@gmail.com>

License: BSD 3 clause

## <module>#assign:X1, y1 {lead}
Construct dataset

## bdt {lead}
Create and fit an AdaBoosted decision tree

## <module>#call:plt.subplot~1 {lead}
Plot the decision boundaries

## <module>#for:i, n, c in zip(range(2), class_names, plot_colors)~1 {lead}
Plot the training points

## twoclass_output {lead}
Plot the two-class decision scores
