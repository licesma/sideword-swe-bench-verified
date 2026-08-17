---
style: plain
---

## <module> {doc}

=================================
Combine predictors using stacking
=================================

Stacking refers to a method to blend estimators. In this strategy, some
estimators are individually fitted on some training data while a final
estimator is trained using the stacked predictions of these base estimators.

In this example, we illustrate the use case in which different regressors are
stacked together and a final linear penalized regressor is used to output the
prediction. We compare the performance of each individual regressor with the
stacking strategy. Stacking slightly improves the overall performance.



## <module>#import:matplotlib.pyplot {lead~1}
Authors: Guillaume Lemaitre <g.lemaitre58@gmail.com>
License: BSD 3 clause

## <module>#import:matplotlib.pyplot {lead~2}
\##############################################################################
The function ``plot_regression_results`` is used to plot the predicted and
true targets.

## plot_regression_results {doc}
Scatter plot of the predicted vs true targets.

## <module>#import:sklearn.ensemble~1 {lead}
\##############################################################################
Stack of predictors on a single data set
\##############################################################################
It is sometimes tedious to find the model which will best perform on a given
dataset. Stacking provide an alternative by combining the outputs of several
learners, without the need to choose a model specifically. The performance of
stacking is usually close to the best model and sometimes it can outperform
the prediction performance of each individual model.

Here, we combine 3 learners (linear and non-linear) and use a ridge regressor
to combine their outputs together.

## <module>#import:time {lead}
\##############################################################################
We used the Boston data set (prediction of house prices). We check the
performance of each individual predictor as well as the stack of the
regressors.

## <module> {post}
\##############################################################################
The stacked regressor will combine the strengths of the different regressors.
However, we also see that training the stacked regressor is much more
computationally expensive.
