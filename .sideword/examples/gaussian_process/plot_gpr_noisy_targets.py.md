---
style: plain
---

## <module> {doc}

=========================================================
Gaussian Processes regression: basic introductory example
=========================================================

A simple one-dimensional regression example computed in two different ways:

1. A noise-free case
2. A noisy case with known noise-level per datapoint

In both cases, the kernel's parameters are estimated using the maximum
likelihood principle.

The figures illustrate the interpolating property of the Gaussian Process
model as well as its probabilistic nature in the form of a pointwise 95%
confidence interval.

Note that the parameter ``alpha`` is applied as a Tikhonov
regularization of the assumed covariance between the training points.


## <module>#import:numpy {lead}
Author: Vincent Dubourg <vincent.dubourg@gmail.com>
        Jake Vanderplas <vanderplas@astro.washington.edu>
        Jan Hendrik Metzen <jhm@informatik.uni-bremen.de>s
License: BSD 3 clause

## f {doc}
The function to predict.

## X {lead}
----------------------------------------------------------------------
 First the noiseless case

## y {lead}
Observations

## x {lead}
Mesh the input space for evaluations of the real function, the prediction and
its MSE

## kernel {lead}
Instantiate a Gaussian Process model

## <module>#call:gp.fit~1 {lead}
Fit to data using Maximum Likelihood Estimation of the parameters

## <module>#assign:y_pred, sigma~1 {lead}
Make the prediction on the meshed x-axis (ask for MSE as well)

## <module>#call:plt.figure~1 {lead}
Plot the function, the prediction and the 95% confidence interval based on
the MSE

## <module>#assign:X~2 {lead}
----------------------------------------------------------------------
now the noisy case

## <module>#assign:y~2 {lead}
Observations and noise

## <module>#assign:gp~2 {lead}
Instantiate a Gaussian Process model

## <module>#call:gp.fit~2 {lead}
Fit to data using Maximum Likelihood Estimation of the parameters

## <module>#assign:y_pred, sigma~2 {lead}
Make the prediction on the meshed x-axis (ask for MSE as well)

## <module>#call:plt.figure~2 {lead}
Plot the function, the prediction and the 95% confidence interval based on
the MSE
