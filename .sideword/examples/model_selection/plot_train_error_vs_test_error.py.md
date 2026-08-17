---
style: plain
---

## <module> {doc}

=========================
Train error vs Test error
=========================

Illustration of how the performance of an estimator on unseen data (test data)
is not the same as the performance on training data. As the regularization
increases the performance on train decreases while the performance on test
is optimal within a range of values of the regularization parameter.
The example with an Elastic-Net regression model and the performance is
measured using the explained variance a.k.a. R^2.



## <module>#import:numpy {lead}
Author: Alexandre Gramfort <alexandre.gramfort@inria.fr>
License: BSD 3 clause

## <module>#assign:n_samples_train, n_samples_test, n_features {lead}
\#############################################################################
Generate sample data

## <module>#assign:coef[50:] {trail}
only the top 10 features are impacting the model

## <module>#assign:X_train, X_test {lead}
Split train and test data

## alphas {lead}
\#############################################################################
Compute train and test errors

## <module>#call:enet.set_params {lead}
Estimate the coef_ on full data with optimal regularization parameter

## <module>#import:matplotlib.pyplot {lead}
\#############################################################################
Plot results functions

## <module>#call:plt.subplot~2 {lead}
Show estimated coef_ vs true coef
