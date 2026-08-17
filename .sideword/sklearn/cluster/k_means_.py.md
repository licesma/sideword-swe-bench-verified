---
style: numpy
---

## <module> {doc}
K-means clustering

## <module>#import:warnings {lead}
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

## _k_init {lead}
\##############################################################################
Initialization heuristic

## _k_init {doc}
Init n_clusters seeds according to k-means++

    Parameters
    ----------
    X : array or sparse matrix, shape (n_samples, n_features)
        The data to pick seeds for. To avoid memory copy, the input data
        should be double precision (dtype=np.float64).

    n_clusters : integer
        The number of seeds to choose

    x_squared_norms : array, shape (n_samples,)
        Squared Euclidean norm of each data point.

    random_state : int, RandomState instance
        The generator used to initialize the centers. Use an int to make the
        randomness deterministic.
        See :term:`Glossary <random_state>`.

    n_local_trials : integer, optional
        The number of seeding trials for each center (except the first),
        of which the one reducing inertia the most is greedily chosen.
        Set to None to make the number of trials depend logarithmically
        on the number of seeds (2+log(k)); this is the default.

    Notes
    -----
    Selects initial cluster centers for k-mean clustering in a smart way
    to speed up convergence. see: Arthur, D. and Vassilvitskii, S.
    "k-means++: the advantages of careful seeding". ACM-SIAM symposium
    on Discrete algorithms. 2007

    Version ported from http://www.stanford.edu/~darthur/kMeansppTest.zip,
    which is the implementation used in the aforementioned paper.
    

## _k_init#if:n_local_trials is None {lead}
Set the number of local seeding trials if none is given

## _k_init#if:n_local_trials is None/assign:n_local_trials {lead}
This is what Arthur/Vassilvitskii tried, but did not report
specific results for other than mentioning in the conclusion
that it helped.

## _k_init#assign:center_id {lead}
Pick first center randomly

## _k_init#assign:closest_dist_sq {lead}
Initialize list of closest distances and calculate current potential

## _k_init#for:c in range(1, n_clusters) {lead}
Pick the remaining n_clusters-1 points

## _k_init#for:c in range(1, n_clusters)/assign:rand_vals {lead}
Choose center candidates by sampling with probability proportional
to the squared distance to the closest existing center

## _k_init#for:c in range(1, n_clusters)/call:np.clip {lead}
XXX: numerical imprecision can result in a candidate_id out of range

## _k_init#for:c in range(1, n_clusters)/assign:distance_to_candidates {lead}
Compute distances to center candidates

## _k_init#for:c in range(1, n_clusters)/call:np.minimum {lead}
update closest distances squared and potential for each candidate

## _k_init#for:c in range(1, n_clusters)/assign:best_candidate~1 {lead}
Decide which candidate is the best

## _k_init#for:c in range(1, n_clusters)/if:sp.issparse(X) {lead}
Permanently add best center candidate found in local tries

## _validate_center_shape {lead}
\##############################################################################
K-means batch estimation by EM (expectation maximization)

## _validate_center_shape {doc}
Check if centers is compatible with X and n_centers

## _tolerance {doc}
Return a tolerance which is independent of the dataset

## _check_normalize_sample_weight {doc}
Set sample_weight if None, and check for correct dtype

## _check_normalize_sample_weight#if:not sample_weight_was_none/assign:n_samples {lead}
normalize the weights to sum up to n_samples
an array of 1 (i.e. samples_weight is None) is already normalized

## k_means {doc}
K-means clustering algorithm.

    Read more in the :ref:`User Guide <k_means>`.

    Parameters
    ----------
    X : array-like or sparse matrix, shape (n_samples, n_features)
        The observations to cluster. It must be noted that the data
        will be converted to C ordering, which will cause a memory copy
        if the given data is not C-contiguous.

    n_clusters : int
        The number of clusters to form as well as the number of
        centroids to generate.

    sample_weight : array-like, shape (n_samples,), optional
        The weights for each observation in X. If None, all observations
        are assigned equal weight (default: None)

    init : {'k-means++', 'random', or ndarray, or a callable}, optional
        Method for initialization, default to 'k-means++':

        'k-means++' : selects initial cluster centers for k-mean
        clustering in a smart way to speed up convergence. See section
        Notes in k_init for more details.

        'random': choose k observations (rows) at random from data for
        the initial centroids.

        If an ndarray is passed, it should be of shape (n_clusters, n_features)
        and gives the initial centers.

        If a callable is passed, it should take arguments X, k and
        and a random state and return an initialization.

    precompute_distances : {'auto', True, False}
        Precompute distances (faster but takes more memory).

        'auto' : do not precompute distances if n_samples * n_clusters > 12
        million. This corresponds to about 100MB overhead per job using
        double precision.

        True : always precompute distances

        False : never precompute distances

    n_init : int, optional, default: 10
        Number of time the k-means algorithm will be run with different
        centroid seeds. The final results will be the best output of
        n_init consecutive runs in terms of inertia.

    max_iter : int, optional, default 300
        Maximum number of iterations of the k-means algorithm to run.

    verbose : boolean, optional
        Verbosity mode.

    tol : float, optional
        The relative increment in the results before declaring convergence.

    random_state : int, RandomState instance or None (default)
        Determines random number generation for centroid initialization. Use
        an int to make the randomness deterministic.
        See :term:`Glossary <random_state>`.

    copy_x : boolean, optional
        When pre-computing distances it is more numerically accurate to center
        the data first.  If copy_x is True (default), then the original data is
        not modified, ensuring X is C-contiguous.  If False, the original data
        is modified, and put back before the function returns, but small
        numerical differences may be introduced by subtracting and then adding
        the data mean, in this case it will also not ensure that data is
        C-contiguous which may cause a significant slowdown.

    n_jobs : int or None, optional (default=None)
        The number of jobs to use for the computation. This works by computing
        each of the n_init runs in parallel.

        ``None`` means 1 unless in a :obj:`joblib.parallel_backend` context.
        ``-1`` means using all processors. See :term:`Glossary <n_jobs>`
        for more details.

    algorithm : "auto", "full" or "elkan", default="auto"
        K-means algorithm to use. The classical EM-style algorithm is "full".
        The "elkan" variation is more efficient by using the triangle
        inequality, but currently doesn't support sparse data. "auto" chooses
        "elkan" for dense data and "full" for sparse data.

    return_n_iter : bool, optional
        Whether or not to return the number of iterations.

    Returns
    -------
    centroid : float ndarray with shape (k, n_features)
        Centroids found at the last iteration of k-means.

    label : integer ndarray with shape (n_samples,)
        label[i] is the code or index of the centroid the
        i'th observation is closest to.

    inertia : float
        The final value of the inertia criterion (sum of squared distances to
        the closest centroid for all observations in the training set).

    best_n_iter : int
        Number of iterations corresponding to the best results.
        Returned only if `return_n_iter` is set to True.

    

## _kmeans_single_elkan#assign:centers~1 {lead}
init

## _kmeans_single_lloyd {doc}
A single run of k-means, assumes preparation completed prior.

    Parameters
    ----------
    X : array-like of floats, shape (n_samples, n_features)
        The observations to cluster.

    n_clusters : int
        The number of clusters to form as well as the number of
        centroids to generate.

    sample_weight : array-like, shape (n_samples,)
        The weights for each observation in X.

    max_iter : int, optional, default 300
        Maximum number of iterations of the k-means algorithm to run.

    init : {'k-means++', 'random', or ndarray, or a callable}, optional
        Method for initialization, default to 'k-means++':

        'k-means++' : selects initial cluster centers for k-mean
        clustering in a smart way to speed up convergence. See section
        Notes in k_init for more details.

        'random': choose k observations (rows) at random from data for
        the initial centroids.

        If an ndarray is passed, it should be of shape (k, p) and gives
        the initial centers.

        If a callable is passed, it should take arguments X, k and
        and a random state and return an initialization.

    tol : float, optional
        The relative increment in the results before declaring convergence.

    verbose : boolean, optional
        Verbosity mode

    x_squared_norms : array
        Precomputed x_squared_norms.

    precompute_distances : boolean, default: True
        Precompute distances (faster but takes more memory).

    random_state : int, RandomState instance or None (default)
        Determines random number generation for centroid initialization. Use
        an int to make the randomness deterministic.
        See :term:`Glossary <random_state>`.

    Returns
    -------
    centroid : float ndarray with shape (k, n_features)
        Centroids found at the last iteration of k-means.

    label : integer ndarray with shape (n_samples,)
        label[i] is the code or index of the centroid the
        i'th observation is closest to.

    inertia : float
        The final value of the inertia criterion (sum of squared distances to
        the closest centroid for all observations in the training set).

    n_iter : int
        Number of iterations run.
    

## _kmeans_single_lloyd#assign:centers {lead}
init

## _kmeans_single_lloyd#assign:distances {lead}
Allocate memory to store the distances for each sample to its
closer center for reallocation in case of ties

## _kmeans_single_lloyd#for:i in range(max_iter) {lead}
iterations

## _kmeans_single_lloyd#for:i in range(max_iter)/assign:labels, inertia {lead}
labels assignment is also called the E-step of EM

## _kmeans_single_lloyd#for:i in range(max_iter)/if:sp.issparse(X) {lead}
computation of the means is also called the M-step of EM

## _kmeans_single_lloyd#if:center_shift_total > 0/assign:best_labels, best_inertia {lead}
rerun E-step in case of non-convergence so that predicted labels
match cluster centers

## _labels_inertia_precompute_dense {doc}
Compute labels and inertia using a full distance matrix.

    This will overwrite the 'distances' array in-place.

    Parameters
    ----------
    X : numpy array, shape (n_sample, n_features)
        Input data.

    sample_weight : array-like, shape (n_samples,)
        The weights for each observation in X.

    x_squared_norms : numpy array, shape (n_samples,)
        Precomputed squared norms of X.

    centers : numpy array, shape (n_clusters, n_features)
        Cluster centers which data is assigned to.

    distances : numpy array, shape (n_samples,)
        Pre-allocated array in which distances are stored.

    Returns
    -------
    labels : numpy array, dtype=np.int, shape (n_samples,)
        Indices of clusters that samples are assigned to.

    inertia : float
        Sum of squared distances of samples to their closest cluster center.

    

## _labels_inertia_precompute_dense#assign:labels, mindist {lead}
Breakup nearest neighbor distance computation into batches to prevent
memory blowup in the case of a large number of samples and clusters.
TODO: Once PR #7383 is merged use check_inputs=False in metric_kwargs.

## _labels_inertia_precompute_dense#assign:labels {lead}
cython k-means code assumes int32 inputs

## _labels_inertia_precompute_dense#if:n_samples == distances.shape[0]/assign:distances[:] {lead}
distances will be changed in-place

## _labels_inertia {doc}
E step of the K-means EM algorithm.

    Compute the labels and the inertia of the given samples and centers.
    This will compute the distances in-place.

    Parameters
    ----------
    X : float64 array-like or CSR sparse matrix, shape (n_samples, n_features)
        The input samples to assign to the labels.

    sample_weight : array-like, shape (n_samples,)
        The weights for each observation in X.

    x_squared_norms : array, shape (n_samples,)
        Precomputed squared euclidean norm of each data point, to speed up
        computations.

    centers : float array, shape (k, n_features)
        The cluster centers.

    precompute_distances : boolean, default: True
        Precompute distances (faster but takes more memory).

    distances : float array, shape (n_samples,)
        Pre-allocated array to be filled in with each sample's distance
        to the closest center.

    Returns
    -------
    labels : int array of shape(n)
        The resulting assignment

    inertia : float
        Sum of squared distances of samples to their closest cluster center.
    

## _labels_inertia#assign:labels {lead}
set the default value of centers to -1 to be able to detect any anomaly
easily

## _labels_inertia#if:sp.issparse(X) {lead}
distances will be changed in-place

## _init_centroids {doc}
Compute the initial centroids

    Parameters
    ----------

    X : array, shape (n_samples, n_features)

    k : int
        number of centroids

    init : {'k-means++', 'random' or ndarray or callable} optional
        Method for initialization

    random_state : int, RandomState instance or None (default)
        Determines random number generation for centroid initialization. Use
        an int to make the randomness deterministic.
        See :term:`Glossary <random_state>`.

    x_squared_norms : array, shape (n_samples,), optional
        Squared euclidean norm of each data point. Pass it if you have it at
        hands already to avoid it being recomputed here. Default: None

    init_size : int, optional
        Number of samples to randomly sample for speeding up the
        initialization (sometimes at the expense of accuracy): the
        only algorithm is initialized by running a batch KMeans on a
        random subset of the data. This needs to be larger than k.

    Returns
    -------
    centers : array, shape(k, n_features)
    

## _init_centroids#if:isinstance(init, str) and init == 'k-means++'/elif:hasattr(init, '__array__')/assign:centers {lead}
ensure that the centers have the same dtype as X
this is a requirement of fused types of cython

## KMeans.fit {doc}
Compute k-means clustering.

        Parameters
        ----------
        X : array-like or sparse matrix, shape=(n_samples, n_features)
            Training instances to cluster. It must be noted that the data
            will be converted to C ordering, which will cause a memory
            copy if the given data is not C-contiguous.

        y : Ignored
            not used, present here for API consistency by convention.

        sample_weight : array-like, shape (n_samples,), optional
            The weights for each observation in X. If None, all observations
            are assigned equal weight (default: None)

        

## KMeans.fit#assign:order {lead}
avoid forcing order when copy_x=False

## KMeans.fit#if:_num_samples(X) < self.n_clusters {lead}
verify that the number of samples given is larger than k

## KMeans.fit#assign:precompute_distances {lead}
If the distances are precomputed every job will create a matrix of
shape (n_clusters, n_samples). To stop KMeans from eating up memory
we only activate this if the created matrix is guaranteed to be
under 100MB. 12 million entries consume a little under 100MB if they
are of type double.

## KMeans.fit#assign:init {lead}
Validate init array

## KMeans.fit#if:not sp.issparse(X)~1 {lead}
subtract of mean of x for more accurate distance computations

## KMeans.fit#if:not sp.issparse(X)~1/assign:X {lead}
The copy was already done above

## KMeans.fit#assign:x_squared_norms {lead}
precompute squared norms of data points

## KMeans.fit#if:self.n_clusters == 1/assign:algorithm {lead}
elkan doesn't make sense for a single cluster, full will produce
the right result.

## KMeans.fit#if:effective_n_jobs(self.n_jobs) == 1/for:seed in seeds {lead}
For a single thread, less memory is needed if we just store one
set of the best results (as opposed to one set per run per
thread).

## KMeans.fit#if:effective_n_jobs(self.n_jobs) == 1/for:seed in seeds/assign:labels, inertia, centers, n_iter_ {lead}
run a k-means once

## KMeans.fit#if:effective_n_jobs(self.n_jobs) == 1/for:seed in seeds/if:best_inertia is None or inertia < best_inertia {lead}
determine if these results are the best so far

## KMeans.fit#if:effective_n_jobs(self.n_jobs) == 1/else/assign:results {lead}
parallelisation of k-means runs

## KMeans.fit#if:effective_n_jobs(self.n_jobs) == 1/else/assign:results/arg:delayed(kmeans_single)( X, sample_weight, self.n_clusters, max_iter=self.max_iter, init=init, verbose=self.verbose, tol=tol, precompute_distances=precompute_distances, x_squared_norms=x_squared_norms, random_state=seed ) for seed in seeds {lead}
Change seed to ensure variety

## KMeans.fit#if:effective_n_jobs(self.n_jobs) == 1/else/assign:labels, inertia, centers, n_iters {lead}
Get results with the lowest inertia

## KMeans.fit_predict {doc}
Compute cluster centers and predict cluster index for each sample.

        Convenience method; equivalent to calling fit(X) followed by
        predict(X).

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape = [n_samples, n_features]
            New data to transform.

        y : Ignored
            not used, present here for API consistency by convention.

        sample_weight : array-like, shape (n_samples,), optional
            The weights for each observation in X. If None, all observations
            are assigned equal weight (default: None)

        Returns
        -------
        labels : array, shape [n_samples,]
            Index of the cluster each sample belongs to.
        

## KMeans.fit_transform {doc}
Compute clustering and transform X to cluster-distance space.

        Equivalent to fit(X).transform(X), but more efficiently implemented.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape = [n_samples, n_features]
            New data to transform.

        y : Ignored
            not used, present here for API consistency by convention.

        sample_weight : array-like, shape (n_samples,), optional
            The weights for each observation in X. If None, all observations
            are assigned equal weight (default: None)

        Returns
        -------
        X_new : array, shape [n_samples, k]
            X transformed in the new space.
        

## KMeans.fit_transform#return {lead}
Currently, this just skips a copy of the data if it is not in
np.array or CSR format already.
XXX This skips _check_test_data, which may change the dtype;
we should refactor the input validation.

## KMeans.transform {doc}
Transform X to a cluster-distance space.

        In the new space, each dimension is the distance to the cluster
        centers.  Note that even if X is sparse, the array returned by
        `transform` will typically be dense.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape = [n_samples, n_features]
            New data to transform.

        Returns
        -------
        X_new : array, shape [n_samples, k]
            X transformed in the new space.
        

## KMeans._transform {doc}
guts of transform method; no input validation

## KMeans.predict {doc}
Predict the closest cluster each sample in X belongs to.

        In the vector quantization literature, `cluster_centers_` is called
        the code book and each value returned by `predict` is the index of
        the closest code in the code book.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape = [n_samples, n_features]
            New data to predict.

        sample_weight : array-like, shape (n_samples,), optional
            The weights for each observation in X. If None, all observations
            are assigned equal weight (default: None)

        Returns
        -------
        labels : array, shape [n_samples,]
            Index of the cluster each sample belongs to.
        

## KMeans.score {doc}
Opposite of the value of X on the K-means objective.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape = [n_samples, n_features]
            New data.

        y : Ignored
            not used, present here for API consistency by convention.

        sample_weight : array-like, shape (n_samples,), optional
            The weights for each observation in X. If None, all observations
            are assigned equal weight (default: None)

        Returns
        -------
        score : float
            Opposite of the value of X on the K-means objective.
        

## _mini_batch_step {doc}
Incremental update of the centers for the Minibatch K-Means algorithm.

    Parameters
    ----------

    X : array, shape (n_samples, n_features)
        The original data array.

    sample_weight : array-like, shape (n_samples,)
        The weights for each observation in X.

    x_squared_norms : array, shape (n_samples,)
        Squared euclidean norm of each data point.

    centers : array, shape (k, n_features)
        The cluster centers. This array is MODIFIED IN PLACE

    counts : array, shape (k,)
         The vector in which we keep track of the numbers of elements in a
         cluster. This array is MODIFIED IN PLACE

    distances : array, dtype float, shape (n_samples), optional
        If not None, should be a pre-allocated array that will be used to store
        the distances of each sample to its closest center.
        May not be None when random_reassign is True.

    random_state : int, RandomState instance or None (default)
        Determines random number generation for centroid initialization and to
        pick new clusters amongst observations with uniform probability. Use
        an int to make the randomness deterministic.
        See :term:`Glossary <random_state>`.

    random_reassign : boolean, optional
        If True, centers with very low counts are randomly reassigned
        to observations.

    reassignment_ratio : float, optional
        Control the fraction of the maximum number of counts for a
        center to be reassigned. A higher value means that low count
        centers are more likely to be reassigned, which means that the
        model will take longer to converge, but should converge in a
        better clustering.

    verbose : bool, optional, default False
        Controls the verbosity.

    compute_squared_diff : bool
        If set to False, the squared diff computation is skipped.

    old_center_buffer : int
        Copy of old centers for monitoring convergence.

    Returns
    -------
    inertia : float
        Sum of squared distances of samples to their closest cluster center.

    squared_diff : numpy array, shape (n_clusters,)
        Squared distances between previous and updated cluster centers.

    

## _mini_batch_step#assign:nearest_center, inertia {lead}
Perform label assignment to nearest centers

## _mini_batch_step#if:random_reassign and reassignment_ratio > 0/assign:to_reassign {lead}
Reassign clusters that have very low weight

## _mini_batch_step#if:random_reassign and reassignment_ratio > 0/if:to_reassign.sum() > .5 * X.shape[0] {lead}
pick at most .5 * batch_size samples as new centers

## _mini_batch_step#if:random_reassign and reassignment_ratio > 0/if:n_reassigns/assign:new_centers {lead}
Pick new clusters amongst observations with uniform probability

## _mini_batch_step#if:random_reassign and reassignment_ratio > 0/assign:weight_sums[to_reassign] {lead}
reset counts of reassigned centers, but don't reset them too small
to avoid instant reassignment. This is a pretty dirty hack as it
also modifies the learning rates.

## _mini_batch_step#if:sp.issparse(X) {lead}
implementation for the sparse CSR representation completely written in
cython

## _mini_batch_step#assign:k {lead}
dense variant in mostly numpy (not as memory efficient though)

## _mini_batch_step#for:center_idx in range(k)/assign:center_mask {lead}
find points from minibatch that are assigned to this center

## _mini_batch_step#for:center_idx in range(k)/if:wsum > 0/assign:centers[center_idx]~1 {lead}
inplace remove previous count scaling

## _mini_batch_step#for:center_idx in range(k)/if:wsum > 0/assign:centers[center_idx]~2 {lead}
inplace sum with new points members of this cluster

## _mini_batch_step#for:center_idx in range(k)/if:wsum > 0/assign:weight_sums[center_idx] {lead}
update the count statistics for this center

## _mini_batch_step#for:center_idx in range(k)/if:wsum > 0/assign:centers[center_idx]~3 {lead}
inplace rescale to compute mean of all points (old and new)
Note: numpy >= 1.10 does not support '/=' for the following
expression for a mixture of int and float (see numpy issue #6464)

## _mini_batch_step#for:center_idx in range(k)/if:wsum > 0/if:compute_squared_diff~2 {lead}
update the squared diff if necessary

## _mini_batch_convergence {doc}
Helper function to encapsulate the early stopping logic

## _mini_batch_convergence#assign:batch_inertia {lead}
Normalize inertia to be able to compare values when
batch_size changes

## _mini_batch_convergence#assign:ewa_diff {lead}
Compute an Exponentially Weighted Average of the squared
diff to monitor the convergence while discarding
minibatch-local stochastic variability:
https://en.wikipedia.org/wiki/Moving_average

## _mini_batch_convergence#if:verbose {lead}
Log progress to be able to monitor convergence

## _mini_batch_convergence#if:tol > 0.0 and ewa_diff <= tol {lead}
Early stopping based on absolute tolerance on squared change of
centers position (using EWA smoothing)

## _mini_batch_convergence#assign:ewa_inertia_min {lead}
Early stopping heuristic due to lack of improvement on smoothed inertia

## _mini_batch_convergence#assign:context['ewa_diff'] {lead}
update the convergence context to maintain state across successive calls:

## MiniBatchKMeans.fit {doc}
Compute the centroids on X by chunking it into mini-batches.

        Parameters
        ----------
        X : array-like or sparse matrix, shape=(n_samples, n_features)
            Training instances to cluster. It must be noted that the data
            will be converted to C ordering, which will cause a memory copy
            if the given data is not C-contiguous.

        y : Ignored
            not used, present here for API consistency by convention.

        sample_weight : array-like, shape (n_samples,), optional
            The weights for each observation in X. If None, all observations
            are assigned equal weight (default: None)

        

## MiniBatchKMeans.fit#if:self.tol > 0.0/assign:old_center_buffer {lead}
using tol-based early stopping needs the allocation of a
dedicated before which can be expensive for high dim data:
hence we allocate it outside of the main loop

## MiniBatchKMeans.fit#if:self.tol > 0.0/else/assign:old_center_buffer {lead}
no need for the center buffer if tol-based early stopping is
disabled

## MiniBatchKMeans.fit#assign:best_inertia {lead}
perform several inits with random sub-sets

## MiniBatchKMeans.fit#for:init_idx in range(n_init)/assign:cluster_centers {lead~1}
TODO: once the `k_means` function works with sparse input we
should refactor the following init to use it instead.

## MiniBatchKMeans.fit#for:init_idx in range(n_init)/assign:cluster_centers {lead~2}
Initialize the centers using only a fraction of the data as we
expect n_samples to be very large when using MiniBatchKMeans

## MiniBatchKMeans.fit#for:init_idx in range(n_init)/call:_mini_batch_step {lead}
Compute the label assignment on the init dataset

## MiniBatchKMeans.fit#for:init_idx in range(n_init)/assign:_, inertia {lead}
Keep only the best cluster centers across independent inits on
the common validation set

## MiniBatchKMeans.fit#assign:convergence_context {lead}
Empty context to be used inplace by the convergence check routine

## MiniBatchKMeans.fit#for:iteration_idx in range(n_iter) {lead}
Perform the iterative optimization until the final convergence
criterion

## MiniBatchKMeans.fit#for:iteration_idx in range(n_iter)/assign:minibatch_indices {lead}
Sample a minibatch from the full dataset

## MiniBatchKMeans.fit#for:iteration_idx in range(n_iter)/assign:batch_inertia, centers_squared_diff {lead}
Perform the actual update step on the minibatch data

## MiniBatchKMeans.fit#for:iteration_idx in range(n_iter)/assign:batch_inertia, centers_squared_diff/arg:random_reassign {lead}
Here we randomly choose whether to perform
random reassignment: the choice is done as a function
of the iteration index, and the minimum number of
counts, in order to force this reassignment to happen
every once in a while

## MiniBatchKMeans.fit#for:iteration_idx in range(n_iter)/if:_mini_batch_convergence( self, iteration_idx, n_iter, tol, n_samples, centers_squared_diff, batch_inertia, convergence_context, verbose=self.verbose) {lead}
Monitor convergence and do early stopping if necessary

## MiniBatchKMeans._labels_inertia_minibatch {doc}
Compute labels and inertia using mini batches.

        This is slightly slower than doing everything at once but preventes
        memory errors / segfaults.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            Input data.

        sample_weight : array-like, shape (n_samples,)
            The weights for each observation in X.

        Returns
        -------
        labels : array, shape (n_samples,)
            Cluster labels for each point.

        inertia : float
            Sum of squared distances of points to nearest cluster.
        

## MiniBatchKMeans.partial_fit {doc}
Update k means estimate on a single mini-batch X.

        Parameters
        ----------
        X : array-like, shape = [n_samples, n_features]
            Coordinates of the data points to cluster. It must be noted that
            X will be copied if it is not C-contiguous.

        y : Ignored
            not used, present here for API consistency by convention.

        sample_weight : array-like, shape (n_samples,), optional
            The weights for each observation in X. If None, all observations
            are assigned equal weight (default: None)

        

## MiniBatchKMeans.partial_fit#if:not hasattr(self, 'counts_') or not hasattr(self, 'cluster_centers_')/assign:self.cluster_centers_ {lead}
this is the first call partial_fit on this object:
initialize the cluster centers

## MiniBatchKMeans.partial_fit#if:not hasattr(self, 'counts_') or not hasattr(self, 'cluster_centers_')/else/assign:random_reassign {lead}
The lower the minimum count is, the more we do random
reassignment, however, we don't want to do random
reassignment too often, to allow for building up counts

## MiniBatchKMeans.predict {doc}
Predict the closest cluster each sample in X belongs to.

        In the vector quantization literature, `cluster_centers_` is called
        the code book and each value returned by `predict` is the index of
        the closest code in the code book.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape = [n_samples, n_features]
            New data to predict.

        sample_weight : array-like, shape (n_samples,), optional
            The weights for each observation in X. If None, all observations
            are assigned equal weight (default: None)

        Returns
        -------
        labels : array, shape [n_samples,]
            Index of the cluster each sample belongs to.
        
