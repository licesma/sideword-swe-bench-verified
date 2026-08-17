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
:ref:`decompositions`) .



## <module>#import:logging {lead}
Authors: Vlad Niculae, Alexandre Gramfort
License: BSD 3 clause

## <module>#call:logging.basicConfig {lead}
Display progress logs on stdout

## <module>#assign:faces, _ {lead}
\#############################################################################
Load faces data

## faces_centered {lead}
global centering

## <module>#assign:faces_centered~2 {lead}
local centering

## estimators {lead}
\#############################################################################
List of the different estimators, whether to center and transpose the
problem, and whether the transformer uses the clustering API.

## <module>#call:plot_gallery~1 {lead}
\#############################################################################
Plot a sample of the input data

## <module>#for:name, estimator, center in estimators~1 {lead}
\#############################################################################
Do the estimation and plot it

## <module>#for:name, estimator, center in estimators~1/if:hasattr(estimator, 'noise_variance_') and estimator.noise_variance_.ndim > 0 {lead}
Plot an image representing the pixelwise variance provided by the
estimator e.g its noise_variance_ attribute. The Eigenfaces estimator,
via the PCA decomposition, also provides a scalar noise_variance_
(the mean of pixelwise variance) that cannot be displayed as an image
so we skip it.

## <module>#for:name, estimator, center in estimators~1/if:hasattr(estimator, 'noise_variance_') and estimator.noise_variance_.ndim > 0 {trail}
Skip the Eigenfaces case

## <module>#assign:estimators~2 {lead}
\#############################################################################
Various positivity constraints applied to dictionary learning.

## <module>#call:plot_gallery~2 {lead}
\#############################################################################
Plot a sample of the input data

## <module>#for:name, estimator, center in estimators~2 {lead}
\#############################################################################
Do the estimation and plot it
