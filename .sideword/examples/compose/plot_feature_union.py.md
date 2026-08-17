---
style: plain
---

## <module> {doc}

=================================================
Concatenating multiple feature extraction methods
=================================================

In many real-world examples, there are many ways to extract features from a
dataset. Often it is beneficial to combine several methods to obtain good
performance. This example shows how to use ``FeatureUnion`` to combine
features obtained by PCA and univariate selection.

Combining features using this transformer has the benefit that it allows
cross validation and grid searches over the whole process.

The combination used in this example is not particularly helpful on this
dataset and is only used to illustrate the usage of FeatureUnion.


## <module>#import:sklearn.pipeline {lead}
Author: Andreas Mueller <amueller@ais.uni-bonn.de>

License: BSD 3 clause

## pca {lead}
This dataset is way too high-dimensional. Better do PCA:

## selection {lead}
Maybe some original features where good, too?

## combined_features {lead}
Build estimator from PCA and Univariate selection:

## X_features {lead}
Use combined features to transform dataset:

## pipeline {lead}
Do grid search over k, n_components and C:
