---
style: plain
---

## <module> {doc}

======================================
Decision Tree Regression with AdaBoost
======================================

A decision tree is boosted using the AdaBoost.R2 [1]_ algorithm on a 1D
sinusoidal dataset with a small amount of Gaussian noise.
299 boosts (300 decision trees) is compared with a single decision tree
regressor. As the number of boosts is increased the regressor can fit more
detail.

.. [1] H. Drucker, "Improving Regressors using Boosting Techniques", 1997.



## <module>#import:numpy {lead~1}
Author: Noel Dawe <noel.dawe@gmail.com>

License: BSD 3 clause

## <module>#import:numpy {lead~2}
importing necessary libraries

## rng {lead}
Create the dataset

## regr_1 {lead}
Fit regression model

## y_1 {lead}
Predict

## <module>#call:plt.figure {lead}
Plot the results
