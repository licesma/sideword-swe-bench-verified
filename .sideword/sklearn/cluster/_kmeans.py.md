---
style: numpy
---

## <module> {doc}
K-means clustering.

## <module>#import:abc {lead}
Authors: Gael Varoquaux <gael.varoquaux@normalesup.org>
         Thomas Rueckstiess <ruecksti@in.tum.de>
         James Bergstra <james.bergstra@umontreal.ca>
         Jan Schlueter <scikit-learn@jan-schlueter.de>
         Nelle Varoquaux
         Peter Prettenhofer <peter.prettenhofer@gmail.com>
         Olivier Grisel <olivier.grisel@ensta.org>
         Mathieu Blondel <mathieu@mblondel.org>
         Robert Layton <robertlayton@gmail.com>
License: BSD 3 clause

## kmeans_plusplus#decorator:validate_params {lead}
\##############################################################################
Initialization heuristic

## kmeans_plusplus#call:check_array {lead}
Check data

## kmeans_plusplus#if:x_squared_norms is None {lead}
Check parameters

## kmeans_plusplus#assign:centers, indices {lead}
Call private k-means++

## _kmeans_plusplus {doc}
Computational component for initialization of n_clusters by
    k-means++. Prior validation of data is assumed.

    Parameters
    ----------
    X : {ndarray, sparse matrix} of shape (n_samples, n_features)
        The data to pick seeds for.

    n_clusters : int
        The number of seeds to choose.

    x_squared_norms : ndarray of shape (n_samples,)
        Squared Euclidean norm of each data point.

    random_state : RandomState instance
        The generator used to initialize the centers.
        See :term:`Glossary <random_state>`.

    n_local_trials : int, default=None
        The number of seeding trials for each center (except the first),
        of which the one reducing inertia the most is greedily chosen.
        Set to None to make the number of trials depend logarithmically
        on the number of seeds (2+log(k)); this is the default.

    Returns
    -------
    centers : ndarray of shape (n_clusters, n_features)
        The initial centers for k-means.

    indices : ndarray of shape (n_clusters,)
        The index location of the chosen centers in the data array X. For a
        given index and center, X[index] = center.
    

## _kmeans_plusplus#if:n_local_trials is None {lead}
Set the number of local seeding trials if none is given

## _kmeans_plusplus#if:n_local_trials is None/assign:n_local_trials {lead}
This is what Arthur/Vassilvitskii tried, but did not report
specific results for other than mentioning in the conclusion
that it helped.

## _kmeans_plusplus#assign:center_id {lead}
Pick first center randomly and track index of point

## _kmeans_plusplus#assign:closest_dist_sq {lead}
Initialize list of closest distances and calculate current potential

## _kmeans_plusplus#for:c in range(1, n_clusters) {lead}
Pick the remaining n_clusters-1 points

## _kmeans_plusplus#for:c in range(1, n_clusters)/assign:rand_vals {lead}
Choose center candidates by sampling with probability proportional
to the squared distance to the closest existing center

## _kmeans_plusplus#for:c in range(1, n_clusters)/call:np.clip {lead}
XXX: numerical imprecision can result in a candidate_id out of range

## _kmeans_plusplus#for:c in range(1, n_clusters)/assign:distance_to_candidates {lead}
Compute distances to center candidates

## _kmeans_plusplus#for:c in range(1, n_clusters)/call:np.minimum {lead}
update closest distances squared and potential for each candidate

## _kmeans_plusplus#for:c in range(1, n_clusters)/assign:best_candidate~1 {lead}
Decide which candidate is the best

## _kmeans_plusplus#for:c in range(1, n_clusters)/if:sp.issparse(X) {lead}
Permanently add best center candidate found in local tries

## _tolerance {lead}
\##############################################################################
K-means batch estimation by EM (expectation maximization)

## _tolerance {doc}
Return a tolerance which is dependent on the dataset.

## k_means {doc}
Perform K-means clustering algorithm.

    Read more in the :ref:`User Guide <k_means>`.

    Parameters
    ----------
    X : {array-like, sparse matrix} of shape (n_samples, n_features)
        The observations to cluster. It must be noted that the data
        will be converted to C ordering, which will cause a memory copy
        if the given data is not C-contiguous.

    n_clusters : int
        The number of clusters to form as well as the number of
        centroids to generate.

    sample_weight : array-like of shape (n_samples,), default=None
        The weights for each observation in `X`. If `None`, all observations
        are assigned equal weight.

    init : {'k-means++', 'random'}, callable or array-like of shape \
            (n_clusters, n_features), default='k-means++'
        Method for initialization:

        - `'k-means++'` : selects initial cluster centers for k-mean
          clustering in a smart way to speed up convergence. See section
          Notes in k_init for more details.
        - `'random'`: choose `n_clusters` observations (rows) at random from data
          for the initial centroids.
        - If an array is passed, it should be of shape `(n_clusters, n_features)`
          and gives the initial centers.
        - If a callable is passed, it should take arguments `X`, `n_clusters` and a
          random state and return an initialization.

    n_init : 'auto' or int, default=10
        Number of time the k-means algorithm will be run with different
        centroid seeds. The final results will be the best output of
        n_init consecutive runs in terms of inertia.

        When `n_init='auto'`, the number of runs depends on the value of init:
        10 if using `init='random'`, 1 if using `init='kmeans++'`.

        .. versionadded:: 1.2
           Added 'auto' option for `n_init`.

        .. versionchanged:: 1.4
           Default value for `n_init` will change from 10 to `'auto'` in version 1.4.

    max_iter : int, default=300
        Maximum number of iterations of the k-means algorithm to run.

    verbose : bool, default=False
        Verbosity mode.

    tol : float, default=1e-4
        Relative tolerance with regards to Frobenius norm of the difference
        in the cluster centers of two consecutive iterations to declare
        convergence.

    random_state : int, RandomState instance or None, default=None
        Determines random number generation for centroid initialization. Use
        an int to make the randomness deterministic.
        See :term:`Glossary <random_state>`.

    copy_x : bool, default=True
        When pre-computing distances it is more numerically accurate to center
        the data first. If `copy_x` is True (default), then the original data is
        not modified. If False, the original data is modified, and put back
        before the function returns, but small numerical differences may be
        introduced by subtracting and then adding the data mean. Note that if
        the original data is not C-contiguous, a copy will be made even if
        `copy_x` is False. If the original data is sparse, but not in CSR format,
        a copy will be made even if `copy_x` is False.

    algorithm : {"lloyd", "elkan", "auto", "full"}, default="lloyd"
        K-means algorithm to use. The classical EM-style algorithm is `"lloyd"`.
        The `"elkan"` variation can be more efficient on some datasets with
        well-defined clusters, by using the triangle inequality. However it's
        more memory intensive due to the allocation of an extra array of shape
        `(n_samples, n_clusters)`.

        `"auto"` and `"full"` are deprecated and they will be removed in
        Scikit-Learn 1.3. They are both aliases for `"lloyd"`.

        .. versionchanged:: 0.18
            Added Elkan algorithm

        .. versionchanged:: 1.1
            Renamed "full" to "lloyd", and deprecated "auto" and "full".
            Changed "auto" to use "lloyd" instead of "elkan".

    return_n_iter : bool, default=False
        Whether or not to return the number of iterations.

    Returns
    -------
    centroid : ndarray of shape (n_clusters, n_features)
        Centroids found at the last iteration of k-means.

    label : ndarray of shape (n_samples,)
        The `label[i]` is the code or index of the centroid the
        i'th observation is closest to.

    inertia : float
        The final value of the inertia criterion (sum of squared distances to
        the closest centroid for all observations in the training set).

    best_n_iter : int
        Number of iterations corresponding to the best results.
        Returned only if `return_n_iter` is set to True.
    

## _kmeans_single_elkan {doc}
A single run of k-means elkan, assumes preparation completed prior.

    Parameters
    ----------
    X : {ndarray, sparse matrix} of shape (n_samples, n_features)
        The observations to cluster. If sparse matrix, must be in CSR format.

    sample_weight : array-like of shape (n_samples,)
        The weights for each observation in X.

    centers_init : ndarray of shape (n_clusters, n_features)
        The initial centers.

    max_iter : int, default=300
        Maximum number of iterations of the k-means algorithm to run.

    verbose : bool, default=False
        Verbosity mode.

    tol : float, default=1e-4
        Relative tolerance with regards to Frobenius norm of the difference
        in the cluster centers of two consecutive iterations to declare
        convergence.
        It's not advised to set `tol=0` since convergence might never be
        declared due to rounding errors. Use a very small number instead.

    n_threads : int, default=1
        The number of OpenMP threads to use for the computation. Parallelism is
        sample-wise on the main cython loop which assigns each sample to its
        closest center.

    Returns
    -------
    centroid : ndarray of shape (n_clusters, n_features)
        Centroids found at the last iteration of k-means.

    label : ndarray of shape (n_samples,)
        label[i] is the code or index of the centroid the
        i'th observation is closest to.

    inertia : float
        The final value of the inertia criterion (sum of squared distances to
        the closest centroid for all observations in the training set).

    n_iter : int
        Number of iterations run.
    

## _kmeans_single_elkan#assign:centers {lead}
Buffers to avoid new allocations at each iteration.

## _kmeans_single_elkan#for:i in range(max_iter)/assign:center_half_distances {lead}
compute new pairwise distances between centers and closest other
center of each center for next iterations

## _kmeans_single_elkan#for:i in range(max_iter)/if:np.array_equal(labels, labels_old)/if:verbose {lead}
First check the labels for strict convergence.

## _kmeans_single_elkan#for:i in range(max_iter)/if:np.array_equal(labels, labels_old)/else/assign:center_shift_tot {lead}
No strict convergence, check for tol based convergence.

## _kmeans_single_elkan#if:not strict_convergence/call:elkan_iter {lead}
rerun E-step so that predicted labels match cluster centers

## _kmeans_single_lloyd {doc}
A single run of k-means lloyd, assumes preparation completed prior.

    Parameters
    ----------
    X : {ndarray, sparse matrix} of shape (n_samples, n_features)
        The observations to cluster. If sparse matrix, must be in CSR format.

    sample_weight : ndarray of shape (n_samples,)
        The weights for each observation in X.

    centers_init : ndarray of shape (n_clusters, n_features)
        The initial centers.

    max_iter : int, default=300
        Maximum number of iterations of the k-means algorithm to run.

    verbose : bool, default=False
        Verbosity mode

    tol : float, default=1e-4
        Relative tolerance with regards to Frobenius norm of the difference
        in the cluster centers of two consecutive iterations to declare
        convergence.
        It's not advised to set `tol=0` since convergence might never be
        declared due to rounding errors. Use a very small number instead.

    n_threads : int, default=1
        The number of OpenMP threads to use for the computation. Parallelism is
        sample-wise on the main cython loop which assigns each sample to its
        closest center.

    Returns
    -------
    centroid : ndarray of shape (n_clusters, n_features)
        Centroids found at the last iteration of k-means.

    label : ndarray of shape (n_samples,)
        label[i] is the code or index of the centroid the
        i'th observation is closest to.

    inertia : float
        The final value of the inertia criterion (sum of squared distances to
        the closest centroid for all observations in the training set).

    n_iter : int
        Number of iterations run.
    

## _kmeans_single_lloyd#assign:centers {lead}
Buffers to avoid new allocations at each iteration.

## _kmeans_single_lloyd#with:threadpool_limits(limits=1, user_api="blas") {lead}
Threadpoolctl context to limit the number of threads in second level of
nested parallelism (i.e. BLAS) to avoid oversubscription.

## _kmeans_single_lloyd#with:threadpool_limits(limits=1, user_api="blas")/for:i in range(max_iter)/if:np.array_equal(labels, labels_old)/if:verbose {lead}
First check the labels for strict convergence.

## _kmeans_single_lloyd#with:threadpool_limits(limits=1, user_api="blas")/for:i in range(max_iter)/if:np.array_equal(labels, labels_old)/else/assign:center_shift_tot {lead}
No strict convergence, check for tol based convergence.

## _kmeans_single_lloyd#with:threadpool_limits(limits=1, user_api="blas")/if:not strict_convergence/call:lloyd_iter {lead}
rerun E-step so that predicted labels match cluster centers

## _labels_inertia {doc}
E step of the K-means EM algorithm.

    Compute the labels and the inertia of the given samples and centers.

    Parameters
    ----------
    X : {ndarray, sparse matrix} of shape (n_samples, n_features)
        The input samples to assign to the labels. If sparse matrix, must
        be in CSR format.

    sample_weight : ndarray of shape (n_samples,)
        The weights for each observation in X.

    x_squared_norms : ndarray of shape (n_samples,)
        Precomputed squared euclidean norm of each data point, to speed up
        computations.

    centers : ndarray of shape (n_clusters, n_features)
        The cluster centers.

    n_threads : int, default=1
        The number of OpenMP threads to use for the computation. Parallelism is
        sample-wise on the main cython loop which assigns each sample to its
        closest center.

    return_inertia : bool, default=True
        Whether to compute and return the inertia.

    Returns
    -------
    labels : ndarray of shape (n_samples,)
        The resulting assignment.

    inertia : float
        Sum of squared distances of samples to their closest cluster center.
        Inertia is only returned if return_inertia is True.
    

## _labels_inertia_threadpool_limit {doc}
Same as _labels_inertia but in a threadpool_limits context.

## _BaseKMeans {doc}
Base class for KMeans and MiniBatchKMeans

## _BaseKMeans._check_params_vs_input#if:X.shape[0] < self.n_clusters {lead}
n_clusters

## _BaseKMeans._tol {lead}
tol

## _BaseKMeans._n_init {lead}
n-init
TODO(1.4): Remove

## _BaseKMeans._warn_mkl_vcomp {doc}
Issue an estimator specific warning when vcomp and mkl are both present

        This method is called by `_check_mkl_vcomp`.
        

## _BaseKMeans._check_mkl_vcomp {doc}
Check when vcomp and mkl are both present

## _BaseKMeans._check_mkl_vcomp#if:sp.issparse(X) {lead}
The BLAS call inside a prange in lloyd_iter_chunked_dense is known to
cause a small memory leak when there are less chunks than the number
of available threads. It only happens when the OpenMP library is
vcomp (microsoft OpenMP) and the BLAS library is MKL. see #18653

## _BaseKMeans._validate_center_shape {doc}
Check if centers is compatible with X and n_clusters.

## _BaseKMeans._init_centroids {doc}
Compute the initial centroids.

        Parameters
        ----------
        X : {ndarray, sparse matrix} of shape (n_samples, n_features)
            The input samples.

        x_squared_norms : ndarray of shape (n_samples,)
            Squared euclidean norm of each data point. Pass it if you have it
            at hands already to avoid it being recomputed here.

        init : {'k-means++', 'random'}, callable or ndarray of shape \
                (n_clusters, n_features)
            Method for initialization.

        random_state : RandomState instance
            Determines random number generation for centroid initialization.
            See :term:`Glossary <random_state>`.

        init_size : int, default=None
            Number of samples to randomly sample for speeding up the
            initialization (sometimes at the expense of accuracy).

        n_centroids : int, default=None
            Number of centroids to initialize.
            If left to 'None' the number of centroids will be equal to
            number of clusters to form (self.n_clusters)

        Returns
        -------
        centers : ndarray of shape (n_clusters, n_features)
        

## _BaseKMeans.fit_predict {doc}
Compute cluster centers and predict cluster index for each sample.

        Convenience method; equivalent to calling fit(X) followed by
        predict(X).

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            New data to transform.

        y : Ignored
            Not used, present here for API consistency by convention.

        sample_weight : array-like of shape (n_samples,), default=None
            The weights for each observation in X. If None, all observations
            are assigned equal weight.

        Returns
        -------
        labels : ndarray of shape (n_samples,)
            Index of the cluster each sample belongs to.
        

## _BaseKMeans.predict {doc}
Predict the closest cluster each sample in X belongs to.

        In the vector quantization literature, `cluster_centers_` is called
        the code book and each value returned by `predict` is the index of
        the closest code in the code book.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            New data to predict.

        sample_weight : array-like of shape (n_samples,), default=None
            The weights for each observation in X. If None, all observations
            are assigned equal weight.

            .. deprecated:: 1.3
               The parameter `sample_weight` is deprecated in version 1.3
               and will be removed in 1.5.

        Returns
        -------
        labels : ndarray of shape (n_samples,)
            Index of the cluster each sample belongs to.
        

## _BaseKMeans.fit_transform {doc}
Compute clustering and transform X to cluster-distance space.

        Equivalent to fit(X).transform(X), but more efficiently implemented.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            New data to transform.

        y : Ignored
            Not used, present here for API consistency by convention.

        sample_weight : array-like of shape (n_samples,), default=None
            The weights for each observation in X. If None, all observations
            are assigned equal weight.

        Returns
        -------
        X_new : ndarray of shape (n_samples, n_clusters)
            X transformed in the new space.
        

## _BaseKMeans.transform {doc}
Transform X to a cluster-distance space.

        In the new space, each dimension is the distance to the cluster
        centers. Note that even if X is sparse, the array returned by
        `transform` will typically be dense.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            New data to transform.

        Returns
        -------
        X_new : ndarray of shape (n_samples, n_clusters)
            X transformed in the new space.
        

## _BaseKMeans._transform {doc}
Guts of transform method; no input validation.

## _BaseKMeans.score {doc}
Opposite of the value of X on the K-means objective.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            New data.

        y : Ignored
            Not used, present here for API consistency by convention.

        sample_weight : array-like of shape (n_samples,), default=None
            The weights for each observation in X. If None, all observations
            are assigned equal weight.

        Returns
        -------
        score : float
            Opposite of the value of X on the K-means objective.
        

## KMeans._warn_mkl_vcomp {doc}
Warn when vcomp and mkl are both present

## KMeans.fit {doc}
Compute k-means clustering.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training instances to cluster. It must be noted that the data
            will be converted to C ordering, which will cause a memory
            copy if the given data is not C-contiguous.
            If a sparse matrix is passed, a copy will be made if it's not in
            CSR format.

        y : Ignored
            Not used, present here for API consistency by convention.

        sample_weight : array-like of shape (n_samples,), default=None
            The weights for each observation in X. If None, all observations
            are assigned equal weight.

            .. versionadded:: 0.20

        Returns
        -------
        self : object
            Fitted estimator.
        

## KMeans.fit#assign:init {lead}
Validate init array

## KMeans.fit#if:not sp.issparse(X)~1 {lead}
subtract of mean of x for more accurate distance computations

## KMeans.fit#if:not sp.issparse(X)~1/assign:X {lead}
The copy was already done above

## KMeans.fit#assign:x_squared_norms {lead}
precompute squared norms of data points

## KMeans.fit#for:i in range(self._n_init)/assign:centers_init {lead}
Initialize centers

## KMeans.fit#for:i in range(self._n_init)/assign:labels, inertia, centers, n_iter_ {lead}
run a k-means once

## KMeans.fit#for:i in range(self._n_init)/if:best_inertia is None or ( inertia < best_inertia and not _is_same_clustering(labels, best_labels, self.n_clusters) ) {lead}
determine if these results are the best so far
we chose a new run if it has a better inertia and the clustering is
different from the best so far (it's possible that the inertia is
slightly better even if the clustering is the same with potentially
permuted labels, due to rounding errors)

## _mini_batch_step {doc}
Incremental update of the centers for the Minibatch K-Means algorithm.

    Parameters
    ----------

    X : {ndarray, sparse matrix} of shape (n_samples, n_features)
        The original data array. If sparse, must be in CSR format.

    x_squared_norms : ndarray of shape (n_samples,)
        Squared euclidean norm of each data point.

    sample_weight : ndarray of shape (n_samples,)
        The weights for each observation in X.

    centers : ndarray of shape (n_clusters, n_features)
        The cluster centers before the current iteration

    centers_new : ndarray of shape (n_clusters, n_features)
        The cluster centers after the current iteration. Modified in-place.

    weight_sums : ndarray of shape (n_clusters,)
        The vector in which we keep track of the numbers of points in a
        cluster. This array is modified in place.

    random_state : RandomState instance
        Determines random number generation for low count centers reassignment.
        See :term:`Glossary <random_state>`.

    random_reassign : boolean, default=False
        If True, centers with very low counts are randomly reassigned
        to observations.

    reassignment_ratio : float, default=0.01
        Control the fraction of the maximum number of counts for a
        center to be reassigned. A higher value means that low count
        centers are more likely to be reassigned, which means that the
        model will take longer to converge, but should converge in a
        better clustering.

    verbose : bool, default=False
        Controls the verbosity.

    n_threads : int, default=1
        The number of OpenMP threads to use for the computation.

    Returns
    -------
    inertia : float
        Sum of squared distances of samples to their closest cluster center.
        The inertia is computed after finding the labels and before updating
        the centers.
    

## _mini_batch_step#assign:labels, inertia {lead}
Perform label assignment to nearest centers
For better efficiency, it's better to run _mini_batch_step in a
threadpool_limit context than using _labels_inertia_threadpool_limit here

## _mini_batch_step#if:sp.issparse(X) {lead}
Update centers according to the labels

## _mini_batch_step#if:random_reassign and reassignment_ratio > 0 {lead}
Reassign clusters that have very low weight

## _mini_batch_step#if:random_reassign and reassignment_ratio > 0/if:to_reassign.sum() > 0.5 * X.shape[0] {lead}
pick at most .5 * batch_size samples as new centers

## _mini_batch_step#if:random_reassign and reassignment_ratio > 0/if:n_reassigns/assign:new_centers {lead}
Pick new clusters amongst observations with uniform probability

## _mini_batch_step#if:random_reassign and reassignment_ratio > 0/assign:weight_sums[to_reassign] {lead}
reset counts of reassigned centers, but don't reset them too small
to avoid instant reassignment. This is a pretty dirty hack as it
also modifies the learning rates.

## MiniBatchKMeans._init_size {lead}
init_size

## MiniBatchKMeans._check_params_vs_input#if:self.reassignment_ratio < 0 {lead}
reassignment_ratio

## MiniBatchKMeans._warn_mkl_vcomp {doc}
Warn when vcomp and mkl are both present

## MiniBatchKMeans._mini_batch_convergence {doc}
Helper function to encapsulate the early stopping logic

## MiniBatchKMeans._mini_batch_convergence#assign:batch_inertia {lead}
Normalize inertia to be able to compare values when
batch_size changes

## MiniBatchKMeans._mini_batch_convergence#assign:step {lead}
count steps starting from 1 for user friendly verbose mode.

## MiniBatchKMeans._mini_batch_convergence#if:step == 1 {lead}
Ignore first iteration because it's inertia from initialization.

## MiniBatchKMeans._mini_batch_convergence#if:self._ewa_inertia is None {lead}
Compute an Exponentially Weighted Average of the inertia to
monitor the convergence while discarding minibatch-local stochastic
variability: https://en.wikipedia.org/wiki/Moving_average

## MiniBatchKMeans._mini_batch_convergence#if:self.verbose {lead}
Log progress to be able to monitor convergence

## MiniBatchKMeans._mini_batch_convergence#if:self._tol > 0.0 and centers_squared_diff <= self._tol {lead}
Early stopping based on absolute tolerance on squared change of
centers position

## MiniBatchKMeans._mini_batch_convergence#if:self._ewa_inertia_min is None or self._ewa_inertia < self._ewa_inertia_min {lead}
Early stopping heuristic due to lack of improvement on smoothed
inertia

## MiniBatchKMeans._random_reassign {doc}
Check if a random reassignment needs to be done.

        Do random reassignments each time 10 * n_clusters samples have been
        processed.

        If there are empty clusters we always want to reassign.
        

## MiniBatchKMeans.fit {doc}
Compute the centroids on X by chunking it into mini-batches.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training instances to cluster. It must be noted that the data
            will be converted to C ordering, which will cause a memory copy
            if the given data is not C-contiguous.
            If a sparse matrix is passed, a copy will be made if it's not in
            CSR format.

        y : Ignored
            Not used, present here for API consistency by convention.

        sample_weight : array-like of shape (n_samples,), default=None
            The weights for each observation in X. If None, all observations
            are assigned equal weight.

            .. versionadded:: 0.20

        Returns
        -------
        self : object
            Fitted estimator.
        

## MiniBatchKMeans.fit#assign:init {lead}
Validate init array

## MiniBatchKMeans.fit#assign:x_squared_norms {lead}
precompute squared norms of data points

## MiniBatchKMeans.fit#assign:validation_indices {lead}
Validation set for the init

## MiniBatchKMeans.fit#assign:best_inertia {lead}
perform several inits with random subsets

## MiniBatchKMeans.fit#for:init_idx in range(self._n_init)/assign:cluster_centers {lead}
Initialize the centers using only a fraction of the data as we
expect n_samples to be very large when using MiniBatchKMeans.

## MiniBatchKMeans.fit#for:init_idx in range(self._n_init)/assign:_, inertia {lead}
Compute inertia on a validation set.

## MiniBatchKMeans._counts {lead}
Initialize counts

## MiniBatchKMeans.fit#assign:self._ewa_inertia {lead}
Attributes to monitor the convergence

## MiniBatchKMeans.fit#assign:self._n_since_last_reassign {lead}
Initialize number of samples seen since last reassignment

## MiniBatchKMeans.fit#with:threadpool_limits(limits=1, user_api="blas")/for:i in range(n_steps) {lead}
Perform the iterative optimization until convergence

## MiniBatchKMeans.fit#with:threadpool_limits(limits=1, user_api="blas")/for:i in range(n_steps)/assign:minibatch_indices {lead}
Sample a minibatch from the full dataset

## MiniBatchKMeans.fit#with:threadpool_limits(limits=1, user_api="blas")/for:i in range(n_steps)/assign:batch_inertia {lead}
Perform the actual update step on the minibatch data

## MiniBatchKMeans.fit#with:threadpool_limits(limits=1, user_api="blas")/for:i in range(n_steps)/if:self._mini_batch_convergence( i, n_steps, n_samples, centers_squared_diff, batch_inertia ) {lead}
Monitor convergence and do early stopping if necessary

## MiniBatchKMeans.partial_fit {doc}
Update k means estimate on a single mini-batch X.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training instances to cluster. It must be noted that the data
            will be converted to C ordering, which will cause a memory copy
            if the given data is not C-contiguous.
            If a sparse matrix is passed, a copy will be made if it's not in
            CSR format.

        y : Ignored
            Not used, present here for API consistency by convention.

        sample_weight : array-like of shape (n_samples,), default=None
            The weights for each observation in X. If None, all observations
            are assigned equal weight.

        Returns
        -------
        self : object
            Return updated estimator.
        

## MiniBatchKMeans.partial_fit#assign:x_squared_norms {lead}
precompute squared norms of data points

## MiniBatchKMeans.partial_fit#if:not has_centers~2/call:self._check_params_vs_input {lead}
this instance has not been fitted yet (fit or partial_fit)

## MiniBatchKMeans.partial_fit#if:not has_centers~2/assign:init {lead}
Validate init array

## MiniBatchKMeans.partial_fit#if:not has_centers~2/assign:self.cluster_centers_ {lead}
initialize the cluster centers

## MiniBatchKMeans.partial_fit#if:not has_centers~2/assign:self._counts {lead}
Initialize counts

## MiniBatchKMeans.partial_fit#if:not has_centers~2/assign:self._n_since_last_reassign {lead}
Initialize number of samples seen since last reassignment
