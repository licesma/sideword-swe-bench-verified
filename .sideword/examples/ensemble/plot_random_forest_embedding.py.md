---
style: plain
---

## <module> {doc}

=========================================================
Hashing feature transformation using Totally Random Trees
=========================================================

RandomTreesEmbedding provides a way to map data to a
very high-dimensional, sparse representation, which might
be beneficial for classification.
The mapping is completely unsupervised and very efficient.

This example visualizes the partitions given by several
trees and shows how the transformation can also be used for
non-linear dimensionality reduction or non-linear classification.

Points that are neighboring often share the same leaf of a tree and therefore
share large parts of their hashed representation. This allows to
separate two concentric circles simply based on the principal components
of the transformed data with truncated SVD.

In high-dimensional spaces, linear classifiers often achieve
excellent accuracy. For sparse binary data, BernoulliNB
is particularly well-suited. The bottom row compares the
decision boundary obtained by BernoulliNB in the transformed
space with an ExtraTreesClassifier forests learned on the
original data.



## <module>#assign:X, y {lead}
make a synthetic dataset

## hasher {lead}
use RandomTreesEmbedding to transform data

## svd {lead}
Visualize result after dimensionality reduction using truncated SVD

## nb {lead}
Learn a Naive Bayes classifier on the transformed data

## trees {lead}
Learn an ExtraTreesClassifier for comparison

## fig {lead}
scatter plot of original and reduced data

## h {lead}
Plot the decision in original space. For that, we will assign a color
to each point in the mesh [x_min, x_max]x[y_min, y_max].

## transformed_grid {lead}
transform grid using RandomTreesEmbedding

## <module>#assign:y_grid_pred~2 {lead}
transform grid using ExtraTreesClassifier
