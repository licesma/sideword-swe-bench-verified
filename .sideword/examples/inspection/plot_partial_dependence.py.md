---
style: plain
---

## <module> {doc}

========================
Partial Dependence Plots
========================

Partial dependence plots show the dependence between the target function [2]_
and a set of 'target' features, marginalizing over the values of all other
features (the complement features). Due to the limits of human perception, the
size of the target feature set must be small (usually, one or two) thus the
target features are usually chosen among the most important features.

This example shows how to obtain partial dependence plots from a
:class:`~sklearn.neural_network.MLPRegressor` and a
:class:`~sklearn.ensemble.HistGradientBoostingRegressor` trained on the
California housing dataset. The example is taken from [1]_.

The plots show four 1-way and two 1-way partial dependence plots (ommitted for
:class:`~sklearn.neural_network.MLPRegressor` due to computation time). The
target variables for the one-way PDP are: median income (`MedInc`), average
occupants per household (`AvgOccup`), median house age (`HouseAge`), and
average rooms per household (`AveRooms`).

.. [1] T. Hastie, R. Tibshirani and J. Friedman, "Elements of Statistical
       Learning Ed. 2", Springer, 2009.

.. [2] For classification you can think of it as the regression score before
       the link function.


## cal_housing {lead}
\#############################################################################
California Housing data preprocessing
-------------------------------------

Center target to avoid gradient boosting init bias: gradient boosting
with the 'recursion' method does not account for the initial estimator
(here the average target, by default)

## <module>#call:print~2 {lead}
\#############################################################################
Partial Dependence computation for multi-layer perceptron
---------------------------------------------------------

Let's fit a MLPRegressor and compute single-variable partial dependence
plots

## <module>#call:print~5 {lead}
\#############################################################################
We configured a pipeline to scale the numerical input features and tuned the
neural network size and learning rate to get a reasonable compromise between
training time and predictive performance on a test set.

Importantly, this tabular dataset has very different dynamic ranges for its
features. Neural networks tend to be very sensitive to features with varying
scales and forgetting to preprocess the numeric feature would lead to a very
poor model.

It would be possible to get even higher predictive performance with a larger
neural network but the training would also be significantly more expensive.

Note that it is important to check that the model is accurate enough on a
test set before plotting the partial dependence since there would be little
use in explaining the impact of a given feature on the prediction function of
a poor model.

Let's now compute the partial dependence plots for this neural network using
the model-agnostic (brute-force) method:

## features {lead}
We don't compute the 2-way PDP (5, 1) here, because it is a lot slower
with the brute method.

## <module>#call:print~7 {lead}
\#############################################################################
Partial Dependence computation for Gradient Boosting
----------------------------------------------------

Let's now fit a GradientBoostingRegressor and compute the partial dependence
plots either or one or two variables at a time.

## <module>#call:print~10 {lead}
\#############################################################################
Here, we used the default hyperparameters for the gradient boosting model
without any preprocessing as tree-based models are naturally robust to
monotonic transformations of numerical features.

Note that on this tabular dataset, Gradient Boosting Machines are both
significantly faster to train and more accurate than neural networks. It is
also significantly cheaper to tune their hyperparameters (the default tend to
work well while this is not often the case for neural networks).

Finally, as we will see next, computing partial dependence plots tree-based
models is also orders of magnitude faster making it cheap to compute partial
dependence plots for pairs of interacting features:

## <module>#assign:fig~3 {lead~1}
\#############################################################################
Analysis of the plots
---------------------

We can clearly see that the median house price shows a linear relationship
with the median income (top left) and that the house price drops when the
average occupants per household increases (top middle).
The top right plot shows that the house age in a district does not have
a strong influence on the (median) house price; so does the average rooms
per household.
The tick marks on the x-axis represent the deciles of the feature values
in the training data.

We also observe that :class:`~sklearn.neural_network.MLPRegressor` has much
smoother predictions than
:class:`~sklearn.ensemble.HistGradientBoostingRegressor`. For the plots to be
comparable, it is necessary to subtract the average value of the target
``y``: The 'recursion' method, used by default for
:class:`~sklearn.ensemble.HistGradientBoostingRegressor`, does not account
for the initial predictor (in our case the average target). Setting the
target average to 0 avoids this bias.

Partial dependence plots with two target features enable us to visualize
interactions among them. The two-way partial dependence plot shows the
dependence of median house price on joint values of house age and average
occupants per household. We can clearly see an interaction between the
two features: for an average occupancy greater than two, the house price is
nearly independent of the house age, whereas for values less than two there
is a strong dependence on age.

## <module>#assign:fig~3 {lead~2}
\#############################################################################
3D interaction plots
--------------------

Let's make the same partial dependence plot for the 2 features interaction,
this time in 3 dimensions.

## <module>#call:ax.view_init {lead}
 pretty init view
