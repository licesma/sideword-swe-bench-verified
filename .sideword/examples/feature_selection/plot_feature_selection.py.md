---
style: plain
---

## <module> {doc}

============================
Univariate Feature Selection
============================

An example showing univariate feature selection.

Noisy (non informative) features are added to the iris data and
univariate feature selection is applied. For each feature, we plot the
p-values for the univariate feature selection and the corresponding
weights of an SVM. We can see that univariate feature selection
selects the informative features and that these have larger SVM weights.

In the total set of features, only the 4 first ones are significant. We
can see that they have the highest score with univariate feature
selection. The SVM assigns a large weight to one of these features, but also
Selects many of the non-informative features.
Applying univariate feature selection before the SVM
increases the SVM weight attributed to the significant features, and will
thus improve classification.


## <module>#assign:X, y {lead~1}
\#############################################################################
Import some data to play with

## <module>#assign:X, y {lead~2}
The iris dataset

## E {lead}
Some noisy data not correlated

## X {lead}
Add the noisy data to the informative features

## <module>#assign:X_train, X_test, y_train, y_test {lead}
Split dataset to select feature and evaluate the classifier

## selector {lead}
\#############################################################################
Univariate feature selection with F-test for feature scoring
We use the default selection function to select the four
most significant features

## clf {lead}
\#############################################################################
Compare to the weights of an SVM
