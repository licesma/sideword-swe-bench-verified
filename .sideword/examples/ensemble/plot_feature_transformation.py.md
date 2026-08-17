---
style: plain
---

## <module> {doc}

===============================================
Feature transformations with ensembles of trees
===============================================

Transform your features into a higher dimensional, sparse space. Then
train a linear model on these features.

First fit an ensemble of trees (totally random trees, a random
forest, or gradient boosted trees) on the training set. Then each leaf
of each tree in the ensemble is assigned a fixed arbitrary feature
index in a new feature space. These leaf indices are then encoded in a
one-hot fashion.

Each sample goes through the decisions of each tree of the ensemble
and ends up in one leaf per tree. The sample is encoded by setting
feature values for these leaves to 1 and the other feature values to 0.

The resulting transformer has then learned a supervised, sparse,
high-dimensional categorical embedding of the data.



## <module>#import:numpy {lead}
Author: Tim Head <betatim@gmail.com>

License: BSD 3 clause

## <module>#assign:X_train, X_train_lr, y_train, y_train_lr {lead}
It is important to train the ensemble of trees on a different subset
of the training data than the linear regression model to avoid
overfitting, in particular if the total number of leaves is
similar to the number of training samples

## rt {lead}
Unsupervised transformation based on totally random trees

## rf {lead}
Supervised transformation based on random forests

## grd {lead}
Supervised transformation based on gradient boosted trees

## y_pred_grd {lead}
The gradient boosted model by itself

## y_pred_rf {lead}
The random forest model by itself
