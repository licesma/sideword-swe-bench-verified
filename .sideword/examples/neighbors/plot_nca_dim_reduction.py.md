---
style: plain
---

## <module> {doc}

==============================================================
Dimensionality Reduction with Neighborhood Components Analysis
==============================================================

Sample usage of Neighborhood Components Analysis for dimensionality reduction.

This example compares different (linear) dimensionality reduction methods
applied on the Digits data set. The data set contains images of digits from
0 to 9 with approximately 180 samples of each class. Each image is of
dimension 8x8 = 64, and is reduced to a two-dimensional data point.

Principal Component Analysis (PCA) applied to this data identifies the
combination of attributes (principal components, or directions in the
feature space) that account for the most variance in the data. Here we
plot the different samples on the 2 first principal components.

Linear Discriminant Analysis (LDA) tries to identify attributes that
account for the most variance *between classes*. In particular,
LDA, in contrast to PCA, is a supervised method, using known class labels.

Neighborhood Components Analysis (NCA) tries to find a feature space such
that a stochastic nearest neighbor algorithm will give the best accuracy.
Like LDA, it is a supervised method.

One can see that NCA enforces a clustering of the data that is visually
meaningful despite the large reduction in dimension.



## <module>#import:numpy {lead}
License: BSD 3 clause

## <module>#assign:X, y {lead}
Load Digits dataset

## <module>#assign:X_train, X_test, y_train, y_test {lead}
Split into train/test

## pca {lead}
Reduce dimension to 2 with PCA

## lda {lead}
Reduce dimension to 2 with LinearDiscriminantAnalysis

## nca {lead}
Reduce dimension to 2 with NeighborhoodComponentAnalysis

## knn {lead}
Use a nearest neighbor classifier to evaluate the methods

## dim_reduction_methods {lead}
Make a list of the methods to be compared

## <module>#for:i, (name, model) in enumerate(dim_reduction_methods) {lead}
plt.figure()

## <module>#for:i, (name, model) in enumerate(dim_reduction_methods)/call:plt.figure {post}
plt.subplot(1, 3, i + 1, aspect=1)

## <module>#for:i, (name, model) in enumerate(dim_reduction_methods)/call:model.fit {lead}
Fit the method's model

## <module>#for:i, (name, model) in enumerate(dim_reduction_methods)/call:knn.fit {lead}
Fit a nearest neighbor classifier on the embedded training set

## acc_knn {lead}
Compute the nearest neighbor accuracy on the embedded test set

## X_embedded {lead}
Embed the data set in 2 dimensions using the fitted model

## <module>#for:i, (name, model) in enumerate(dim_reduction_methods)/call:plt.scatter {lead}
Plot the projected points and show the evaluation score
