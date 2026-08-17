---
style: plain
---

## <module> {doc}

======================================================
Effect of transforming the targets in regression model
======================================================

In this example, we give an overview of the
:class:`sklearn.compose.TransformedTargetRegressor`. Two examples
illustrate the benefit of transforming the targets before learning a linear
regression model. The first example uses synthetic data while the second
example is based on the Boston housing data set.



## <module>#import:numpy {lead}
Author: Guillaume Lemaitre <guillaume.lemaitre@inria.fr>
License: BSD 3 clause

## <module>#import:sklearn.datasets~1 {lead}
\##############################################################################
Synthetic example
\##############################################################################

## <module>#if:LooseVersion(matplotlib.__version__) >= '2.1' {lead}
`normed` is being deprecated in favor of `density` in histograms

## <module>#assign:X, y {lead}
\##############################################################################
A synthetic random regression problem is generated. The targets ``y`` are
modified by: (i) translating all targets such that all entries are
non-negative and (ii) applying an exponential function to obtain non-linear
targets which cannot be fitted using a simple linear model.

Therefore, a logarithmic (`np.log1p`) and an exponential function
(`np.expm1`) will be used to transform the targets before training a linear
regression model and using it for prediction.

## <module>#assign:f, (ax0, ax1)~1 {lead}
\##############################################################################
The following illustrate the probability density functions of the target
before and after applying the logarithmic functions.

## <module>#assign:f, (ax0, ax1)~2 {lead}
\##############################################################################
At first, a linear model will be applied on the original targets. Due to the
non-linearity, the model trained will not be precise during the
prediction. Subsequently, a logarithmic function is used to linearize the
targets, allowing better prediction even with a similar linear model as
reported by the median absolute error (MAE).

## <module>#import:sklearn.datasets~2 {lead~1}
\##############################################################################
Real-world data set
\##############################################################################

## <module>#import:sklearn.datasets~2 {lead~2}
\##############################################################################
In a similar manner, the boston housing data set is used to show the impact
of transforming the targets before learning a model. In this example, the
targets to be predicted corresponds to the weighted distances to the five
Boston employment centers.

## <module>#assign:f, (ax0, ax1)~3 {lead}
\##############################################################################
A :class:`sklearn.preprocessing.QuantileTransformer` is used such that the
targets follows a normal distribution before applying a
:class:`sklearn.linear_model.RidgeCV` model.

## <module>#assign:f, (ax0, ax1)~4 {lead}
\##############################################################################
The effect of the transformer is weaker than on the synthetic data. However,
the transform induces a decrease of the MAE.
