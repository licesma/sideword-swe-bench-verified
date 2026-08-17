---
style: plain
---

## <module> {doc}

=============================================
Joint feature selection with multi-task Lasso
=============================================

The multi-task lasso allows to fit multiple regression problems
jointly enforcing the selected features to be the same across
tasks. This example simulates sequential measurements, each task
is a time instant, and the relevant features vary in amplitude
over time while being the same. The multi-task lasso imposes that
features that are selected at one time point are select for all time
point. This makes feature selection by the Lasso more stable.



## <module> {lead}
Author: Alexandre Gramfort <alexandre.gramfort@inria.fr>
License: BSD 3 clause

## <module>#import:numpy {lead}
Generate data
-------------

## <module>#assign:n_samples, n_features, n_tasks {lead}
Generate some 2D coefficients with sine waves with random frequency and phase

## <module>#import:sklearn.linear_model {lead}
Fit models
----------

## <module>#import:matplotlib.pyplot {lead}
Plot support and time series
----------------------------
