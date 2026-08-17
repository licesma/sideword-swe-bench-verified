---
style: plain
---

## <module> {doc}

===========================================================
Hierarchical clustering: structured vs unstructured ward
===========================================================

Example builds a swiss roll dataset and runs
hierarchical clustering on their position.

For more information, see :ref:`hierarchical_clustering`.

In a first step, the hierarchical clustering is performed without connectivity
constraints on the structure and is solely based on distance, whereas in
a second step the clustering is restricted to the k-Nearest Neighbors
graph: it's a hierarchical clustering with structure prior.

Some of the clusters learned without connectivity constraints do not
respect the structure of the swiss roll and extend across different folds of
the manifolds. On the opposite, when opposing connectivity constraints,
the clusters form a nice parcellation of the swiss roll.



## <module>#import:time {lead}
Authors : Vincent Michel, 2010
          Alexandre Gramfort, 2010
          Gael Varoquaux, 2010
License: BSD 3 clause

## <module>#import:mpl_toolkits.mplot3d {lead}
The following import is required
for 3D projection to work with matplotlib < 3.2

## <module>#import:sklearn.datasets {lead}
Generate data
-------------

We start by generating the Swiss Roll dataset.

## <module>#assign:X[:, 1] {lead}
Make it thinner

## <module>#import:sklearn.cluster {lead}
Compute clustering
------------------

We perform AgglomerativeClustering which comes under Hierarchical Clustering
without any connectivity constraints.

## <module>#import:matplotlib.pyplot {lead}
Plot result
-----------
Plotting the unstructured hierarchical clusters.

## <module>#import:sklearn.neighbors {lead}
We are defining k-Nearest Neighbors with 10 neighbors
-----------------------------------------------------

## <module>#call:print~4 {lead}
Compute clustering
------------------

We perform AgglomerativeClustering again with connectivity constraints.

## fig2 {lead}
Plot result
-----------

Plotting the structured hierarchical clusters.
