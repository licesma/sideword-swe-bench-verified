---
style: plain
---

## <module> {doc}

================================
Nearest Neighbors Classification
================================

Sample usage of Nearest Neighbors classification.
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

## <module>#for:weights in ['uniform', 'distance']/assign:x_min, x_max {lead}
Plot the decision boundary. For that, we will assign a color to each
point in the mesh [x_min, x_max]x[y_min, y_max].

## <module>#for:weights in ['uniform', 'distance']/assign:Z~2 {lead}
Put the result into a color plot

## <module>#for:weights in ['uniform', 'distance']/call:plt.scatter {lead}
Plot also the training points
