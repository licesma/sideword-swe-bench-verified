---
style: plain
---

## <module> {doc}

======================
Feature discretization
======================

A demonstration of feature discretization on synthetic classification datasets.
Feature discretization decomposes each feature into a set of bins, here equally
distributed in width. The discrete values are then one-hot encoded, and given
to a linear classifier. This preprocessing enables a non-linear behavior even
though the classifier is linear.

On this example, the first two rows represent linearly non-separable datasets
(moons and concentric circles) while the third is approximately linearly
separable. On the two linearly non-separable datasets, feature discretization
largely increases the performance of linear classifiers. On the linearly
separable dataset, feature discretization decreases the performance of linear
classifiers. Two non-linear classifiers are also shown for comparison.

This example should be taken with a grain of salt, as the intuition conveyed
does not necessarily carry over to real datasets. Particularly in
high-dimensional spaces, data can more easily be separated linearly. Moreover,
using feature discretization and one-hot encoding increases the number of
features, which easily lead to overfitting when the number of samples is small.

The plots show training points in solid colors and testing points
semi-transparent. The lower right shows the classification accuracy on the test
set.



## <module>#import:numpy {lead}
Code source: Tom Dupré la Tour
Adapted from plot_classifier_comparison by Gaël Varoquaux and Andreas Müller

License: BSD 3 clause

## h {trail}
step size in the mesh

## classifiers {lead}
list of (estimator, param_grid), where param_grid is used in GridSearchCV
The parameter spaces in this example are limited to a narrow band to reduce
its runtime. In a real use case, a broader search space for the algorithms
should be used.

## <module>#for:ds_cnt, (X, y) in enumerate(datasets) {lead}
iterate over datasets

## <module>#for:ds_cnt, (X, y) in enumerate(datasets)/assign:X_train, X_test, y_train, y_test {lead}
split into training and test part

## <module>#for:ds_cnt, (X, y) in enumerate(datasets)/assign:x_min, x_max {lead}
create the grid for background colors

## ax {lead}
plot the dataset first

## <module>#for:ds_cnt, (X, y) in enumerate(datasets)/call:ax.scatter~1 {lead}
plot the training points

## <module>#for:ds_cnt, (X, y) in enumerate(datasets)/call:ax.scatter~2 {lead}
and testing points

## <module>#for:ds_cnt, (X, y) in enumerate(datasets)/for:est_idx, (name, (estimator, param_grid)) in enumerate(zip(names, classifiers)) {lead}
iterate over classifiers

## <module>#for:ds_cnt, (X, y) in enumerate(datasets)/for:est_idx, (name, (estimator, param_grid)) in enumerate(zip(names, classifiers))/if:hasattr(clf, "decision_function") {lead}
plot the decision boundary. For that, we will assign a color to each
point in the mesh [x_min, x_max]*[y_min, y_max].

## <module>#for:ds_cnt, (X, y) in enumerate(datasets)/for:est_idx, (name, (estimator, param_grid)) in enumerate(zip(names, classifiers))/assign:Z {lead}
put the result into a color plot

## <module>#for:ds_cnt, (X, y) in enumerate(datasets)/for:est_idx, (name, (estimator, param_grid)) in enumerate(zip(names, classifiers))/call:ax.scatter~1 {lead}
plot the training points

## <module>#for:ds_cnt, (X, y) in enumerate(datasets)/for:est_idx, (name, (estimator, param_grid)) in enumerate(zip(names, classifiers))/call:ax.scatter~2 {lead}
and testing points

## <module>#call:plt.subplots_adjust {lead}
Add suptitles above the figure
