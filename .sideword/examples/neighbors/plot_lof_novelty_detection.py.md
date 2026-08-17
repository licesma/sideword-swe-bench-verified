---
style: plain
---

## <module> {doc}

=================================================
Novelty detection with Local Outlier Factor (LOF)
=================================================

The Local Outlier Factor (LOF) algorithm is an unsupervised anomaly detection
method which computes the local density deviation of a given data point with
respect to its neighbors. It considers as outliers the samples that have a
substantially lower density than their neighbors. This example shows how to
use LOF for novelty detection. Note that when LOF is used for novelty
detection you MUST not use predict, decision_function and score_samples on the
training set as this would lead to wrong results. You must only use these
methods on new unseen data (which are not in the training set). See
:ref:`User Guide <outlier_detection>`: for details on the difference between
outlier detection and novelty detection and how to use LOF for outlier
detection.

The number of neighbors considered, (parameter n_neighbors) is typically
set 1) greater than the minimum number of samples a cluster has to contain,
so that other samples can be local outliers relative to this cluster, and 2)
smaller than the maximum number of close by samples that can potentially be
local outliers.
In practice, such informations are generally not available, and taking
n_neighbors=20 appears to work well in general.


## X {lead}
Generate normal (not abnormal) training observations

## <module>#assign:X~2 {lead}
Generate new normal (not abnormal) observations

## X_outliers {lead}
Generate some abnormal novel observations

## clf {lead}
fit the model for novelty detection (novelty=True)

## y_pred_test {lead}
DO NOT use predict, decision_function and score_samples on X_train as this
would give wrong results but only on new unseen data (not used in X_train),
e.g. X_test, X_outliers or the meshgrid

## Z {lead}
plot the learned frontier, the points, and the nearest vectors to the plane
