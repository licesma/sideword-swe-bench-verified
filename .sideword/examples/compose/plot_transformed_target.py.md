---
style: plain
---

## <module> {doc}

======================================================
Effect of transforming the targets in regression model
======================================================

In this example, we give an overview of
:class:`~sklearn.compose.TransformedTargetRegressor`. We use two examples
to illustrate the benefit of transforming the targets before learning a linear
regression model. The first example uses synthetic data while the second
example is based on the Ames housing data set.



## <module>#call:print {lead}
Author: Guillaume Lemaitre <guillaume.lemaitre@inria.fr>
License: BSD 3 clause

## <module>#import:numpy {lead}
Synthetic example
\##################

A synthetic random regression dataset is generated. The targets ``y`` are
modified by:

  1. translating all targets such that all entries are
     non-negative (by adding the absolute value of the lowest ``y``) and
  2. applying an exponential function to obtain non-linear
     targets which cannot be fitted using a simple linear model.

Therefore, a logarithmic (`np.log1p`) and an exponential function
(`np.expm1`) will be used to transform the targets before training a linear
regression model and using it for prediction.

## <module>#import:matplotlib.pyplot {lead}
Below we plot the probability density functions of the target
before and after applying the logarithmic functions.

## <module>#import:sklearn.metrics~1 {lead}
At first, a linear model will be applied on the original targets. Due to the
non-linearity, the model trained will not be precise during
prediction. Subsequently, a logarithmic function is used to linearize the
targets, allowing better prediction even with a similar linear model as
reported by the median absolute error (MedAE).

## <module>#for:ax, y_pred in zip([ax0, ax1], [y_pred_ridge, y_pred_ridge_with_trans_target]) {lead}
Add the score in the legend of each axis

## <module>#import:sklearn.datasets~2 {lead}
Real-world data set
\####################

In a similar manner, the Ames housing data set is used to show the impact
of transforming the targets before learning a model. In this example, the
target to be predicted is the selling price of each house.

## X {lead}
Keep only numeric columns

## <module>#assign:X~2 {lead}
Remove columns with NaN or Inf values

## <module>#assign:y~2 {lead}
Let the price be in k$

## <module>#assign:f, (ax0, ax1)~3 {lead}
A :class:`~sklearn.preprocessing.QuantileTransformer` is used to normalize
the target distribution before applying a
:class:`~sklearn.linear_model.RidgeCV` model.

## <module>#import:sklearn.preprocessing~2 {lead}
The effect of the transformer is weaker than on the synthetic data. However,
the transformation results in an increase in :math:`R^2` and large decrease
of the MedAE. The residual plot (predicted target - true target vs predicted
target) without target transformation takes on a curved, 'reverse smile'
shape due to residual values that vary depending on the value of predicted
target. With target transformation, the shape is more linear indicating
better model fit.

## <module>#call:PredictionErrorDisplay.from_predictions~3 {lead}
plot the actual vs predicted values

## <module>#for:ax, y_pred in zip([ax0[0], ax0[1]], [y_pred_ridge, y_pred_ridge_with_trans_target]) {lead}
Add the score in the legend of each axis

## <module>#call:PredictionErrorDisplay.from_predictions~5 {lead}
plot the residuals vs the predicted values
