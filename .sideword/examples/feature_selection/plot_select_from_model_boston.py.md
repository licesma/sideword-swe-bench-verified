---
style: plain
---

## <module> {doc}

===================================================
Feature selection using SelectFromModel and LassoCV
===================================================

Use SelectFromModel meta-transformer along with Lasso to select the best
couple of features from the Boston dataset.


## <module> {lead}
Author: Manoj Kumar <mks542@nyu.edu>
License: BSD 3 clause

## <module>#assign:X, y {lead}
Load the boston dataset.

## clf {lead}
We use the base estimator LassoCV since the L1 norm promotes sparsity of features.

## sfm {lead}
Set a minimum threshold of 0.25

## <module>#while:n_features > 2 {lead}
Reset the threshold till the number of features equals two.
Note that the attribute can be set directly instead of repeatedly
fitting the metatransformer.

## <module>#call:plt.title {lead}
Plot the selected two features from X.
