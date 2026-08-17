---
style: plain
---

## <module> {doc}

==================================================
Explicit feature map approximation for RBF kernels
==================================================

An example illustrating the approximation of the feature map
of an RBF kernel.

.. currentmodule:: sklearn.kernel_approximation

It shows how to use :class:`RBFSampler` and :class:`Nystroem` to
approximate the feature map of an RBF kernel for classification with an SVM on
the digits dataset. Results using a linear SVM in the original space, a linear
SVM using the approximate mappings and using a kernelized SVM are compared.
Timings and accuracy for varying amounts of Monte Carlo samplings (in the case
of :class:`RBFSampler`, which uses random Fourier features) and different sized
subsets of the training set (for :class:`Nystroem`) for the approximate mapping
are shown.

Please note that the dataset here is not large enough to show the benefits
of kernel approximation, as the exact SVM is still reasonably fast.

Sampling more dimensions clearly leads to better classification results, but
comes at a greater cost. This means there is a tradeoff between runtime and
accuracy, given by the parameter n_components. Note that solving the Linear
SVM and also the approximate kernel SVM could be greatly accelerated by using
stochastic gradient descent via :class:`sklearn.linear_model.SGDClassifier`.
This is not easily possible for the case of the kernelized SVM.



## <module> {lead}
\##########################################################################
Python package and dataset imports, load dataset
---------------------------------------------------

## <module>#call:print {lead}
Author: Gael Varoquaux <gael dot varoquaux at normalesup dot org>
        Andreas Mueller <amueller@ais.uni-bonn.de>
License: BSD 3 clause

## <module>#import:matplotlib.pyplot {lead}
Standard scientific Python imports

## <module>#import:sklearn {lead}
Import datasets, classifiers and performance metrics

## digits {lead}
The digits dataset

## n_samples {lead}
\#################################################################
Timing and accuracy plots
--------------------------------------------------
To apply an classifier on this data, we need to flatten the image, to
turn the data in a (samples, feature) matrix:

## <module>#assign:data_train, targets_train {lead}
We learn the digits on the first half of the digits

## <module>#assign:data_test, targets_test {lead}
Now predict the value of the digit on the second half:

## <module>#assign:data_test, targets_test {post}
data_test = scaler.transform(data_test)

## kernel_svm {lead}
Create a classifier: a support vector classifier

## feature_map_fourier {lead}
create pipeline from kernel approximation
and linear svm

## kernel_svm_time {lead}
fit and predict using linear and kernel svm:

## <module>#call:plt.figure~1 {lead}
plot the results:

## timescale {lead}
second y axis for timings

## <module>#call:accuracy.plot~3 {lead}
horizontal lines for exact rbf and linear kernels:

## <module>#call:accuracy.plot~5 {lead}
vertical line for dataset dimensionality = 64

## <module>#call:accuracy.set_title {lead}
legends and labels

## pca {lead~1}
\###########################################################################
Decision Surfaces of RBF Kernel SVM and Linear SVM
--------------------------------------------------------
The second plot visualized the decision surfaces of the RBF kernel SVM and
the linear SVM with approximate kernel maps.
The plot shows decision surfaces of the classifiers projected onto
the first two principal components of the data. This visualization should
be taken with a grain of salt since it is just an interesting slice through
the decision surface in 64 dimensions. In particular note that
a datapoint (represented as a dot) does not necessarily be classified
into the region it is lying in, since it will not lie on the plane
that the first two principal components span.
The usage of :class:`RBFSampler` and :class:`Nystroem` is described in detail
in :ref:`kernel_approximation`.

## pca {lead~2}
visualize the decision surface, projected down to the first
two principal components of the dataset

## multiples {lead}
Generate grid along first two principal components

## first {lead}
steps along first component

## second {lead}
steps along second component

## grid {lead}
combine

## titles {lead}
title for the plots

## <module>#for:i, clf in enumerate((kernel_svm, nystroem_approx_svm, fourier_approx_svm)) {lead}
predict and plot

## <module>#for:i, clf in enumerate((kernel_svm, nystroem_approx_svm, fourier_approx_svm))/call:plt.subplot {lead}
Plot the decision boundary. For that, we will assign a color to each
point in the mesh [x_min, x_max]x[y_min, y_max].

## <module>#for:i, clf in enumerate((kernel_svm, nystroem_approx_svm, fourier_approx_svm))/assign:Z~2 {lead}
Put the result into a color plot

## <module>#for:i, clf in enumerate((kernel_svm, nystroem_approx_svm, fourier_approx_svm))/call:plt.scatter {lead}
Plot also the training points
