---
style: plain
---

## <module> {doc}

=============================================================================
Comparing Nearest Neighbors with and without Neighborhood Components Analysis
=============================================================================

An example comparing nearest neighbors classification with and without
Neighborhood Components Analysis.

It will plot the class decision boundaries given by a Nearest Neighbors
classifier when using the Euclidean distance on the original features, versus
using the Euclidean distance after the transformation learned by Neighborhood
Components Analysis. The latter aims to find a linear transformation that
maximises the (stochastic) nearest neighbor classification accuracy on the
training set.


## <module>#import:numpy {lead}
License: BSD 3 clause

## X {lead}
we only take two features. We could avoid this ugly
slicing by using a two-dim dataset

## h {trail}
step size in the mesh

## cmap_light {lead}
Create color maps

## Z {lead}
Plot the decision boundary. For that, we will assign a color to each
point in the mesh [x_min, x_max]x[y_min, y_max].

## <module>#for:name, clf in zip(names, classifiers)/assign:Z~2 {lead}
Put the result into a color plot

## <module>#for:name, clf in zip(names, classifiers)/call:plt.scatter {lead}
Plot also the training and testing points
