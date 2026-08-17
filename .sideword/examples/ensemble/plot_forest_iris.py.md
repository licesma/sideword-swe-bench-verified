---
style: plain
---

## <module> {doc}

====================================================================
Plot the decision surfaces of ensembles of trees on the iris dataset
====================================================================

Plot the decision surfaces of forests of randomized trees trained on pairs of
features of the iris dataset.

This plot compares the decision surfaces learned by a decision tree classifier
(first column), by a random forest classifier (second column), by an extra-
trees classifier (third column) and by an AdaBoost classifier (fourth column).

In the first row, the classifiers are built using the sepal width and
the sepal length features only, on the second row using the petal length and
sepal length only, and on the third row using the petal width and the
petal length only.

In descending order of quality, when trained (outside of this example) on all
4 features using 30 estimators and scored using 10 fold cross validation,
we see::

    ExtraTreesClassifier()  # 0.95 score
    RandomForestClassifier()  # 0.94 score
    AdaBoost(DecisionTree(max_depth=3))  # 0.94 score
    DecisionTree(max_depth=None)  # 0.94 score

Increasing `max_depth` for AdaBoost lowers the standard deviation of
the scores (but the average score does not improve).

See the console's output for further details about each model.

In this example you might try to:

1) vary the ``max_depth`` for the ``DecisionTreeClassifier`` and
   ``AdaBoostClassifier``, perhaps try ``max_depth=3`` for the
   ``DecisionTreeClassifier`` or ``max_depth=None`` for ``AdaBoostClassifier``
2) vary ``n_estimators``

It is worth noting that RandomForests and ExtraTrees can be fitted in parallel
on many cores as each tree is built independently of the others. AdaBoost's
samples are built sequentially and so do not use multiple cores.



## n_classes {lead}
Parameters

## plot_step {trail}
fine step width for decision surface contours

## plot_step_coarser {trail}
step widths for coarse classifier guesses

## RANDOM_SEED {trail}
fix the seed on each iteration

## iris {lead}
Load data

## X {lead}
We only take the two corresponding features

## idx {lead}
Shuffle

## mean {lead}
Standardize

## <module>#for:pair in ([0, 1], [0, 2], [2, 3])/for:model in models/call:model.fit {lead}
Train

## model_title {lead}
Create a title for each column and the console by using str() and
slicing away useless parts of the string

## <module>#for:pair in ([0, 1], [0, 2], [2, 3])/for:model in models/if:plot_idx <= len(models)/call:plt.title {lead}
Add a title at the top of each column

## <module>#for:pair in ([0, 1], [0, 2], [2, 3])/for:model in models/assign:x_min, x_max {lead}
Now plot the decision boundary using a fine mesh as input to a
filled contour plot

## <module>#for:pair in ([0, 1], [0, 2], [2, 3])/for:model in models/if:isinstance(model, DecisionTreeClassifier) {lead}
Plot either a single DecisionTreeClassifier or alpha blend the
decision surfaces of the ensemble of classifiers

## estimator_alpha {lead}
Choose alpha blend level with respect to the number
of estimators
that are in use (noting that AdaBoost can use fewer estimators
than its maximum if it achieves a good enough fit early on)

## <module>#for:pair in ([0, 1], [0, 2], [2, 3])/for:model in models/assign:xx_coarser, yy_coarser {lead}
Build a coarser grid to plot a set of ensemble classifications
to show how these are different to what we see in the decision
surfaces. These points are regularly space and do not have a
black outline

## <module>#for:pair in ([0, 1], [0, 2], [2, 3])/for:model in models/call:plt.scatter {lead}
Plot the training points, these are clustered together and have a
black outline

## <module>#for:pair in ([0, 1], [0, 2], [2, 3])/for:model in models/assign:plot_idx {trail}
move on to the next plot in sequence
