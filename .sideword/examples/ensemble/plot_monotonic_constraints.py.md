---
style: plain
---

## <module> {doc}

=====================
Monotonic Constraints
=====================

This example illustrates the effect of monotonic constraints on a gradient
boosting estimator.

We build an artificial dataset where the target value is in general
positively correlated with the first feature (with some random and
non-random variations), and in general negatively correlated with the second
feature.

By imposing a monotonic increase or a monotonic decrease constraint, respectively,
on the features during the learning process, the estimator is able to properly follow
the general trend instead of being subject to the variations.

This example was inspired by the `XGBoost documentation
<https://xgboost.readthedocs.io/en/latest/tutorials/monotonic.html>`_.



## y {lead}
y is positively correlated with f_0, and negatively correlated with f_1

## gbdt_no_cst {lead}
Fit a first model on this dataset without any constraints.

## gbdt_with_monotonic_cst {lead}
Fit a second model on this dataset with monotonic increase (1)
and a monotonic decrease (-1) constraints, respectively.

## <module>#assign:fig, ax {lead}
Let's display the partial dependence of the predictions on the two features.

## <module>#import:pandas {lead~1}
We can see that the predictions of the unconstrained model capture the
oscillations of the data while the constrained model follows the general
trend and ignores the local variations.

## <module>#import:pandas {lead~2}
.. _monotonic_cst_features_names:

Using feature names to specify monotonic constraints
----------------------------------------------------

Note that if the training data has feature names, it's possible to specifiy the
monotonic constraints by passing a dictionary:
