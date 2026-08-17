---
style: plain
---

## <module> {doc}

====================================
Demonstration of k-means assumptions
====================================

This example is meant to illustrate situations where k-means produces
unintuitive and possibly undesirable clusters.



## <module> {lead}
Author: Phil Roth <mr.phil.roth@gmail.com>
        Arturo Amor <david-arturo.amor-quiroz@inria.fr>
License: BSD 3 clause

## <module>#import:numpy {lead}
Data generation
---------------

The function :func:`~sklearn.datasets.make_blobs` generates isotropic
(spherical) gaussian blobs. To obtain anisotropic (elliptical) gaussian blobs
one has to define a linear `transformation`.

## X_aniso#arg:X {trail}
Anisotropic blobs

## <module>#assign:X_varied, y_varied {trail}
Unequal variance

## X_filtered {trail}
Unevenly sized blobs

## <module>#import:matplotlib.pyplot {lead}
We can visualize the resulting data:

## <module>#import:sklearn.cluster {lead}
Fit models and plot results
---------------------------

The previously generated data is now used to show how
:class:`~sklearn.cluster.KMeans` behaves in the following scenarios:

- Non-optimal number of clusters: in a real setting there is no uniquely
  defined **true** number of clusters. An appropriate number of clusters has
  to be decided from data-based criteria and knowledge of the intended goal.
- Anisotropically distributed blobs: k-means consists of minimizing sample's
  euclidean distances to the centroid of the cluster they are assigned to. As
  a consequence, k-means is more appropriate for clusters that are isotropic
  and normally distributed (i.e. spherical gaussians).
- Unequal variance: k-means is equivalent to taking the maximum likelihood
  estimator for a "mixture" of k gaussian distributions with the same
  variances but with possibly different means.
- Unevenly sized blobs: there is no theoretical result about k-means that
  states that it requires similar cluster sizes to perform well, yet
  minimizing euclidean distances does mean that the more sparse and
  high-dimensional the problem is, the higher is the need to run the algorithm
  with different centroid seeds to ensure a global minimal inertia.

## <module>#assign:y_pred~5 {lead}
Possible solutions
------------------

For an example on how to find a correct number of blobs, see
:ref:`sphx_glr_auto_examples_cluster_plot_kmeans_silhouette_analysis.py`.
In this case it suffices to set `n_clusters=3`.

## <module>#assign:y_pred~6 {lead}
To deal with unevenly sized blobs one can increase the number of random
initializations. In this case we set `n_init=10` to avoid finding a
sub-optimal local minimum. For more details see :ref:`kmeans_sparse_high_dim`.

## <module>#import:sklearn.mixture {lead}
As anisotropic and unequal variances are real limitations of the k-means
algorithm, here we propose instead the use of
:class:`~sklearn.mixture.GaussianMixture`, which also assumes gaussian
clusters but does not impose any constraints on their variances. Notice that
one still has to find the correct number of blobs (see
:ref:`sphx_glr_auto_examples_mixture_plot_gmm_selection.py`).

For an example on how other clustering methods deal with anisotropic or
unequal variance blobs, see the example
:ref:`sphx_glr_auto_examples_cluster_plot_cluster_comparison.py`.

## <module> {post}
Final remarks
-------------

In high-dimensional spaces, Euclidean distances tend to become inflated
(not shown in this example). Running a dimensionality reduction algorithm
prior to k-means clustering can alleviate this problem and speed up the
computations (see the example
:ref:`sphx_glr_auto_examples_text_plot_document_clustering.py`).

In the case where clusters are known to be isotropic, have similar variance
and are not too sparse, the k-means algorithm is quite effective and is one of
the fastest clustering algorithms available. This advantage is lost if one has
to restart it several times to avoid convergence to a local minimum.
