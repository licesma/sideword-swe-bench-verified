---
style: plain
---

## <module> {doc}

=========================================================
Importance of Feature Scaling
=========================================================

Feature scaling through standardization (or Z-score normalization)
can be an important preprocessing step for many machine learning
algorithms. Standardization involves rescaling the features such
that they have the properties of a standard normal distribution
with a mean of zero and a standard deviation of one.

While many algorithms (such as SVM, K-nearest neighbors, and logistic
regression) require features to be normalized, intuitively we can
think of Principle Component Analysis (PCA) as being a prime example
of when normalization is important. In PCA we are interested in the
components that maximize the variance. If one component (e.g. human
height) varies less than another (e.g. weight) because of their
respective scales (meters vs. kilos), PCA might determine that the
direction of maximal variance more closely corresponds with the
'weight' axis, if those features are not scaled. As a change in
height of one meter can be considered much more important than the
change in weight of one kilogram, this is clearly incorrect.

To illustrate this, PCA is performed comparing the use of data with
:class:`StandardScaler <sklearn.preprocessing.StandardScaler>` applied,
to unscaled data. The results are visualized and a clear difference noted.
The 1st principal component in the unscaled set can be seen. It can be seen
that feature #13 dominates the direction, being a whole two orders of
magnitude above the other features. This is contrasted when observing
the principal component for the scaled version of the data. In the scaled
version, the orders of magnitude are roughly the same across all the features.

The dataset used is the Wine Dataset available at UCI. This dataset
has continuous features that are heterogeneous in scale due to differing
properties that they measure (i.e alcohol content, and malic acid).

The transformed data is then used to train a naive Bayes classifier, and a
clear difference in prediction accuracies is observed wherein the dataset
which is scaled before PCA vastly outperforms the unscaled version.



## RANDOM_STATE {lead~1}
Code source: Tyler Lanigan <tylerlanigan@gmail.com>
             Sebastian Raschka <mail@sebastianraschka.com>

## RANDOM_STATE {lead~2}
License: BSD 3 clause

## <module>#assign:X_train, X_test, y_train, y_test {lead}
Make a train/test split using 30% test size

## unscaled_clf {lead}
Fit to data and predict using pipelined GNB and PCA.

## std_clf {lead}
Fit to data and predict using pipelined scaling, GNB and PCA.

## <module>#call:print~2 {lead}
Show prediction accuracies in scaled and unscaled data.

## pca {lead}
Extract PCA from pipeline

## <module>#call:print~6 {lead}
Show first principal components

## X_train_transformed {lead}
Use PCA without and with scale on X_train data for visualization.

## <module>#assign:fig, (ax1, ax2) {lead}
visualize standardized vs. untouched dataset with PCA performed
