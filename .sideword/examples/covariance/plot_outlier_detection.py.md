---
style: plain
---

## <module> {doc}

==========================================
Outlier detection with several methods.
==========================================

When the amount of contamination is known, this example illustrates three
different ways of performing :ref:`outlier_detection`:

- based on a robust estimator of covariance, which is assuming that the
  data are Gaussian distributed and performs better than the One-Class SVM
  in that case.

- using the One-Class SVM and its ability to capture the shape of the
  data set, hence performing better when the data is strongly
  non-Gaussian, i.e. with two well-separated clusters;

- using the Isolation Forest algorithm, which is based on random forests and
  hence more adapted to large-dimensional settings, even if it performs
  quite well in the examples below.

- using the Local Outlier Factor to measure the local deviation of a given
  data point with respect to its neighbors by comparing their local density.

The ground truth about inliers and outliers is given by the points colors
while the orange-filled area indicates which points are reported as inliers
by each method.

Here, we assume that we know the fraction of outliers in the datasets.
Thus rather than using the 'predict' method of the objects, we set the
threshold on the decision_function to separate out the corresponding
fraction.


## n_samples {lead}
Example settings

## classifiers {lead}
define two outlier detection tools to be compared

## <module>#assign:xx, yy {lead}
Compare given classifiers under given settings

## <module>#for:_, offset in enumerate(clusters_separation) {lead}
Fit the problem with varying cluster separation

## X1 {lead}
Data generation

## <module>#for:_, offset in enumerate(clusters_separation)/assign:X~2 {lead}
Add outliers

## <module>#for:_, offset in enumerate(clusters_separation)/call:plt.figure {lead}
Fit the model

## <module>#for:_, offset in enumerate(clusters_separation)/for:i, (clf_name, clf) in enumerate(classifiers.items())/if:clf_name == "Local Outlier Factor"~1 {lead}
fit the data and tag outliers

## <module>#for:_, offset in enumerate(clusters_separation)/for:i, (clf_name, clf) in enumerate(classifiers.items())/if:clf_name == "Local Outlier Factor"~2 {lead}
plot the levels lines and the points

## Z {lead}
decision_function is private for LOF
