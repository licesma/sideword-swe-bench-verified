---
style: plain
---

## <module> {doc}

===============================
Nearest Centroid Classification
===============================

Sample usage of Nearest Centroid classification.
It will plot the decision boundaries for each class.


## iris {lead}
import some data to play with

## X {lead}
we only take the first two features. We could avoid this ugly
slicing by using a two-dim dataset

## h {trail}
step size in the mesh

## cmap_light {lead}
Create color maps

## clf {lead}
we create an instance of Neighbours Classifier and fit the data.

## <module>#for:shrinkage in [None, .2]/assign:x_min, x_max {lead}
Plot the decision boundary. For that, we will assign a color to each
point in the mesh [x_min, x_max]x[y_min, y_max].

## <module>#for:shrinkage in [None, .2]/assign:Z~2 {lead}
Put the result into a color plot

## <module>#for:shrinkage in [None, .2]/call:plt.scatter {lead}
Plot also the training points
