---
style: plain
---

## <module> {doc}

Agglomerative clustering with and without structure
===================================================

This example shows the effect of imposing a connectivity graph to capture
local structure in the data. The graph is simply the graph of 20 nearest
neighbors.

There are two advantages of imposing a connectivity. First, clustering
without a connectivity matrix is much faster.

Second, when using a connectivity matrix, single, average and complete
linkage are unstable and tend to create a few clusters that grow very
quickly. Indeed, average and complete linkage fight this percolation behavior
by considering all the distances between two clusters when merging them (
while single linkage exaggerates the behaviour by considering only the
shortest distance between clusters). The connectivity graph breaks this
mechanism for average and complete linkage, making them resemble the more
brittle single linkage. This effect is more pronounced for very sparse graphs
(try decreasing the number of neighbors in kneighbors_graph) and with
complete linkage. In particular, having a very small number of neighbors in
the graph, imposes a geometry that is close to that of single linkage,
which is well known to have this percolation instability.



## <module>#import:time {lead}
Authors: Gael Varoquaux, Nelle Varoquaux
License: BSD 3 clause

## n_samples {lead}
Generate sample data

## knn_graph {lead}
Create a graph capturing local connectivity. Larger number of neighbors
will give more homogeneous clusters to the cost of computation
time. A very large number of neighbors gives more evenly distributed
cluster sizes, but may not impose the local manifold structure of
the data
