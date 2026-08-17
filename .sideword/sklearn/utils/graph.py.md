---
style: numpy
---

## <module> {doc}

Graph utilities and algorithms

Graphs are represented with their adjacency matrices, preferably using
sparse matrices.


## <module>#import:numpy {lead}
Authors: Aric Hagberg <hagberg@lanl.gov>
         Gael Varoquaux <gael.varoquaux@normalesup.org>
         Jake Vanderplas <vanderplas@astro.washington.edu>
License: BSD 3 clause

## single_source_shortest_path_length {lead}
\##############################################################################
Path and connected component analysis.
Code adapted from networkx

## single_source_shortest_path_length#assign:seen {trail}
level (number of hops) when seen in BFS

## single_source_shortest_path_length#assign:level {trail}
the current level

## single_source_shortest_path_length#assign:next_level/item:source {trail}
dict of nodes to check at next level

## single_source_shortest_path_length#while:next_level/assign:this_level {trail}
advance to next level

## single_source_shortest_path_length#while:next_level/assign:next_level {trail}
and start a new list (fringe)

## single_source_shortest_path_length#while:next_level/for:v in this_level/if:v not in seen/assign:seen[v] {trail}
set the level of vertex v

## single_source_shortest_path_length#return {trail}
return all path lengths as dictionary

## _fix_connected_components {doc}
Add connections to sparse graph to connect unconnected components.

    For each pair of unconnected components, compute all pairwise distances
    from one component to the other, and add a connection on the closest pair
    of samples. This is a hacky way to get a graph with a single connected
    component, which is necessary for example to compute a shortest path
    between all pairs of samples in the graph.

    Parameters
    ----------
    X : array of shape (n_samples, n_features) or (n_samples, n_samples)
        Features to compute the pairwise distances. If `metric =
        "precomputed"`, X is the matrix of pairwise distances.

    graph : sparse matrix of shape (n_samples, n_samples)
        Graph of connection between samples.

    n_connected_components : int
        Number of connected components, as computed by
        `scipy.sparse.csgraph.connected_components`.

    component_labels : array of shape (n_samples)
        Labels of connected components, as computed by
        `scipy.sparse.csgraph.connected_components`.

    mode : {'connectivity', 'distance'}, default='distance'
        Type of graph matrix: 'connectivity' corresponds to the connectivity
        matrix with ones and zeros, and 'distance' corresponds to the distances
        between neighbors according to the given metric.

    metric : str
        Metric used in `sklearn.metrics.pairwise.pairwise_distances`.

    kwargs : kwargs
        Keyword arguments passed to
        `sklearn.metrics.pairwise.pairwise_distances`.

    Returns
    -------
    graph : sparse matrix of shape (n_samples, n_samples)
        Graph of connection between samples, with a single connected component.
    
