---
style: plain
---

## <module> {doc}

===============================================
Feature transformations with ensembles of trees
===============================================

Transform your features into a higher dimensional, sparse space. Then train a
linear model on these features.

First fit an ensemble of trees (totally random trees, a random forest, or
gradient boosted trees) on the training set. Then each leaf of each tree in the
ensemble is assigned a fixed arbitrary feature index in a new feature space.
These leaf indices are then encoded in a one-hot fashion.

Each sample goes through the decisions of each tree of the ensemble and ends up
in one leaf per tree. The sample is encoded by setting feature values for these
leaves to 1 and the other feature values to 0.

The resulting transformer has then learned a supervised, sparse,
high-dimensional categorical embedding of the data.



## <module>#import:sklearn.datasets {lead~1}
Author: Tim Head <betatim@gmail.com>

License: BSD 3 clause

## <module>#import:sklearn.datasets {lead~2}
First, we will create a large dataset and split it into three sets:

- a set to train the ensemble methods which are later used to as a feature
  engineering transformer;
- a set to train the linear model;
- a set to test the linear model.

It is important to split the data in such way to avoid overfitting by leaking
data.

## n_estimators {lead}
For each of the ensemble methods, we will use 10 estimators and a maximum
depth of 3 levels.

## <module>#import:sklearn.ensemble~1 {lead}
First, we will start by training the random forest and gradient boosting on
the separated training set

## <module>#import:sklearn.ensemble~2 {lead}
Notice that :class:`~sklearn.ensemble.HistGradientBoostingClassifier` is much
faster than :class:`~sklearn.ensemble.GradientBoostingClassifier` starting
with intermediate datasets (`n_samples >= 10_000`), which is not the case of
the present example.

The :class:`~sklearn.ensemble.RandomTreesEmbedding` is an unsupervised method
and thus does not required to be trained independently.

## <module>#import:sklearn.linear_model {lead}
Now, we will create three pipelines that will use the above embedding as
a preprocessing stage.

The random trees embedding can be directly pipelined with the logistic
regression because it is a standard scikit-learn transformer.

## <module>#import:sklearn.preprocessing~1 {lead}
Then, we can pipeline random forest or gradient boosting with a logistic
regression. However, the feature transformation will happen by calling the
method `apply`. The pipeline in scikit-learn expects a call to `transform`.
Therefore, we wrapped the call to `apply` within a `FunctionTransformer`.

## <module>#import:matplotlib.pyplot {lead}
We can finally show the different ROC curves for all the models.
