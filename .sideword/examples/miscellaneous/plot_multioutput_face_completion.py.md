---
style: plain
---

## <module> {doc}

==============================================
Face completion with a multi-output estimators
==============================================

This example shows the use of multi-output estimator to complete images.
The goal is to predict the lower half of a face given its upper half.

The first column of images shows true faces. The next columns illustrate
how extremely randomized trees, k nearest neighbors, linear
regression and ridge regression complete the lower half of those faces.



## <module>#assign:data, targets {lead}
Load the faces datasets

## test {trail}
Test on independent people

## n_faces {lead}
Test on a subset of people

## X_train {lead}
Upper half of the faces

## y_train {lead}
Lower half of the faces

## ESTIMATORS {lead}
Fit estimators

## image_shape {lead}
Plot the completed faces
