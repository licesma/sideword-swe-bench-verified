---
style: plain
---

## <module> {doc}

====================
Inductive Clustering
====================

Clustering can be expensive, especially when our dataset contains millions
of datapoints. Many clustering algorithms are not :term:`inductive` and so
cannot be directly applied to new data samples without recomputing the
clustering, which may be intractable. Instead, we can use clustering to then
learn an inductive model with a classifier, which has several benefits:

- it allows the clusters to scale and apply to new data
- unlike re-fitting the clusters to new samples, it makes sure the labelling
  procedure is consistent over time
- it allows us to use the inferential capabilities of the classifier to
  describe or explain the clusters

This example illustrates a generic implementation of a meta-estimator which
extends clustering by inducing a classifier from the cluster labels.



## <module>#import:matplotlib.pyplot {lead}
Authors: Chirag Nagpal
         Christos Aridas

## _classifier_has {doc}
Check if we can delegate a method to the underlying classifier.

    First, we check the first fitted classifier if available, otherwise we
    check the unfitted classifier.
    

## <module>#assign:X, y {lead}
Generate some training data from clustering

## clusterer {lead}
Train a clustering algorithm on the training data and get the cluster labels

## <module>#assign:X_new, y_new {lead}
Generate new samples and plot them along with the original dataset

## classifier {lead}
Declare the inductive learning model that it will be used to
predict cluster membership for unknown instances

## <module>#call:DecisionBoundaryDisplay.from_estimator {lead}
Plotting decision regions
