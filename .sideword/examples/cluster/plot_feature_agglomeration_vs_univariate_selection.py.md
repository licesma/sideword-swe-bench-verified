---
style: plain
---

## <module> {doc}

==============================================
Feature agglomeration vs. univariate selection
==============================================

This example compares 2 dimensionality reduction strategies:

- univariate feature selection with Anova

- feature agglomeration with Ward hierarchical clustering

Both methods are compared in a regression problem using
a BayesianRidge as supervised estimator.


## <module>#call:print {lead}
Author: Alexandre Gramfort <alexandre.gramfort@inria.fr>
License: BSD 3 clause

## n_samples {lead}
\#############################################################################
Generate data

## size {trail}
image size

## <module>#for:x in X {trail}
smooth data

## <module>#assign:y~2 {trail}
add noise

## cv {lead}
\#############################################################################
Compute the coefs of a Bayesian Ridge with GridSearch

## cv#arg:2 {trail}
cross-validation generator for model selection

## connectivity {lead}
Ward agglomeration followed by BayesianRidge

## <module>#assign:clf~2 {lead}
Select the optimal number of parcels with grid search

## <module>#call:clf.fit~1/arg:X {trail}
set the best parameters

## f_regression {lead}
Anova univariate feature selection followed by BayesianRidge

## f_regression#arg:feature_selection.f_regression {trail}
caching function

## <module>#assign:clf~4 {lead}
Select the optimal percentage of features with grid search

## <module>#call:clf.fit~2/arg:X {trail}
set the best parameters

## <module>#call:plt.close {lead}
\#############################################################################
Inverse the transformation to plot the results on an image

## <module>#call:shutil.rmtree {lead}
Attempt to remove the temporary cachedir, but don't worry if it fails
