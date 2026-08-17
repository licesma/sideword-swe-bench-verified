---
style: plain
---

## <module> {doc}

===================================
Demo of DBSCAN clustering algorithm
===================================

DBSCAN (Density-Based Spatial Clustering of Applications with Noise) finds core
samples in regions of high density and expands clusters from them. This
algorithm is good for data which contains clusters of similar density.

See the :ref:`sphx_glr_auto_examples_cluster_plot_cluster_comparison.py` example
for a demo of different clustering algorithms on 2D datasets.



## <module>#import:sklearn.datasets {lead}
Data generation
---------------

We use :class:`~sklearn.datasets.make_blobs` to create 3 synthetic clusters.

## <module>#import:matplotlib.pyplot {lead}
We can visualize the resulting data:

## <module>#import:numpy {lead}
Compute DBSCAN
--------------

One can access the labels assigned by :class:`~sklearn.cluster.DBSCAN` using
the `labels_` attribute. Noisy samples are given the label math:`-1`.

## n_clusters_ {lead}
Number of clusters in labels, ignoring noise if present.

## <module>#call:print~3 {lead}
Clustering algorithms are fundamentally unsupervised learning methods.
However, since :class:`~sklearn.datasets.make_blobs` gives access to the true
labels of the synthetic clusters, it is possible to use evaluation metrics
that leverage this "supervised" ground truth information to quantify the
quality of the resulting clusters. Examples of such metrics are the
homogeneity, completeness, V-measure, Rand-Index, Adjusted Rand-Index and
Adjusted Mutual Information (AMI).

If the ground truth labels are not known, evaluation can only be performed
using the model results itself. In that case, the Silhouette Coefficient comes
in handy.

For more information, see the
:ref:`sphx_glr_auto_examples_cluster_plot_adjusted_for_chance_measures.py`
example or the :ref:`clustering_evaluation` module.

## unique_labels {lead}
Plot results
------------

Core samples (large dots) and non-core samples (small dots) are color-coded
according to the asigned cluster. Samples tagged as noise are represented in
black.

## col {lead}
Black used for noise.
