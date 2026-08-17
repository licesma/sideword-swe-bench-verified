---
style: plain
---

## <module> {doc}

==================================================
Automatic Relevance Determination Regression (ARD)
==================================================

Fit regression model with Bayesian Ridge Regression.

See :ref:`bayesian_ridge_regression` for more information on the regressor.

Compared to the OLS (ordinary least squares) estimator, the coefficient
weights are slightly shifted toward zeros, which stabilises them.

The histogram of the estimated weights is very peaked, as a sparsity-inducing
prior is implied on the weights.

The estimation of the model is done by iteratively maximizing the
marginal log-likelihood of the observations.

We also plot predictions and uncertainties for ARD
for one dimensional regression using polynomial feature expansion.
Note the uncertainty starts going up on the right side of the plot.
This is because these test samples are outside of the range of the training
samples.


## <module>#call:np.random.seed {lead~1}
\#############################################################################
Generating simulated data with Gaussian weights

## <module>#call:np.random.seed {lead~2}
Parameters of the example

## X {lead}
Create Gaussian data

## lambda_ {lead}
Create weights with a precision lambda_ of 4.

## relevant_features {lead}
Only keep 10 weights of interest

## alpha_ {lead}
Create noise with a precision alpha of 50.

## y {lead}
Create the target

## clf {lead}
\#############################################################################
Fit the ARD Regression

## <module>#call:plt.figure~1 {lead}
\#############################################################################
Plot the true weights, the estimated weights, the histogram of the
weights, and predictions with standard deviations

## f {lead}
Plotting some predictions for polynomial regression
