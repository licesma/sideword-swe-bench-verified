---
style: numpy
---

## <module> {doc}
Mean shift clustering algorithm.

Mean shift clustering aims to discover *blobs* in a smooth density of
samples. It is a centroid based algorithm, which works by updating candidates
for centroids to be the mean of the points within a given region. These
candidates are then filtered in a post-processing stage to eliminate
near-duplicates to form the final set of centroids.

Seeding is performed using a binning technique for scalability.


## <module>#import:numpy {lead}
Authors: Conrad Lee <conradlee@gmail.com>
         Alexandre Gramfort <alexandre.gramfort@inria.fr>
         Gael Varoquaux <gael.varoquaux@normalesup.org>
         Martino Sorbaro <martino.sorbaro@ed.ac.uk>

## estimate_bandwidth {doc}
Estimate the bandwidth to use with the mean-shift algorithm.

    This function takes time at least quadratic in `n_samples`. For large
    datasets, it is wise to subsample by setting `n_samples`. Alternatively,
    the parameter `bandwidth` can be set to a small value without estimating
    it.

    Parameters
    ----------
    X : array-like of shape (n_samples, n_features)
        Input points.

    quantile : float, default=0.3
        Should be between [0, 1]
        0.5 means that the median of all pairwise distances is used.

    n_samples : int, default=None
        The number of samples to use. If not given, all samples are used.

    random_state : int, RandomState instance, default=None
        The generator used to randomly select the samples from input points
        for bandwidth estimation. Use an int to make the randomness
        deterministic.
        See :term:`Glossary <random_state>`.

    n_jobs : int, default=None
        The number of parallel jobs to run for neighbors search.
        ``None`` means 1 unless in a :obj:`joblib.parallel_backend` context.
        ``-1`` means using all processors. See :term:`Glossary <n_jobs>`
        for more details.

    Returns
    -------
    bandwidth : float
        The bandwidth parameter.
    

## estimate_bandwidth#if:n_neighbors < 1 {trail}
cannot fit NearestNeighbors with n_neighbors = 0

## _mean_shift_single_seed {lead}
separate function for each seed's iterative loop

## _mean_shift_single_seed#assign:bandwidth {lead}
For each seed, climb gradient until convergence or max_iter

## _mean_shift_single_seed#assign:stop_thresh {trail}
when mean has converged

## _mean_shift_single_seed#while:True/assign:i_nbrs {lead}
Find mean of points within bandwidth

## _mean_shift_single_seed#while:True/if:len(points_within) == 0/break {trail}
Depending on seeding strategy this condition may occur

## _mean_shift_single_seed#while:True/assign:my_old_mean {trail}
save the old mean

## _mean_shift_single_seed#while:True/if:np.linalg.norm(my_mean - my_old_mean) < stop_thresh or completed_iterations == max_iter {lead}
If converged or at max_iter, adds the cluster

## mean_shift {doc}
Perform mean shift clustering of data using a flat kernel.

    Read more in the :ref:`User Guide <mean_shift>`.

    Parameters
    ----------

    X : array-like of shape (n_samples, n_features)
        Input data.

    bandwidth : float, default=None
        Kernel bandwidth.

        If bandwidth is not given, it is determined using a heuristic based on
        the median of all pairwise distances. This will take quadratic time in
        the number of samples. The sklearn.cluster.estimate_bandwidth function
        can be used to do this more efficiently.

    seeds : array-like of shape (n_seeds, n_features) or None
        Point used as initial kernel locations. If None and bin_seeding=False,
        each data point is used as a seed. If None and bin_seeding=True,
        see bin_seeding.

    bin_seeding : bool, default=False
        If true, initial kernel locations are not locations of all
        points, but rather the location of the discretized version of
        points, where points are binned onto a grid whose coarseness
        corresponds to the bandwidth. Setting this option to True will speed
        up the algorithm because fewer seeds will be initialized.
        Ignored if seeds argument is not None.

    min_bin_freq : int, default=1
       To speed up the algorithm, accept only those bins with at least
       min_bin_freq points as seeds.

    cluster_all : bool, default=True
        If true, then all points are clustered, even those orphans that are
        not within any kernel. Orphans are assigned to the nearest kernel.
        If false, then orphans are given cluster label -1.

    max_iter : int, default=300
        Maximum number of iterations, per seed point before the clustering
        operation terminates (for that seed point), if has not converged yet.

    n_jobs : int, default=None
        The number of jobs to use for the computation. The following tasks benefit
        from the parallelization:

        - The search of nearest neighbors for bandwidth estimation and label
          assignments. See the details in the docstring of the
          ``NearestNeighbors`` class.
        - Hill-climbing optimization for all seeds.

        See :term:`Glossary <n_jobs>` for more details.

        ``None`` means 1 unless in a :obj:`joblib.parallel_backend` context.
        ``-1`` means using all processors. See :term:`Glossary <n_jobs>`
        for more details.

        .. versionadded:: 0.17
           Parallel Execution using *n_jobs*.

    Returns
    -------

    cluster_centers : ndarray of shape (n_clusters, n_features)
        Coordinates of cluster centers.

    labels : ndarray of shape (n_samples,)
        Cluster labels for each point.

    Notes
    -----
    For an example, see :ref:`examples/cluster/plot_mean_shift.py
    <sphx_glr_auto_examples_cluster_plot_mean_shift.py>`.
    

## get_bin_seeds {doc}
Find seeds for mean_shift.

    Finds seeds by first binning data onto a grid whose lines are
    spaced bin_size apart, and then choosing those bins with at least
    min_bin_freq points.

    Parameters
    ----------

    X : array-like of shape (n_samples, n_features)
        Input points, the same points that will be used in mean_shift.

    bin_size : float
        Controls the coarseness of the binning. Smaller values lead
        to more seeding (which is computationally more expensive). If you're
        not sure how to set this, set it to the value of the bandwidth used
        in clustering.mean_shift.

    min_bin_freq : int, default=1
        Only bins with at least min_bin_freq will be selected as seeds.
        Raising this value decreases the number of seeds found, which
        makes mean_shift computationally cheaper.

    Returns
    -------
    bin_seeds : array-like of shape (n_samples, n_features)
        Points used as initial kernel positions in clustering.mean_shift.
    

## get_bin_seeds#assign:bin_sizes {lead}
Bin points

## get_bin_seeds#assign:bin_seeds~1 {lead}
Select only those bins as seeds which have enough members

## MeanShift.fit {doc}
Perform clustering.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Samples to cluster.

        y : Ignored
            Not used, present for API consistency by convention.

        Returns
        -------
        self : object
               Fitted instance.
        

## MeanShift.fit#assign:nbrs~1 {lead}
We use n_jobs=1 because this will be used in nested calls under
parallel calls to _mean_shift_single_seed so there is no need for
for further parallelism.

## MeanShift.fit#assign:all_res {lead}
execute iterations on all seeds in parallel

## MeanShift.fit#for:i in range(len(seeds)) {lead}
copy results in a dictionary

## MeanShift.fit#for:i in range(len(seeds))/if:all_res[i][1] {trail}
i.e. len(points_within) > 0

## MeanShift.fit#if:not center_intensity_dict/raise:ValueError {lead}
nothing near seeds

## MeanShift.fit#assign:sorted_by_intensity {lead}
POST PROCESSING: remove near duplicate points
If the distance between two kernels is less than the bandwidth,
then we have to remove one because it is a duplicate. Remove the
one with fewer points.

## MeanShift.fit#for:i, center in enumerate(sorted_centers)/if:unique[i]/assign:unique[i] {trail}
leave the current point as unique

## MeanShift.fit#assign:nbrs~3 {lead}
ASSIGN LABELS: a point belongs to the cluster that it is closest to

## MeanShift.predict {doc}
Predict the closest cluster each sample in X belongs to.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            New data to predict.

        Returns
        -------
        labels : ndarray of shape (n_samples,)
            Index of the cluster each sample belongs to.
        
