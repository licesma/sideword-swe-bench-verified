---
style: plain
---

## <module> {doc}

=====================
Classifier comparison
=====================

A comparison of a several classifiers in scikit-learn on synthetic datasets.
The point of this example is to illustrate the nature of decision boundaries
of different classifiers.
This should be taken with a grain of salt, as the intuition conveyed by
these examples does not necessarily carry over to real datasets.

Particularly in high-dimensional spaces, data can more easily be separated
linearly and the simplicity of classifiers such as naive Bayes and linear SVMs
might lead to better generalization than is achieved by other classifiers.

The plots show training points in solid colors and testing points
semi-transparent. The lower right shows the classification accuracy on the test
set.


## <module>#import:numpy {lead}
Code source: Gaël Varoquaux
             Andreas Müller
Modified for documentation by Jaques Grobler
License: BSD 3 clause

## h {trail}
step size in the mesh

## <module>#for:ds_cnt, ds in enumerate(datasets) {lead}
iterate over datasets

## <module>#for:ds_cnt, ds in enumerate(datasets)/assign:X, y {lead}
preprocess dataset, split into training and test part

## cm {lead}
just plot the dataset first

## <module>#for:ds_cnt, ds in enumerate(datasets)/call:ax.scatter~1 {lead}
Plot the training points

## <module>#for:ds_cnt, ds in enumerate(datasets)/call:ax.scatter~2 {lead}
Plot the testing points

## <module>#for:ds_cnt, ds in enumerate(datasets)/for:name, clf in zip(names, classifiers) {lead}
iterate over classifiers

## <module>#for:ds_cnt, ds in enumerate(datasets)/for:name, clf in zip(names, classifiers)/if:hasattr(clf, "decision_function") {lead}
Plot the decision boundary. For that, we will assign a color to each
point in the mesh [x_min, x_max]x[y_min, y_max].

## <module>#for:ds_cnt, ds in enumerate(datasets)/for:name, clf in zip(names, classifiers)/assign:Z {lead}
Put the result into a color plot

## <module>#for:ds_cnt, ds in enumerate(datasets)/for:name, clf in zip(names, classifiers)/call:ax.scatter~1 {lead}
Plot the training points

## <module>#for:ds_cnt, ds in enumerate(datasets)/for:name, clf in zip(names, classifiers)/call:ax.scatter~2 {lead}
Plot the testing points
