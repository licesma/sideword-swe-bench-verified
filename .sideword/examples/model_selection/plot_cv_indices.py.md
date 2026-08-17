---
style: plain
---

## <module> {doc}

Visualizing cross-validation behavior in scikit-learn
=====================================================

Choosing the right cross-validation object is a crucial part of fitting a
model properly. There are many ways to split data into training and test
sets in order to avoid model overfitting, to standardize the number of
groups in test sets, etc.

This example visualizes the behavior of several common scikit-learn objects
for comparison.


## n_points {lead~1}
\##############################################################################
Visualize our data
------------------

First, we must understand the structure of our data. It has 100 randomly
generated input datapoints, 3 classes split unevenly across datapoints,
and 10 "groups" split evenly across datapoints.

As we'll see, some cross-validation objects do specific things with
labeled data, others behave differently with grouped data, and others
do not use this information.

To begin, we'll visualize our data.

## n_points {lead~2}
Generate the class/group data

## groups {lead}
Evenly spaced groups repeated once

## visualize_groups#assign:fig, ax {lead}
Visualize dataset groups

## plot_cv_indices {lead}
\##############################################################################
Define a function to visualize cross-validation behavior
--------------------------------------------------------

We'll define a function that lets us visualize the behavior of each
cross-validation object. We'll perform 4 splits of the data. On each
split, we'll visualize the indices chosen for the training set
(in blue) and the test set (in red).

## plot_cv_indices {doc}
Create a sample plot for indices of a cross-validation object.

## plot_cv_indices#for:ii, (tr, tt) in enumerate(cv.split(X=X, y=y, groups=group)) {lead}
Generate the training/testing visualizations for each CV split

## plot_cv_indices#for:ii, (tr, tt) in enumerate(cv.split(X=X, y=y, groups=group))/assign:indices {lead}
Fill in indices with the training/test groups

## plot_cv_indices#for:ii, (tr, tt) in enumerate(cv.split(X=X, y=y, groups=group))/call:ax.scatter {lead}
Visualize the results

## plot_cv_indices#call:ax.scatter~1 {lead}
Plot the data classes and groups at the end

## plot_cv_indices#assign:yticklabels {lead}
Formatting

## <module>#assign:fig, ax~1 {lead}
\##############################################################################
Let's see how it looks for the :class:`~sklearn.model_selection.KFold`
cross-validation object:

## <module>#assign:fig, ax~2 {lead}
\##############################################################################
As you can see, by default the KFold cross-validation iterator does not
take either datapoint class or group into consideration. We can change this
by using the ``StratifiedKFold`` like so.

## cvs {lead}
\##############################################################################
In this case, the cross-validation retained the same ratio of classes across
each CV split. Next we'll visualize this behavior for a number of CV
iterators.

Visualize cross-validation indices for many CV objects
------------------------------------------------------

Let's visually compare the cross validation behavior for many
scikit-learn cross-validation objects. Below we will loop through several
common cross-validation objects, visualizing the behavior of each.

Note how some use the group/class information while others do not.

## <module>#for:cv in cvs/call:plt.tight_layout {lead}
Make the legend fit
