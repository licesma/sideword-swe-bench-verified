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

.. [1] `H. Drucker, "Improving Regressors using Boosting Techniques", 1997.
        <https://citeseerx.ist.psu.edu/doc_view/pid/8d49e2dedb817f2c3330e74b63c5fc86d2399ce3>`_



## <module> {lead}
Preparing the data
------------------
First, we prepare dummy data with a sinusoidal relationship and some gaussian noise.

## <module>#import:numpy {lead}
Author: Noel Dawe <noel.dawe@gmail.com>

License: BSD 3 clause

## <module>#import:sklearn.ensemble {lead}
Training and prediction with DecisionTree and AdaBoost Regressors
-----------------------------------------------------------------
Now, we define the classifiers and fit them to the data.
Then we predict on that same data to see how well they could fit it.
The first regressor is a `DecisionTreeRegressor` with `max_depth=4`.
The second regressor is an `AdaBoostRegressor` with a `DecisionTreeRegressor`
of `max_depth=4` as base learner and will be built with `n_estimators=300`
of those base learners.

## <module>#import:matplotlib.pyplot {lead}
Plotting the results
--------------------
Finally, we plot how well our two regressors,
single decision tree regressor and AdaBoost regressor, could fit the data.
