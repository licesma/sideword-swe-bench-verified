---
style: plain
---

## <module> {doc}

====================================================================
Probabilistic predictions with Gaussian process classification (GPC)
====================================================================

This example illustrates the predicted probability of GPC for an RBF kernel
with different choices of the hyperparameters. The first figure shows the
predicted probability of GPC with arbitrarily chosen hyperparameters and with
the hyperparameters corresponding to the maximum log-marginal-likelihood (LML).

While the hyperparameters chosen by optimizing LML have a considerable larger
LML, they perform slightly worse according to the log-loss on test data. The
figure shows that this is because they exhibit a steep change of the class
probabilities at the class boundaries (which is good) but have predicted
probabilities close to 0.5 far away from the class boundaries (which is bad)
This undesirable effect is caused by the Laplace approximation used
internally by GPC.

The second figure shows the log-marginal-likelihood for different choices of
the kernel's hyperparameters, highlighting the two choices of the
hyperparameters used in the first figure by black dots.



## <module>#import:numpy {lead}
Authors: Jan Hendrik Metzen <jhm@informatik.uni-bremen.de>

License: BSD 3 clause

## train_size {lead}
Generate data

## gp_fix {lead}
Specify Gaussian Processes with fixed and optimized hyperparameters

## <module>#call:plt.figure~1 {lead}
Plot posteriors

## <module>#call:plt.figure~2 {lead}
Plot LML landscape
