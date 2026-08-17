---
style: plain
---

## <module> {doc}

=============================================================================
Various Agglomerative Clustering on a 2D embedding of digits
=============================================================================

An illustration of various linkage option for agglomerative clustering on
a 2D embedding of the digits dataset.

The goal of this example is to show intuitively how the metrics behave, and
not to find good clusters for the digits. This is why the example works on a
2D embedding.

What this example shows us is the behavior "rich getting richer" of
agglomerative clustering that tends to create uneven cluster sizes.
This behavior is pronounced for the average linkage strategy,
that ends up with a couple of singleton clusters, while in the case
of single linkage we get a single central cluster with all other clusters
being drawn from noise points around the fringes.


## <module>#call:print~1 {lead}
Authors: Gael Varoquaux
License: BSD 3 clause (C) INRIA 2014

## nudge_images#assign:shift {lead}
Having a larger dataset shows more clearly the behavior of the
methods, but we multiply the size of the dataset only by 2, as the
cost of the hierarchical clustering methods are strongly
super-linear in n_samples

## plot_clustering {lead}
----------------------------------------------------------------------
Visualize the clustering

## <module>#call:print~2 {lead}
----------------------------------------------------------------------
2D embedding of the digits dataset
