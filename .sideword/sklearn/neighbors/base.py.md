---
style: numpy
---

## <module> {doc}
Base and mixin classes for nearest neighbors

## <module>#import:warnings {lead}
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
    ===========
    dist : ndarray
        The input distances
    weights : {'uniform', 'distance' or a callable}
        The kind of weighting used

    Returns
    ========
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

## NeighborsBase {doc}
Base class for nearest neighbors estimators.

## NeighborsBase._check_algorithm_metric#if:callable(self.metric)/if:self.algorithm == 'kd_tree'/raise:ValueError {lead}
callable metric is only valid for brute force and ball_tree

## NeighborsBase._fit#if:self.metric == 'minkowski' {lead}
For minkowski distance, use more efficient methods where available

## NeighborsBase._fit#if:self._fit_method == 'auto'/if:(self.n_neighbors is None or self.n_neighbors < self._fit_X.shape[0] // 2) and self.metric != 'precomputed' {lead}
A tree approach is better for small number of neighbors,
and KDTree is generally faster when available

## NeighborsBase._pairwise#return {lead}
For cross-validation routines to split data correctly

## KNeighborsMixin {doc}
Mixin for k-neighbors searches

## KNeighborsMixin.kneighbors#if:X is not None/else/assign:n_neighbors {lead}
Include an extra neighbor to account for the sample itself being
returned, which is removed later

## KNeighborsMixin.kneighbors#if:self._fit_method == 'brute'/if:self.effective_metric_ == 'euclidean' {lead}
for efficiency, use squared euclidean distances

## KNeighborsMixin.kneighbors#if:self._fit_method == 'brute'/assign:neigh_ind~3 {lead}
argpartition doesn't guarantee sorted order, so we sort again

## KNeighborsMixin.kneighbors#if:not query_is_train/else/if:return_distance~1 {lead}
If the query data is the same as the indexed data, we would like
to ignore the first nearest neighbor of every sample, i.e
the sample itself.

## KNeighborsMixin.kneighbors#if:not query_is_train/else/assign:dup_gr_nbrs {lead}
Corner case: When the number of duplicates are more
than the number of neighbors, the first NN will not
be the sample, but a duplicate.
In that case mask the first duplicate.

## KNeighborsMixin.kneighbors_graph#if:X is not None {lead}
kneighbors does the None handling.

## KNeighborsMixin.kneighbors_graph#if:mode == 'connectivity' {lead}
construct CSR matrix representation of the k-NN graph

## RadiusNeighborsMixin {doc}
Mixin for radius-based neighbors searches

## RadiusNeighborsMixin.radius_neighbors#if:self._fit_method == 'brute'/if:self.effective_metric_ == 'euclidean' {lead}
for efficiency, use squared euclidean distances

## RadiusNeighborsMixin.radius_neighbors#if:self._fit_method == 'brute'/assign:neigh_ind {lead}
See https://github.com/numpy/numpy/issues/5456
if you want to understand why this is initialized this way.

## RadiusNeighborsMixin.radius_neighbors#if:not query_is_train/else/if:return_distance~1 {lead}
If the query data is the same as the indexed data, we would like
to ignore the first nearest neighbor of every sample, i.e
the sample itself.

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
        
