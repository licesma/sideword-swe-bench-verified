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

## cmap_light {lead}
Create color maps

## clf {lead}
we create an instance of Neighbours Classifier and fit the data.

## <module>#for:weights in ["uniform", "distance"]/call:sns.scatterplot {lead}
Plot also the training points
