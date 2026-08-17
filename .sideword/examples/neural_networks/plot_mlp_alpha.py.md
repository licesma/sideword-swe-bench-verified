---
style: plain
---

## <module> {doc}

================================================
Varying regularization in Multi-layer Perceptron
================================================

A comparison of different values for regularization parameter 'alpha' on
synthetic datasets. The plot shows that different alphas yield different
decision functions.

Alpha is a parameter for regularization term, aka penalty term, that combats
overfitting by constraining the size of the weights. Increasing alpha may fix
high variance (a sign of overfitting) by encouraging smaller weights, resulting
in a decision boundary plot that appears with lesser curvatures.
Similarly, decreasing alpha may fix high bias (a sign of underfitting) by
encouraging larger weights, potentially resulting in a more complicated
decision boundary.



## <module>#import:numpy {lead}
Author: Issam H. Laradji
License: BSD 3 clause

## h {trail}
step size in the mesh

## <module>#for:X, y in datasets {lead}
iterate over datasets

## <module>#for:X, y in datasets/assign:X_train, X_test, y_train, y_test {lead}
split into training and test part

## cm {lead}
just plot the dataset first

## <module>#for:X, y in datasets/call:ax.scatter~1 {lead}
Plot the training points

## <module>#for:X, y in datasets/call:ax.scatter~2 {lead}
and testing points

## <module>#for:X, y in datasets/for:name, clf in zip(names, classifiers) {lead}
iterate over classifiers

## <module>#for:X, y in datasets/for:name, clf in zip(names, classifiers)/if:hasattr(clf, "decision_function") {lead}
Plot the decision boundary. For that, we will assign a color to each
point in the mesh [x_min, x_max] x [y_min, y_max].

## <module>#for:X, y in datasets/for:name, clf in zip(names, classifiers)/assign:Z {lead}
Put the result into a color plot

## <module>#for:X, y in datasets/for:name, clf in zip(names, classifiers)/call:ax.scatter~1 {lead}
Plot also the training points

## <module>#for:X, y in datasets/for:name, clf in zip(names, classifiers)/call:ax.scatter~2 {lead}
and testing points
