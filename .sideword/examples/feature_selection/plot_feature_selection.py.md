---
style: plain
---

## <module> {doc}

============================
Univariate Feature Selection
============================

This notebook is an example of using univariate feature selection
to improve classification accuracy on a noisy dataset.

In this example, some noisy (non informative) features are added to
the iris dataset. Support vector machine (SVM) is used to classify the
dataset both before and after applying univariate feature selection.
For each feature, we plot the p-values for the univariate feature selection
and the corresponding weights of SVMs. With this, we will compare model
accuracy and examine the impact of univariate feature selection on model
weights.



## <module>#import:numpy {lead}
Generate sample data
--------------------


## <module>#assign:X, y {lead}
The iris dataset

## E {lead}
Some noisy data not correlated

## X {lead}
Add the noisy data to the informative features

## <module>#assign:X_train, X_test, y_train, y_test {lead}
Split dataset to select feature and evaluate the classifier

## <module>#import:sklearn.feature_selection {lead}
Univariate feature selection
----------------------------

Univariate feature selection with F-test for feature scoring.
We use the default selection function to select
the four most significant features.

## <module>#import:sklearn.pipeline {lead~1}
In the total set of features, only the 4 of the original features are significant.
We can see that they have the highest score with univariate feature
selection.

## <module>#import:sklearn.pipeline {lead~2}
Compare with SVMs
-----------------

Without univariate feature selection

## clf_selected {lead}
After univariate feature selection

## <module> {post}
Without univariate feature selection, the SVM assigns a large weight
to the first 4 original significant features, but also selects many of the
non-informative features. Applying univariate feature selection before
the SVM increases the SVM weight attributed to the significant features,
and will thus improve classification.
