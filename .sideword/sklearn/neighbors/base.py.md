---
style: numpy
---

## <module> {doc}
Base and mixin classes for nearest neighbors

## <module>#import:functools {lead}
Authors: Jake Vanderplas <vanderplas@astro.washington.edu>
         Fabian Pedregosa <fabian.pedregosa@inria.fr>
         Alexandre Gramfort <alexandre.gramfort@inria.fr>
         Sparseness support by Lars Buitinck
         Multi-output support by Arnaud Joly <a.joly@ulg.ac.be>

License: BSD 3 clause (C) INRIA, University of Amsterdam

## VALID_METRICS#arg:brute {lead}
The following list comes from the
sklearn.metrics.pairwise doc string

## _check_weights {doc}
Check to make sure weights are valid

## _get_weights {doc}
Get the weights from an array of distances and a parameter ``weights``

    Parameters
    ----------
    dist : ndarray
        The input distances
    weights : {'uniform', 'distance' or a callable}
        The kind of weighting used

    Returns
    -------
    weights_arr : array of the same shape as ``dist``
        if ``weights == 'uniform'``, then returns None
    

## _get_weights#if:weights in (None, 'uniform')/elif:weights == 'distance'/if:dist.dtype is np.dtype(object) {lead}
if user attempts to classify a point that was zero distance from one
or more training points, those training points are weighted as 1.0
and the other points as 0.0

## _get_weights#if:weights in (None, 'uniform')/elif:weights == 'distance'/if:dist.dtype is np.dtype(object)/for:point_dist_i, point_dist in enumerate(dist)/if:hasattr(point_dist, '__contains__') and 0. in point_dist {lead}
check if point_dist is iterable
(ex: RadiusNeighborClassifier.predict may set an element of
dist to 1e-6 to represent an 'outlier')

## _is_sorted_by_data {doc}
Returns whether the graph's non-zero entries are sorted by data

    The non-zero entries are stored in graph.data and graph.indices.
    For each row (or sample), the non-zero entries can be either:
        - sorted by indices, as after graph.sort_indices()
        - sorted by data, as after _check_precomputed(graph)
        - not sorted.

    Parameters
    ----------
    graph : CSR sparse matrix, shape (n_samples, n_samples)
        Neighbors graph as given by kneighbors_graph or radius_neighbors_graph

    Returns
    -------
    res : boolean
        Whether input graph is sorted by data
    

## _check_precomputed {doc}
Check precomputed distance matrix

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
    

## _check_precomputed#if:not _is_sorted_by_data(graph)/assign:row_nnz {lead}
if each sample has the same number of provided neighbors

## _kneighbors_from_graph {doc}
Decompose a nearest neighbors sparse graph into distances and indices

    Parameters
    ----------
    graph : CSR sparse matrix, shape (n_samples, n_samples)
        Neighbors graph as given by kneighbors_graph or radius_neighbors_graph

    n_neighbors : int
        Number of neighbors required for each sample.

    return_distance : boolean
        If False, distances will not be returned

    Returns
    -------
    neigh_dist : array, shape (n_samples, n_neighbors)
        Distances to nearest neighbors. Only present if return_distance=True.

    neigh_ind : array, shape (n_samples, n_neighbors)
        Indices of nearest neighbors.
    

## _kneighbors_from_graph#assign:row_nnz {lead}
number of neighbors by samples

## _kneighbors_from_graph.extract#if:row_nnz.max() == row_nnz_min {lead}
if each sample has the same number of provided neighbors

## _radius_neighbors_from_graph {doc}
Decompose a nearest neighbors sparse graph into distances and indices

    Parameters
    ----------
    graph : CSR sparse matrix, shape (n_samples, n_samples)
        Neighbors graph as given by kneighbors_graph or radius_neighbors_graph

    radius : float > 0
        Radius of neighborhoods.

    return_distance : boolean
        If False, distances will not be returned

    Returns
    -------
    neigh_dist : array, shape (n_samples,) of arrays
        Distances to nearest neighbors. Only present if return_distance=True.

    neigh_ind :array, shape (n_samples,) of arrays
        Indices of nearest neighbors.
    

## NeighborsBase {doc}
Base class for nearest neighbors estimators.

## NeighborsBase._check_algorithm_metric#if:callable(self.metric)/if:self.algorithm == 'kd_tree'/raise:ValueError {lead}
callable metric is only valid for brute force and ball_tree

## NeighborsBase._fit#if:self.metric == 'minkowski' {lead}
For minkowski distance, use more efficient methods where available

## NeighborsBase._fit#if:self.metric == 'precomputed' and X.shape[0] != X.shape[1] {lead}
Precomputed matrix X must be squared

## NeighborsBase._fit#if:self._fit_method == 'auto'/if:(self.n_neighbors is None or self.n_neighbors < self._fit_X.shape[0] // 2) and self.metric != 'precomputed' {lead}
A tree approach is better for small number of neighbors,
and KDTree is generally faster when available

## NeighborsBase._pairwise#return {lead}
For cross-validation routines to split data correctly

## _tree_query_parallel_helper {doc}
Helper for the Parallel calls in KNeighborsMixin.kneighbors

    The Cython method tree.query is not directly picklable by cloudpickle
    under PyPy.
    

## KNeighborsMixin {doc}
Mixin for k-neighbors searches

## KNeighborsMixin._kneighbors_reduce_func {doc}
Reduce a chunk of distances to the nearest neighbors

        Callback to :func:`sklearn.metrics.pairwise.pairwise_distances_chunked`

        Parameters
        ----------
        dist : array of shape (n_samples_chunk, n_samples)
        start : int
            The index in X which the first row of dist corresponds to.
        n_neighbors : int
        return_distance : bool

        Returns
        -------
        dist : array of shape (n_samples_chunk, n_neighbors), optional
            Returned only if return_distance
        neigh : array of shape (n_samples_chunk, n_neighbors)
        

## KNeighborsMixin._kneighbors_reduce_func#assign:neigh_ind~3 {lead}
argpartition doesn't guarantee sorted order, so we sort again

## KNeighborsMixin.kneighbors#if:X is not None/else/assign:n_neighbors {lead}
Include an extra neighbor to account for the sample itself being
returned, which is removed later

## KNeighborsMixin.kneighbors#if:self._fit_method == 'brute' and self.effective_metric_ == 'precomputed' and issparse(X)/elif:self._fit_method == 'brute'/if:self.effective_metric_ == 'euclidean' {lead}
for efficiency, use squared euclidean distances

## KNeighborsMixin.kneighbors#if:self._fit_method == 'brute' and self.effective_metric_ == 'precomputed' and issparse(X)/elif:self._fit_method in ['ball_tree', 'kd_tree']/if:old_joblib/assign:check_pickle {lead}
Deal with change of API in joblib

## KNeighborsMixin.kneighbors#if:not query_is_train/else/if:return_distance~1 {lead}
If the query data is the same as the indexed data, we would like
to ignore the first nearest neighbor of every sample, i.e
the sample itself.

## KNeighborsMixin.kneighbors#if:not query_is_train/else/assign:dup_gr_nbrs {lead}
Corner case: When the number of duplicates are more
than the number of neighbors, the first NN will not
be the sample, but a duplicate.
In that case mask the first duplicate.

## KNeighborsMixin.kneighbors_graph#if:mode == 'connectivity' {lead~1}
check the input only in self.kneighbors

## KNeighborsMixin.kneighbors_graph#if:mode == 'connectivity' {lead~2}
construct CSR matrix representation of the k-NN graph

## _tree_query_radius_parallel_helper {doc}
Helper for the Parallel calls in RadiusNeighborsMixin.radius_neighbors

    The Cython method tree.query_radius is not directly picklable by
    cloudpickle under PyPy.
    

## RadiusNeighborsMixin {doc}
Mixin for radius-based neighbors searches

## RadiusNeighborsMixin._radius_neighbors_reduce_func {doc}
Reduce a chunk of distances to the nearest neighbors

        Callback to :func:`sklearn.metrics.pairwise.pairwise_distances_chunked`

        Parameters
        ----------
        dist : array of shape (n_samples_chunk, n_samples)
        start : int
            The index in X which the first row of dist corresponds to.
        radius : float
        return_distance : bool

        Returns
        -------
        dist : list of n_samples_chunk 1d arrays, optional
            Returned only if return_distance
        neigh : list of n_samples_chunk 1d arrays
        

## RadiusNeighborsMixin.radius_neighbors#if:self._fit_method == 'brute' and self.effective_metric_ == 'precomputed' and issparse(X)/elif:self._fit_method == 'brute'/if:self.effective_metric_ == 'euclidean' {lead}
for efficiency, use squared euclidean distances

## RadiusNeighborsMixin.radius_neighbors#if:self._fit_method == 'brute' and self.effective_metric_ == 'precomputed' and issparse(X)/elif:self._fit_method == 'brute'/if:return_distance/assign:neigh_dist {lead}
See https://github.com/numpy/numpy/issues/5456
to understand why this is initialized this way.

## RadiusNeighborsMixin.radius_neighbors#if:self._fit_method == 'brute' and self.effective_metric_ == 'precomputed' and issparse(X)/elif:self._fit_method in ['ball_tree', 'kd_tree']/if:LooseVersion(joblib.__version__) < LooseVersion('0.12')/assign:delayed_query {lead}
Deal with change of API in joblib

## RadiusNeighborsMixin.radius_neighbors#if:not query_is_train/else/if:return_distance~1 {lead}
If the query data is the same as the indexed data, we would like
to ignore the first nearest neighbor of every sample, i.e
the sample itself.

## RadiusNeighborsMixin.radius_neighbors_graph#if:radius is None {lead}
check the input only in self.radius_neighbors

## RadiusNeighborsMixin.radius_neighbors_graph#if:mode == 'connectivity' {lead}
construct CSR matrix representation of the NN graph

## SupervisedFloatMixin.fit {doc}
Fit the model using X as training data and y as target values

        Parameters
        ----------
        X : {array-like, sparse matrix, BallTree, KDTree}
            Training data. If array or matrix, shape [n_samples, n_features],
            or [n_samples, n_samples] if metric='precomputed'.

        y : {array-like, sparse matrix}
            Target values, array of float values, shape = [n_samples]
             or [n_samples, n_outputs]
        

## SupervisedIntegerMixin.fit {doc}
Fit the model using X as training data and y as target values

        Parameters
        ----------
        X : {array-like, sparse matrix, BallTree, KDTree}
            Training data. If array or matrix, shape [n_samples, n_features],
            or [n_samples, n_samples] if metric='precomputed'.

        y : {array-like, sparse matrix}
            Target values of shape = [n_samples] or [n_samples, n_outputs]

        

## UnsupervisedMixin.fit {doc}
Fit the model using X as training data

        Parameters
        ----------
        X : {array-like, sparse matrix, BallTree, KDTree}
            Training data. If array or matrix, shape [n_samples, n_features],
            or [n_samples, n_samples] if metric='precomputed'.
        
