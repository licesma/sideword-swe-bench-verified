---
style: numpy
---

## <module> {doc}
Affinity Propagation clustering algorithm.

## <module> {lead}
Author: Alexandre Gramfort alexandre.gramfort@inria.fr
       Gael Varoquaux gael.varoquaux@normalesup.org

## <module>#import:numpy {lead}
License: BSD 3 clause

## _equal_similarities_and_preferences.all_equal_similarities#assign:mask {lead}
Create mask to ignore diagonal of S

## affinity_propagation {doc}
Perform Affinity Propagation Clustering of data

    Read more in the :ref:`User Guide <affinity_propagation>`.

    Parameters
    ----------

    S : array-like, shape (n_samples, n_samples)
        Matrix of similarities between points

    preference : array-like, shape (n_samples,) or float, optional
        Preferences for each point - points with larger values of
        preferences are more likely to be chosen as exemplars. The number of
        exemplars, i.e. of clusters, is influenced by the input preferences
        value. If the preferences are not passed as arguments, they will be
        set to the median of the input similarities (resulting in a moderate
        number of clusters). For a smaller amount of clusters, this can be set
        to the minimum value of the similarities.

    convergence_iter : int, optional, default: 15
        Number of iterations with no change in the number
        of estimated clusters that stops the convergence.

    max_iter : int, optional, default: 200
        Maximum number of iterations

    damping : float, optional, default: 0.5
        Damping factor between 0.5 and 1.

    copy : boolean, optional, default: True
        If copy is False, the affinity matrix is modified inplace by the
        algorithm, for memory efficiency

    verbose : boolean, optional, default: False
        The verbosity level

    return_n_iter : bool, default False
        Whether or not to return the number of iterations.

    Returns
    -------

    cluster_centers_indices : array, shape (n_clusters,)
        index of clusters centers

    labels : array, shape (n_samples,)
        cluster labels for each point

    n_iter : int
        number of iterations run. Returned only if `return_n_iter` is
        set to True.

    Notes
    -----
    For an example, see :ref:`examples/cluster/plot_affinity_propagation.py
    <sphx_glr_auto_examples_cluster_plot_affinity_propagation.py>`.

    When the algorithm does not converge, it returns an empty array as
    ``cluster_center_indices`` and ``-1`` as label for each training sample.

    When all training samples have equal similarities and equal preferences,
    the assignment of cluster centers and labels depends on the preference.
    If the preference is smaller than the similarities, a single cluster center
    and label ``0`` for every sample will be returned. Otherwise, every
    training sample becomes its own cluster center and is assigned a unique
    label.

    References
    ----------
    Brendan J. Frey and Delbert Dueck, "Clustering by Passing Messages
    Between Data Points", Science Feb. 2007
    

## affinity_propagation#if:n_samples == 1 or _equal_similarities_and_preferences(S, preference)/call:warnings.warn {lead}
It makes no sense to run the algorithm in this case, so return 1 or
n_samples clusters, depending on preferences

## affinity_propagation#assign:S.flat[::(n_samples + 1)] {lead}
Place preference on the diagonal of S

## affinity_propagation#assign:R/arg:(n_samples, n_samples)/item:n_samples~1 {trail}
Initialize messages

## affinity_propagation#assign:tmp {lead}
Intermediate results

## affinity_propagation#assign:S~2 {lead}
Remove degeneracies

## affinity_propagation#assign:e {lead}
Execute parallel affinity propagation updates

## affinity_propagation#for:it in range(max_iter)/call:np.add {lead}
tmp = A + S; compute responsibilities

## affinity_propagation#for:it in range(max_iter)/assign:Y/item:ind {trail}
np.max(A + S, axis=1)

## affinity_propagation#for:it in range(max_iter)/call:np.subtract {lead}
tmp = Rnew

## affinity_propagation#for:it in range(max_iter)/assign:tmp~1 {lead}
Damping

## affinity_propagation#for:it in range(max_iter)/call:np.maximum {lead}
tmp = Rp; compute availabilities

## affinity_propagation#for:it in range(max_iter)/assign:tmp~2 {lead}
tmp = -Anew

## affinity_propagation#for:it in range(max_iter)/assign:tmp~3 {lead}
Damping

## affinity_propagation#for:it in range(max_iter)/assign:E {lead}
Check for convergence

## affinity_propagation#assign:K {trail}
Identify exemplars

## affinity_propagation#if:K > 0/assign:c[I]~1/arg:K {trail}
Identify clusters

## affinity_propagation#if:K > 0/for:k in range(K) {lead}
Refine the final set of exemplars and clusters and return results

## affinity_propagation#if:K > 0/assign:cluster_centers_indices {lead}
Reduce labels to a sorted, gapless, list

## AffinityPropagation {lead}
\##############################################################################

## AffinityPropagation.fit {doc}
Fit the clustering from features, or affinity matrix.

        Parameters
        ----------
        X : array-like or sparse matrix, shape (n_samples, n_features), or \
            array-like, shape (n_samples, n_samples)
            Training instances to cluster, or similarities / affinities between
            instances if ``affinity='precomputed'``. If a sparse feature matrix
            is provided, it will be converted into a sparse ``csr_matrix``.

        y : Ignored
            Not used, present here for API consistency by convention.

        Returns
        -------
        self

        

## AffinityPropagation.predict {doc}
Predict the closest cluster each sample in X belongs to.

        Parameters
        ----------
        X : array-like or sparse matrix, shape (n_samples, n_features)
            New data to predict. If a sparse matrix is provided, it will be
            converted into a sparse ``csr_matrix``.

        Returns
        -------
        labels : ndarray, shape (n_samples,)
            Cluster labels.
        

## AffinityPropagation.fit_predict {doc}
Fit the clustering from features or affinity matrix, and return
        cluster labels.

        Parameters
        ----------
        X : array-like or sparse matrix, shape (n_samples, n_features), or \
            array-like, shape (n_samples, n_samples)
            Training instances to cluster, or similarities / affinities between
            instances if ``affinity='precomputed'``. If a sparse feature matrix
            is provided, it will be converted into a sparse ``csr_matrix``.

        y : Ignored
            Not used, present here for API consistency by convention.

        Returns
        -------
        labels : ndarray, shape (n_samples,)
            Cluster labels.
        
