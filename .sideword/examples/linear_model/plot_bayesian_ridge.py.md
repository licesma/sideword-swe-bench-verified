---
style: plain
---

## <module> {doc}

=========================
Bayesian Ridge Regression
=========================

Computes a Bayesian Ridge Regression on a synthetic dataset.

See :ref:`bayesian_ridge_regression` for more information on the regressor.

Compared to the OLS (ordinary least squares) estimator, the coefficient
weights are slightly shifted toward zeros, which stabilises them.

As the prior on the weights is a Gaussian prior, the histogram of the
estimated weights is Gaussian.

The estimation of the model is done by iteratively maximizing the
marginal log-likelihood of the observations.

We also plot predictions and uncertainties for Bayesian Ridge Regression
for one dimensional regression using polynomial feature expansion.
Note the uncertainty starts going up on the right side of the plot.
This is because these test samples are outside of the range of the training
samples.


## <module>#call:np.random.seed {lead}
\#############################################################################
Generating simulated data with Gaussian weights

## X#arg:n_samples {trail}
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
Fit the Bayesian Ridge Regression and an OLS for comparison

## lw {lead}
\#############################################################################
Plot true weights, estimated weights, histogram of the weights, and
predictions with standard deviations

## f {lead}
Plotting some predictions for polynomial regression
