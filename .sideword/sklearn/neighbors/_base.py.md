---
style: numpy
---

## <module> {doc}
Base and mixin classes for nearest neighbors.

## <module>#import:itertools {lead}
Authors: Jake Vanderplas <vanderplas@astro.washington.edu>
         Fabian Pedregosa <fabian.pedregosa@inria.fr>
         Alexandre Gramfort <alexandre.gramfort@inria.fr>
         Sparseness support by Lars Buitinck
         Multi-output support by Arnaud Joly <a.joly@ulg.ac.be>

License: BSD 3 clause (C) INRIA, University of Amsterdam

## <module>#if:sp_base_version < parse_version("1.11")/assign:SCIPY_METRICS {lead}
Deprecated in SciPy 1.9 and removed in SciPy 1.11

## VALID_METRICS#arg:brute {lead}
The following list comes from the
sklearn.metrics.pairwise doc string

## <module>#if:sp_version < parse_version("1.8.0.dev0") {lead}
TODO: Remove filterwarnings in 1.3 when wminkowski is removed

## <module>#if:sp_version < parse_version("1.8.0.dev0")/call:VALID_METRICS["brute"].append {lead}
Before scipy 1.8.0.dev0, wminkowski was the key to use
the weighted minkowski metric.

## _get_weights {doc}
Get the weights from an array of distances and a parameter ``weights``.

    Assume weights have already been validated.

    Parameters
    ----------
    dist : ndarray
        The input distances.

    weights : {'uniform', 'distance'}, callable or None
        The kind of weighting used.

    Returns
    -------
    weights_arr : array of the same shape as ``dist``
        If ``weights == 'uniform'``, then returns None.
    

## _get_weights#if:weights == "distance"/if:dist.dtype is np.dtype(object) {lead}
if user attempts to classify a point that was zero distance from one
or more training points, those training points are weighted as 1.0
and the other points as 0.0

## _get_weights#if:weights == "distance"/if:dist.dtype is np.dtype(object)/for:point_dist_i, point_dist in enumerate(dist)/if:hasattr(point_dist, "__contains__") and 0.0 in point_dist {lead}
check if point_dist is iterable
(ex: RadiusNeighborClassifier.predict may set an element of
dist to 1e-6 to represent an 'outlier')

## _is_sorted_by_data {doc}
Return whether the graph's non-zero entries are sorted by data.

    The non-zero entries are stored in graph.data and graph.indices.
    For each row (or sample), the non-zero entries can be either:
        - sorted by indices, as after graph.sort_indices();
        - sorted by data, as after _check_precomputed(graph);
        - not sorted.

    Parameters
    ----------
    graph : sparse matrix of shape (n_samples, n_samples)
        Neighbors graph as given by `kneighbors_graph` or
        `radius_neighbors_graph`. Matrix should be of format CSR format.

    Returns
    -------
    res : bool
        Whether input graph is sorted by data.
    

## _check_precomputed {doc}
Check precomputed distance matrix.

    If the precomputed distance matrix is sparse, it checks that the non-zero
    entries are sorted by distances. If not, the matrix is copied and sorted.

    Parameters
    ----------
    X : {sparse matrix, array-like}, (n_samples, n_samples)
        Distance matrix to other samples. X may be a sparse matrix, in which
        case only non-zero elements may be considered neighbors.

    Returns
    -------
    X : {sparse matrix, array-like}, (n_samples, n_samples)
        Distance matrix to other samples. X may be a sparse matrix, in which
        case only non-zero elements may be considered neighbors.
    

## sort_graph_by_row_values {doc}
Sort a sparse graph such that each row is stored with increasing values.

    .. versionadded:: 1.2

    Parameters
    ----------
    graph : sparse matrix of shape (n_samples, n_samples)
        Distance matrix to other samples, where only non-zero elements are
        considered neighbors. Matrix is converted to CSR format if not already.

    copy : bool, default=False
        If True, the graph is copied before sorting. If False, the sorting is
        performed inplace. If the graph is not of CSR format, `copy` must be
        True to allow the conversion to CSR format, otherwise an error is
        raised.

    warn_when_not_sorted : bool, default=True
        If True, a :class:`~sklearn.exceptions.EfficiencyWarning` is raised
        when the input graph is not sorted by row values.

    Returns
    -------
    graph : sparse matrix of shape (n_samples, n_samples)
        Distance matrix to other samples, where only non-zero elements are
        considered neighbors. Matrix is in CSR format.
    

## sort_graph_by_row_values#if:graph.format not in ("csr", "csc", "coo", "lil")/elif:copy {trail}
csr format with copy=True

## sort_graph_by_row_values#if:row_nnz.max() == row_nnz.min()/assign:n_samples {lead}
if each sample has the same number of provided neighbors

## _kneighbors_from_graph {doc}
Decompose a nearest neighbors sparse graph into distances and indices.

    Parameters
    ----------
    graph : sparse matrix of shape (n_samples, n_samples)
        Neighbors graph as given by `kneighbors_graph` or
        `radius_neighbors_graph`. Matrix should be of format CSR format.

    n_neighbors : int
        Number of neighbors required for each sample.

    return_distance : bool
        Whether or not to return the distances.

    Returns
    -------
    neigh_dist : ndarray of shape (n_samples, n_neighbors)
        Distances to nearest neighbors. Only present if `return_distance=True`.

    neigh_ind : ndarray of shape (n_samples, n_neighbors)
        Indices of nearest neighbors.
    

## _kneighbors_from_graph#assign:row_nnz {lead}
number of neighbors by samples

## _kneighbors_from_graph.extract#if:row_nnz.max() == row_nnz_min {lead}
if each sample has the same number of provided neighbors

## _radius_neighbors_from_graph {doc}
Decompose a nearest neighbors sparse graph into distances and indices.

    Parameters
    ----------
    graph : sparse matrix of shape (n_samples, n_samples)
        Neighbors graph as given by `kneighbors_graph` or
        `radius_neighbors_graph`. Matrix should be of format CSR format.

    radius : float
        Radius of neighborhoods which should be strictly positive.

    return_distance : bool
        Whether or not to return the distances.

    Returns
    -------
    neigh_dist : ndarray of shape (n_samples,) of arrays
        Distances to nearest neighbors. Only present if `return_distance=True`.

    neigh_ind : ndarray of shape (n_samples,) of arrays
        Indices of nearest neighbors.
    

## NeighborsBase {doc}
Base class for nearest neighbors estimators.

## NeighborsBase._check_algorithm_metric#if:callable(self.metric)/if:self.algorithm == "kd_tree"/raise:ValueError {lead}
callable metric is only valid for brute force and ball_tree

## NeighborsBase._fit#if:self._get_tags()["requires_y"]/if:is_classifier(self)/if:y.ndim == 1 or y.ndim == 2 and y.shape[1] == 1 {lead}
Classification targets require a specific format

## NeighborsBase._fit#if:self.metric == "minkowski" {lead}
For minkowski distance, use more efficient methods where available

## NeighborsBase._fit#if:self.metric == "minkowski"/if:p == 1 and w is None/else/assign:self.effective_metric_params_["p"] {lead}
Use the generic minkowski metric, possibly weighted.

## NeighborsBase._fit#if:self.metric == "precomputed"/if:X.shape[0] != X.shape[1] {lead}
Precomputed matrix X must be squared

## NeighborsBase._fit#if:self._fit_method == "auto"/if:self.metric == "precomputed" or self._fit_X.shape[1] > 15 or ( self.n_neighbors is not None and self.n_neighbors >= self._fit_X.shape[0] // 2 ) {lead}
A tree approach is better for small number of neighbors or small
number of features, with KDTree generally faster when available

## NeighborsBase._fit#if:self._fit_method == "auto"/if:self.metric == "precomputed" or self._fit_X.shape[1] > 15 or ( self.n_neighbors is not None and self.n_neighbors >= self._fit_X.shape[0] // 2 )/else/if:self.effective_metric_ in ("wminkowski", "minkowski") and self.effective_metric_params_["p"] < 1/assign:self._fit_method {lead}
TODO(1.3): remove "wminkowski"

## NeighborsBase._fit#if:self._fit_method == "auto"/if:self.metric == "precomputed" or self._fit_X.shape[1] > 15 or ( self.n_neighbors is not None and self.n_neighbors >= self._fit_X.shape[0] // 2 )/else/if:self.effective_metric_ in ("wminkowski", "minkowski") and self.effective_metric_params_["p"] < 1/elif:self.effective_metric_ == "minkowski" and self.effective_metric_params_.get("w") is not None/assign:self._fit_method {lead}
Be consistent with scipy 1.8 conventions: in scipy 1.8,
'wminkowski' was removed in favor of passing a
weight vector directly to 'minkowski'.

'wminkowski' is not part of valid metrics for KDTree but
the 'minkowski' without weights is.

Hence, we detect this case and choose BallTree
which supports 'wminkowski'.

## NeighborsBase._fit#if:self.effective_metric_ in ("wminkowski", "minkowski") and self.effective_metric_params_["p"] < 1/if:self._fit_method == "brute" {lead~1}
TODO(1.3): remove "wminkowski"

## NeighborsBase._fit#if:self.effective_metric_ in ("wminkowski", "minkowski") and self.effective_metric_params_["p"] < 1/if:self._fit_method == "brute" {lead~2}
For 0 < p < 1 Minkowski distances aren't valid distance
metric as they do not satisfy triangular inequality:
they are semi-metrics.
algorithm="kd_tree" and algorithm="ball_tree" can't be used because
KDTree and BallTree require a proper distance metric to work properly.
However, the brute-force algorithm supports semi-metrics.

## NeighborsBase._fit#if:self.effective_metric_ in ("wminkowski", "minkowski") and self.effective_metric_params_["p"] < 1/if:self._fit_method == "brute"/else {trail}
self._fit_method in ("kd_tree", "ball_tree")

## NeighborsBase._more_tags#return {lead}
For cross-validation routines to split data correctly

## _tree_query_parallel_helper {doc}
Helper for the Parallel calls in KNeighborsMixin.kneighbors.

    The Cython method tree.query is not directly picklable by cloudpickle
    under PyPy.
    

## KNeighborsMixin {doc}
Mixin for k-neighbors searches.

## KNeighborsMixin._kneighbors_reduce_func {doc}
Reduce a chunk of distances to the nearest neighbors.

        Callback to :func:`sklearn.metrics.pairwise.pairwise_distances_chunked`

        Parameters
        ----------
        dist : ndarray of shape (n_samples_chunk, n_samples)
            The distance matrix.

        start : int
            The index in X which the first row of dist corresponds to.

        n_neighbors : int
            Number of neighbors required for each sample.

        return_distance : bool
            Whether or not to return the distances.

        Returns
        -------
        dist : array of shape (n_samples_chunk, n_neighbors)
            Returned only if `return_distance=True`.

        neigh : array of shape (n_samples_chunk, n_neighbors)
            The neighbors indices.
        

## KNeighborsMixin._kneighbors_reduce_func#assign:neigh_ind~3 {lead}
argpartition doesn't guarantee sorted order, so we sort again

## KNeighborsMixin.kneighbors#if:query_is_train/assign:n_neighbors {lead}
Include an extra neighbor to account for the sample itself being
returned, which is removed later

## KNeighborsMixin.kneighbors#if:use_pairwise_distances_reductions/elif:self._fit_method == "brute"/assign:reduce_func {lead~1}
Joblib-based backend, which is used when user-defined callable
are passed for metric.

## KNeighborsMixin.kneighbors#if:use_pairwise_distances_reductions/elif:self._fit_method == "brute"/assign:reduce_func {lead~2}
This won't be used in the future once PairwiseDistancesReductions
support:
  - DistanceMetrics which work on supposedly binary data
  - CSR-dense and dense-CSR case if 'euclidean' in metric.

## KNeighborsMixin.kneighbors#if:use_pairwise_distances_reductions/elif:self._fit_method == "brute"/if:self.effective_metric_ == "euclidean" {lead}
for efficiency, use squared euclidean distances

## KNeighborsMixin.kneighbors#if:not query_is_train/else/if:return_distance~1 {lead}
If the query data is the same as the indexed data, we would like
to ignore the first nearest neighbor of every sample, i.e
the sample itself.

## KNeighborsMixin.kneighbors#if:not query_is_train/else/assign:dup_gr_nbrs {lead}
Corner case: When the number of duplicates are more
than the number of neighbors, the first NN will not
be the sample, but a duplicate.
In that case mask the first duplicate.

## KNeighborsMixin.kneighbors_graph#if:mode == "connectivity" {lead~1}
check the input only in self.kneighbors

## KNeighborsMixin.kneighbors_graph#if:mode == "connectivity" {lead~2}
construct CSR matrix representation of the k-NN graph

## _tree_query_radius_parallel_helper {doc}
Helper for the Parallel calls in RadiusNeighborsMixin.radius_neighbors.

    The Cython method tree.query_radius is not directly picklable by
    cloudpickle under PyPy.
    

## RadiusNeighborsMixin {doc}
Mixin for radius-based neighbors searches.

## RadiusNeighborsMixin._radius_neighbors_reduce_func {doc}
Reduce a chunk of distances to the nearest neighbors.

        Callback to :func:`sklearn.metrics.pairwise.pairwise_distances_chunked`

        Parameters
        ----------
        dist : ndarray of shape (n_samples_chunk, n_samples)
            The distance matrix.

        start : int
            The index in X which the first row of dist corresponds to.

        radius : float
            The radius considered when making the nearest neighbors search.

        return_distance : bool
            Whether or not to return the distances.

        Returns
        -------
        dist : list of ndarray of shape (n_samples_chunk,)
            Returned only if `return_distance=True`.

        neigh : list of ndarray of shape (n_samples_chunk,)
            The neighbors indices.
        

## RadiusNeighborsMixin.radius_neighbors#if:use_pairwise_distances_reductions/elif:self._fit_method == "brute"/if:self.effective_metric_ == "euclidean" {lead~1}
Joblib-based backend, which is used when user-defined callable
are passed for metric.

## RadiusNeighborsMixin.radius_neighbors#if:use_pairwise_distances_reductions/elif:self._fit_method == "brute"/if:self.effective_metric_ == "euclidean" {lead~2}
This won't be used in the future once PairwiseDistancesReductions
support:
  - DistanceMetrics which work on supposedly binary data
  - CSR-dense and dense-CSR case if 'euclidean' in metric.

## RadiusNeighborsMixin.radius_neighbors#if:use_pairwise_distances_reductions/elif:self._fit_method == "brute"/if:self.effective_metric_ == "euclidean" {lead~3}
for efficiency, use squared euclidean distances

## RadiusNeighborsMixin.radius_neighbors#if:not query_is_train/else/if:return_distance~1 {lead}
If the query data is the same as the indexed data, we would like
to ignore the first nearest neighbor of every sample, i.e
the sample itself.

## RadiusNeighborsMixin.radius_neighbors_graph#if:radius is None {lead}
check the input only in self.radius_neighbors

## RadiusNeighborsMixin.radius_neighbors_graph#if:mode == "connectivity" {lead}
construct CSR matrix representation of the NN graph
