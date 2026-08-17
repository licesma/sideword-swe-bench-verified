---
style: plain
---

## <module> {doc}

=============================================
Manifold Learning methods on a severed sphere
=============================================

An application of the different :ref:`manifold` techniques
on a spherical data-set. Here one can see the use of
dimensionality reduction in order to gain some intuition
regarding the manifold learning methods. Regarding the dataset,
the poles are cut from the sphere, as well as a thin slice down its
side. This enables the manifold learning techniques to
'spread it open' whilst projecting it onto two dimensions.

For a similar example, where the methods are applied to the
S-curve dataset, see :ref:`sphx_glr_auto_examples_manifold_plot_compare_methods.py`

Note that the purpose of the :ref:`MDS <multidimensional_scaling>` is
to find a low-dimensional representation of the data (here 2D) in
which the distances respect well the distances in the original
high-dimensional space, unlike other manifold-learning algorithms,
it does not seeks an isotropic representation of the data in
the low-dimensional space. Here the manifold problem matches fairly
that of representing a flat map of the Earth, as with
`map projection <https://en.wikipedia.org/wiki/Map_projection>`_



## <module>#import:time {lead}
Author: Jaques Grobler <jaques.grobler@inria.fr>
License: BSD 3 clause

## <module>#import:mpl_toolkits.mplot3d {lead}
Unused but required import for doing 3d projections with matplotlib < 3.2

## n_neighbors {lead}
Variables for manifold learning.

## random_state {lead}
Create our sphere.

## indices {lead}
Sever the poles from the sphere.

## fig {lead}
Plot our dataset.

## methods {lead}
Perform Locally Linear Embedding Manifold learning

## <module>#assign:t0~1 {lead}
Perform Isomap Manifold learning.

## <module>#assign:t0~2 {lead}
Perform Multi-dimensional scaling.

## <module>#assign:t0~3 {lead}
Perform Spectral Embedding.

## <module>#assign:t0~4 {lead}
Perform t-distributed stochastic neighbor embedding.
