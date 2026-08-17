---
style: plain
---

## <module> {doc}

=========================
Caching nearest neighbors
=========================

This examples demonstrates how to precompute the k nearest neighbors before
using them in KNeighborsClassifier. KNeighborsClassifier can compute the
nearest neighbors internally, but precomputing them can have several benefits,
such as finer parameter control, caching for multiple use, or custom
implementations.

Here we use the caching property of pipelines to cache the nearest neighbors
graph between multiple fits of KNeighborsClassifier. The first call is slow
since it computes the neighbors graph, while subsequent call are faster as they
do not need to recompute the graph. Here the durations are small since the
dataset is small, but the gain can be more substantial when the dataset grows
larger, or when the grid of parameter to search is large.



## <module>#import:tempfile {lead}
Author: Tom Dupre la Tour

License: BSD 3 clause

## graph_model {lead}
The transformer computes the nearest neighbors graph using the maximum number
of neighbors necessary in the grid search. The classifier model filters the
nearest neighbors graph as required by its own n_neighbors parameter.

## <module>#with:TemporaryDirectory(prefix="sklearn_graph_cache_") {lead}
Note that we give `memory` a directory to cache the graph computation
that will be used several times when tuning the hyperparameters of the
classifier.

## <module>#assign:fig, axes {lead}
Plot the results of the grid search.
