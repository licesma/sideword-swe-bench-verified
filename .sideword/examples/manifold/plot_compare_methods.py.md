---
style: plain
---

## <module> {doc}

=========================================
Comparison of Manifold Learning methods
=========================================

An illustration of dimensionality reduction on the S-curve dataset
with various manifold learning methods.

For a discussion and comparison of these algorithms, see the
:ref:`manifold module page <manifold>`

For a similar example, where the methods are applied to a
sphere dataset, see :ref:`sphx_glr_auto_examples_manifold_plot_manifold_sphere.py`

Note that the purpose of the MDS is to find a low-dimensional
representation of the data (here 2D) in which the distances respect well
the distances in the original high-dimensional space, unlike other
manifold-learning algorithms, it does not seeks an isotropic
representation of the data in the low-dimensional space.



## <module> {lead}
Author: Jake Vanderplas -- <vanderplas@astro.washington.edu>

## <module>#import:matplotlib.pyplot {lead}
Dataset preparation
-------------------

We start by generating the S-curve dataset.

## <module>#import:mpl_toolkits.mplot3d {lead}
unused but required import for doing 3d projections with matplotlib < 3.2

## plot_3d {lead}
Let's look at the original data. Also define some helping
functions, which we will use further on.

## n_neighbors {lead}
Define algorithms for the manifold learning
-------------------------------------------

Manifold learning is an approach to non-linear dimensionality reduction.
Algorithms for this task are based on the idea that the dimensionality of
many data sets is only artificially high.

Read more in the :ref:`User Guide <manifold>`.

## n_neighbors {trail}
neighborhood which is used to recover the locally linear structure

## n_components {trail}
number of coordinates for the manifold

## params {lead}
Locally Linear Embeddings
^^^^^^^^^^^^^^^^^^^^^^^^^

Locally linear embedding (LLE) can be thought of as a series of local
Principal Component Analyses which are globally compared to find the
best non-linear embedding.
Read more in the :ref:`User Guide <locally_linear_embedding>`.

## isomap {lead}
Isomap Embedding
^^^^^^^^^^^^^^^^

Non-linear dimensionality reduction through Isometric Mapping.
Isomap seeks a lower-dimensional embedding which maintains geodesic
distances between all points. Read more in the :ref:`User Guide <isomap>`.

## md_scaling {lead}
Multidimensional scaling
^^^^^^^^^^^^^^^^^^^^^^^^

Multidimensional scaling (MDS) seeks a low-dimensional representation
of the data in which the distances respect well the distances in the
original high-dimensional space.
Read more in the :ref:`User Guide <multidimensional_scaling>`.

## spectral {lead}
Spectral embedding for non-linear dimensionality reduction
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

This implementation uses Laplacian Eigenmaps, which finds a low dimensional
representation of the data using a spectral decomposition of the graph Laplacian.
Read more in the :ref:`User Guide <spectral_embedding>`.

## t_sne {lead}
T-distributed Stochastic Neighbor Embedding
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

It converts similarities between data points to joint probabilities and
tries to minimize the Kullback-Leibler divergence between the joint probabilities
of the low-dimensional embedding and the high-dimensional data. t-SNE has a cost
function that is not convex, i.e. with different initializations we can get
different results. Read more in the :ref:`User Guide <t_sne>`.
