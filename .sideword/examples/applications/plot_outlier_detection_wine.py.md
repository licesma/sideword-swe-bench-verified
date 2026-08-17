---
style: plain
---

## <module> {doc}

====================================
Outlier detection on a real data set
====================================

This example illustrates the need for robust covariance estimation
on a real data set. It is useful both for outlier detection and for
a better understanding of the data structure.

We selected two sets of two variables from the Wine data set
as an illustration of what kind of analysis can be done with several
outlier detection tools. For the purpose of visualization, we are working
with two-dimensional examples, but one should be aware that things are
not so trivial in high-dimension, as it will be pointed out.

In both examples below, the main result is that the empirical covariance
estimate, as a non-robust one, is highly influenced by the heterogeneous
structure of the observations. Although the robust covariance estimate is
able to focus on the main mode of the data distribution, it sticks to the
assumption that the data should be Gaussian distributed, yielding some biased
estimation of the data structure, but yet accurate to some extent.
The One-Class SVM does not assume any parametric form of the data distribution
and can therefore model the complex shape of the data much better.

First example
-------------
The first example illustrates how the Minimum Covariance Determinant
robust estimator can help concentrate on a relevant cluster when outlying
points exist. Here the empirical covariance estimation is skewed by points
outside of the main cluster. Of course, some screening tools would have pointed
out the presence of two clusters (Support Vector Machines, Gaussian Mixture
Models, univariate outlier detection, ...). But had it been a high-dimensional
example, none of these could be applied that easily.



## <module>#import:numpy {lead}
Author: Virgile Fritsch <virgile.fritsch@inria.fr>
License: BSD 3 clause

## classifiers {lead}
Define "classifiers" to be used

## X1 {lead}
Get data

## X1#item:[1, 2]/item:1 {trail}
two clusters

## <module>#assign:xx1, yy1 {lead}
Learn a frontier for outlier detection with several classifiers

## <module>#call:plt.figure~1 {lead}
Plot the results (= shape of the data points cloud)

## <module>#call:plt.figure~1/arg:1 {trail}
two clusters

## X2 {lead~1}
Second example
--------------
The second example shows the ability of the Minimum Covariance Determinant
robust estimator of covariance to concentrate on the main mode of the data
distribution: the location seems to be well estimated, although the
covariance is hard to estimate due to the banana-shaped distribution. Anyway,
we can get rid of some outlying observations. The One-Class SVM is able to
capture the real data structure, but the difficulty is to adjust its kernel
bandwidth parameter so as to obtain a good compromise between the shape of
the data scatter matrix and the risk of over-fitting the data.

## X2 {lead~2}
Get data

## X2#item:[6, 9]/item:6 {trail}
"banana"-shaped

## <module>#assign:xx2, yy2 {lead}
Learn a frontier for outlier detection with several classifiers

## <module>#call:plt.figure~2 {lead}
Plot the results (= shape of the data points cloud)

## <module>#call:plt.figure~2/arg:2 {trail}
"banana" shape
