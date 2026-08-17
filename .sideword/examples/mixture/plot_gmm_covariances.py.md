---
style: plain
---

## <module> {doc}

===============
GMM covariances
===============

Demonstration of several covariances types for Gaussian mixture models.

See :ref:`gmm` for more information on the estimator.

Although GMM are often used for clustering, we can compare the obtained
clusters with the actual classes from the dataset. We initialize the means
of the Gaussians with the means of the classes from the training set to make
this comparison valid.

We plot predicted labels on both training and held out test data using a
variety of GMM covariance types on the iris dataset.
We compare GMMs with spherical, diagonal, full, and tied covariance
matrices in increasing order of performance. Although one would
expect full covariance to perform best in general, it is prone to
overfitting on small datasets and does not generalize well to held out
test data.

On the plots, train data is shown as dots, while test data is shown as
crosses. The iris dataset is four-dimensional. Only the first two
dimensions are shown here, and thus some points are separated in other
dimensions.



## <module>#import:matplotlib {lead}
Author: Ron Weiss <ronweiss@gmail.com>, Gael Varoquaux
Modified by Thierry Guillemot <thierry.guillemot.work@gmail.com>
License: BSD 3 clause

## make_ellipses#for:n, color in enumerate(colors)/assign:angle~2 {trail}
convert to degrees

## skf {lead}
Break up the dataset into non-overlapping training (75%) and testing
(25%) sets.

## <module>#assign:train_index, test_index {lead}
Only take the first fold.

## estimators {lead}
Try GMMs using different types of covariances.

## <module>#for:index, (name, estimator) in enumerate(estimators.items())/assign:estimator.means_init {lead}
Since we have class labels for the training data, we can
initialize the GMM parameters in a supervised manner.

## <module>#for:index, (name, estimator) in enumerate(estimators.items())/call:estimator.fit {lead}
Train the other parameters using the EM algorithm.

## <module>#for:index, (name, estimator) in enumerate(estimators.items())/for:n, color in enumerate(colors)~2 {lead}
Plot the test data with crosses
