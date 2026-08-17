---
style: plain
---

## <module> {doc}

============================
Faces dataset decompositions
============================

This example applies to :ref:`olivetti_faces_dataset` different unsupervised
matrix decomposition (dimension reduction) methods from the module
:py:mod:`sklearn.decomposition` (see the documentation chapter
:ref:`decompositions`).


- Authors: Vlad Niculae, Alexandre Gramfort
- License: BSD 3 clause


## <module>#import:logging {lead}
Dataset preparation
-------------------

Loading and preprocessing the Olivetti faces dataset.

## <module>#call:logging.basicConfig {lead}
Display progress logs on stdout

## faces_centered {lead}
Global centering (focus on one feature, centering all samples)

## <module>#assign:faces_centered~2 {lead}
Local centering (focus on one sample, centering all features)

## <module>#assign:n_row, n_col {lead}
Define a base function to plot the gallery of faces.

## <module>#call:plot_gallery~1 {lead}
Let's take a look at our data. Gray color indicates negative values,
white indicates positive values.

## pca_estimator {lead~1}
Decomposition
-------------

Initialise different estimators for decomposition and fit each
of them on all images and plot some results. Each estimator extracts
6 components as vectors :math:`h \in \mathbb{R}^{4096}`.
We just displayed these vectors in human-friendly visualisation as 64x64 pixel images.

Read more in the :ref:`User Guide <decompositions>`.

## pca_estimator {lead~2}
Eigenfaces - PCA using randomized SVD
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Linear dimensionality reduction using Singular Value Decomposition (SVD) of the data
to project it to a lower dimensional space.


.. note::

    The Eigenfaces estimator, via the :py:mod:`sklearn.decomposition.PCA`,
    also provides a scalar `noise_variance_` (the mean of pixelwise variance)
    that cannot be displayed as an image.

## nmf_estimator {lead}
Non-negative components - NMF
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Estimate non-negative original data as production of two non-negative matrices.

## <module>#call:nmf_estimator.fit/arg:faces {trail}
original non- negative dataset

## ica_estimator {lead}
Independent components - FastICA
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Independent component analysis separates a multivariate vectors into additive
subcomponents that are maximally independent.

## batch_pca_estimator {lead}
Sparse components - MiniBatchSparsePCA
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Mini-batch sparse PCA (`MiniBatchSparsePCA`) extracts the set of sparse
components that best reconstruct the data. This variant is faster but
less accurate than the similar :py:mod:`sklearn.decomposition.SparsePCA`.

## batch_dict_estimator {lead}
Dictionary learning
^^^^^^^^^^^^^^^^^^^

By default, :class:`MiniBatchDictionaryLearning` divides the data into
mini-batches and optimizes in an online manner by cycling over the
mini-batches for the specified number of iterations.

## kmeans_estimator {lead}
Cluster centers - MiniBatchKMeans
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

`MiniBatchKMeans` is computationally efficient and implements on-line
learning with a `partial_fit` method. That is why it could be beneficial
to enhance some time-consuming algorithms with  `MiniBatchKMeans`.

## fa_estimator {lead}
Factor Analysis components - FA
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

`Factor Analysis` is similar to `PCA` but has the advantage of modelling the
variance in every direction of the input space independently
(heteroscedastic noise).
Read more in the :ref:`User Guide <FA>`.

## <module>#call:plt.figure {lead}
--- Pixelwise variance

## <module>#call:plot_gallery~9 {lead~1}
Decomposition: Dictionary learning
----------------------------------

In the further section, let's consider :ref:`DictionaryLearning` more precisely.
Dictionary learning is a problem that amounts to finding a sparse representation
of the input data as a combination of simple elements. These simple elements form
a dictionary. It is possible to constrain the dictionary and/or coding coefficients
to be positive to match constraints that may be present in the data.

:class:`MiniBatchDictionaryLearning` implements a faster, but less accurate
version of the dictionary learning algorithm that is better suited for large
datasets. Read more in the :ref:`User Guide <MiniBatchDictionaryLearning>`.

## <module>#call:plot_gallery~9 {lead~2}
Plot the same samples from our dataset but with another colormap.
Red indicates negative values, blue indicates positive values,
and white represents zeros.

## dict_pos_dict_estimator {lead~1}
Similar to the previous examples, we change parameters and train
`MiniBatchDictionaryLearning` estimator on all images. Generally,
the dictionary learning and sparse encoding decompose input data
into the dictionary and the coding coefficients matrices.
:math:`X \approx UV`, where :math:`X = [x_1, . . . , x_n]`,
:math:`X \in \mathbb{R}^{m×n}`, dictionary :math:`U \in \mathbb{R}^{m×k}`, coding
coefficients :math:`V \in \mathbb{R}^{k×n}`.

Also below are the results when the dictionary and coding
coefficients are positively constrained.

## dict_pos_dict_estimator {lead~2}
Dictionary learning - positive dictionary
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

In the following section we enforce positivity when finding the dictionary.

## dict_pos_code_estimator {lead}
Dictionary learning - positive code
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Below we constrain the coding coefficients as a positive matrix.

## dict_pos_estimator {lead}
Dictionary learning - positive dictionary & code
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Also below are the results if the dictionary values and coding
coefficients are positively constrained.
