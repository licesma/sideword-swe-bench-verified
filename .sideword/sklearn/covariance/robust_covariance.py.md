---
style: numpy
---

## <module> {doc}

Robust location and covariance estimators.

Here are implemented estimators that are resistant to outliers.



## <module>#import:warnings {lead}
Author: Virgile Fritsch <virgile.fritsch@inria.fr>

License: BSD 3 clause

## c_step {lead}
Minimum Covariance Determinant
  Implementing of an algorithm by Rousseeuw & Van Driessen described in
  (A Fast Algorithm for the Minimum Covariance Determinant Estimator,
  1999, American Statistical Association and the American Society
  for Quality, TECHNOMETRICS)
XXX Is this really a public function? It's not listed in the docs or
exported by sklearn.covariance. Deprecate?

## c_step {doc}
C_step procedure described in [Rouseeuw1984]_ aiming at computing MCD.

    Parameters
    ----------
    X : array-like, shape (n_samples, n_features)
        Data set in which we look for the n_support observations whose
        scatter matrix has minimum determinant.

    n_support : int, > n_samples / 2
        Number of observations to compute the robust estimates of location
        and covariance from.

    remaining_iterations : int, optional
        Number of iterations to perform.
        According to [Rouseeuw1999]_, two iterations are sufficient to get
        close to the minimum, and we never need more than 30 to reach
        convergence.

    initial_estimates : 2-tuple, optional
        Initial estimates of location and shape from which to run the c_step
        procedure:
        - initial_estimates[0]: an initial location estimate
        - initial_estimates[1]: an initial covariance estimate

    verbose : boolean, optional
        Verbose mode.

    random_state : int, RandomState instance or None, optional (default=None)
        If int, random_state is the seed used by the random number generator;
        If RandomState instance, random_state is the random number generator;
        If None, the random number generator is the RandomState instance used
        by `np.random`.

    cov_computation_method : callable, default empirical_covariance
        The function which will be used to compute the covariance.
        Must return shape (n_features, n_features)

    Returns
    -------
    location : array-like, shape (n_features,)
        Robust location estimates.

    covariance : array-like, shape (n_features, n_features)
        Robust covariance estimates.

    support : array-like, shape (n_samples,)
        A mask for the `n_support` observations whose scatter matrix has
        minimum determinant.

    References
    ----------
    .. [Rouseeuw1999] A Fast Algorithm for the Minimum Covariance Determinant
        Estimator, 1999, American Statistical Association and the American
        Society for Quality, TECHNOMETRICS

    

## _c_step#assign:support {lead}
Initialisation

## _c_step#if:initial_estimates is None/assign:support[random_state.permutation(n_samples)[:n_support]] {lead}
compute initial robust estimates from a random subset

## _c_step#if:initial_estimates is None/else/assign:location {lead}
get initial robust estimates from the function parameters

## _c_step#if:initial_estimates is None/else/assign:precision {lead}
run a special iteration for that case (to get an initial support)

## _c_step#if:initial_estimates is None/else/assign:support[np.argsort(dist)[:n_support]] {lead}
compute new estimates

## _c_step#assign:det {lead}
Iterative procedure for Minimum Covariance Determinant computation

## _c_step#if:np.isinf(det)~1 {lead}
If the data already has singular covariance, calculate the precision,
as the loop below will not be entered.

## _c_step#while:det < previous_det and remaining_iterations > 0 and not np.isinf(det)/assign:previous_location {lead}
save old estimates values

## _c_step#while:det < previous_det and remaining_iterations > 0 and not np.isinf(det)/assign:precision {lead}
compute a new support from the full data set mahalanobis distances

## _c_step#while:det < previous_det and remaining_iterations > 0 and not np.isinf(det)/assign:support {lead}
compute new estimates

## _c_step#while:det < previous_det and remaining_iterations > 0 and not np.isinf(det)/assign:remaining_iterations {lead}
update remaining iterations for early stopping

## _c_step#if:np.isinf(det)~2 {lead}
Check if best fit already found (det => 0, logdet => -inf)

## _c_step#if:np.allclose(det, previous_det) {lead}
Check convergence

## _c_step#if:np.allclose(det, previous_det)/if:verbose {lead}
c_step procedure converged

## _c_step#if:np.allclose(det, previous_det)/elif:det > previous_det/call:warnings.warn {lead}
determinant has increased (should not happen)

## _c_step#if:remaining_iterations == 0 {lead}
Check early stopping

## select_candidates {doc}
Finds the best pure subset of observations to compute MCD from it.

    The purpose of this function is to find the best sets of n_support
    observations with respect to a minimization of their covariance
    matrix determinant. Equivalently, it removes n_samples-n_support
    observations to construct what we call a pure data set (i.e. not
    containing outliers). The list of the observations of the pure
    data set is referred to as the `support`.

    Starting from a random support, the pure data set is found by the
    c_step procedure introduced by Rousseeuw and Van Driessen in
    [RV]_.

    Parameters
    ----------
    X : array-like, shape (n_samples, n_features)
        Data (sub)set in which we look for the n_support purest observations.

    n_support : int, [(n + p + 1)/2] < n_support < n
        The number of samples the pure data set must contain.

    select : int, int > 0
        Number of best candidates results to return.

    n_trials : int, nb_trials > 0 or 2-tuple
        Number of different initial sets of observations from which to
        run the algorithm.
        Instead of giving a number of trials to perform, one can provide a
        list of initial estimates that will be used to iteratively run
        c_step procedures. In this case:
        - n_trials[0]: array-like, shape (n_trials, n_features)
          is the list of `n_trials` initial location estimates
        - n_trials[1]: array-like, shape (n_trials, n_features, n_features)
          is the list of `n_trials` initial covariances estimates

    n_iter : int, nb_iter > 0
        Maximum number of iterations for the c_step procedure.
        (2 is enough to be close to the final solution. "Never" exceeds 20).

    random_state : int, RandomState instance or None, optional (default=None)
        If int, random_state is the seed used by the random number generator;
        If RandomState instance, random_state is the random number generator;
        If None, the random number generator is the RandomState instance used
        by `np.random`.

    cov_computation_method : callable, default empirical_covariance
        The function which will be used to compute the covariance.
        Must return shape (n_features, n_features)

    verbose : boolean, default False
        Control the output verbosity.

    See Also
    ---------
    c_step

    Returns
    -------
    best_locations : array-like, shape (select, n_features)
        The `select` location estimates computed from the `select` best
        supports found in the data set (`X`).

    best_covariances : array-like, shape (select, n_features, n_features)
        The `select` covariance estimates computed from the `select`
        best supports found in the data set (`X`).

    best_supports : array-like, shape (select, n_samples)
        The `select` best supports found in the data set (`X`).

    References
    ----------
    .. [RV] A Fast Algorithm for the Minimum Covariance Determinant
        Estimator, 1999, American Statistical Association and the American
        Society for Quality, TECHNOMETRICS

    

## select_candidates#assign:all_estimates {lead}
compute `n_trials` location and shape estimates candidates in the subset

## select_candidates#if:not run_from_estimates/for:j in range(n_trials) {lead}
perform `n_trials` computations from random initial supports

## select_candidates#if:not run_from_estimates/else/for:j in range(n_trials) {lead}
perform computations from every given initial estimates

## select_candidates#assign:index_best {lead}
find the `n_best` best results among the `n_trials` ones

## fast_mcd {doc}
Estimates the Minimum Covariance Determinant matrix.

    Read more in the :ref:`User Guide <robust_covariance>`.

    Parameters
    ----------
    X : array-like, shape (n_samples, n_features)
      The data matrix, with p features and n samples.

    support_fraction : float, 0 < support_fraction < 1
          The proportion of points to be included in the support of the raw
          MCD estimate. Default is None, which implies that the minimum
          value of support_fraction will be used within the algorithm:
          `[n_sample + n_features + 1] / 2`.

    cov_computation_method : callable, default empirical_covariance
        The function which will be used to compute the covariance.
        Must return shape (n_features, n_features)

    random_state : int, RandomState instance or None, optional (default=None)
        If int, random_state is the seed used by the random number generator;
        If RandomState instance, random_state is the random number generator;
        If None, the random number generator is the RandomState instance used
        by `np.random`.

    Notes
    -----
    The FastMCD algorithm has been introduced by Rousseuw and Van Driessen
    in "A Fast Algorithm for the Minimum Covariance Determinant Estimator,
    1999, American Statistical Association and the American Society
    for Quality, TECHNOMETRICS".
    The principle is to compute robust estimates and random subsets before
    pooling them into a larger subsets, and finally into the full data set.
    Depending on the size of the initial sample, we have one, two or three
    such computation levels.

    Note that only raw estimates are returned. If one is interested in
    the correction and reweighting steps described in [RouseeuwVan]_,
    see the MinCovDet object.

    References
    ----------

    .. [RouseeuwVan] A Fast Algorithm for the Minimum Covariance
        Determinant Estimator, 1999, American Statistical Association
        and the American Society for Quality, TECHNOMETRICS

    .. [Butler1993] R. W. Butler, P. L. Davies and M. Jhun,
        Asymptotics For The Minimum Covariance Determinant Estimator,
        The Annals of Statistics, 1993, Vol. 21, No. 3, 1385-1400

    Returns
    -------
    location : array-like, shape (n_features,)
        Robust location of the data.

    covariance : array-like, shape (n_features, n_features)
        Robust covariance of the features.

    support : array-like, type boolean, shape (n_samples,)
        A mask of the observations that have been used to compute
        the robust location and covariance estimates of the data set.

    

## fast_mcd#if:support_fraction is None {lead}
minimum breakdown value

## fast_mcd#if:n_features == 1 {lead}
1-dimensional case quick computation
(Rousseeuw, P. J. and Leroy, A. M. (2005) References, in Robust
 Regression and Outlier Detection, John Wiley & Sons, chapter 4)

## fast_mcd#if:n_features == 1/if:n_support < n_samples/assign:X_sorted {lead}
find the sample shortest halves

## fast_mcd#if:n_features == 1/if:n_support < n_samples/assign:location~1 {lead}
take the middle points' mean to get the robust location estimate

## fast_mcd#if:n_features == 1/if:n_support < n_samples/assign:precision {lead}
get precision matrix in an optimized way

## fast_mcd#if:n_features == 1/if:n_support < n_samples/else/assign:precision {lead}
get precision matrix in an optimized way

## fast_mcd#if:(n_samples > 500) and (n_features > 1) {lead}
Starting FastMCD algorithm for p-dimensional case

## fast_mcd#if:(n_samples > 500) and (n_features > 1)/assign:n_subsets {lead}
1. Find candidate supports on subsets
a. split the set in subsets of size ~ 300

## fast_mcd#if:(n_samples > 500) and (n_features > 1)/assign:n_trials_tot {lead}
b. perform a total of 500 trials

## fast_mcd#if:(n_samples > 500) and (n_features > 1)/assign:n_best_sub {lead}
c. select 10 best (location, covariance) for each subset

## fast_mcd#if:(n_samples > 500) and (n_features > 1)/try/except:MemoryError/assign:all_best_covariances {lead}
The above is too big. Let's try with something much small
(and less optimal)

## fast_mcd#if:(n_samples > 500) and (n_features > 1)/assign:n_samples_merged {lead}
2. Pool the candidate supports into a merged set
(possibly the full dataset)

## fast_mcd#if:(n_samples > 500) and (n_features > 1)/assign:selection {lead}
find the best couples (location, covariance) on the merged set

## fast_mcd#if:(n_samples > 500) and (n_features > 1)/if:n_samples < 1500 {lead}
3. Finally get the overall best (locations, covariance) couple

## fast_mcd#if:(n_samples > 500) and (n_features > 1)/if:n_samples < 1500/assign:location {lead}
directly get the best couple (location, covariance)

## fast_mcd#if:(n_samples > 500) and (n_features > 1)/if:n_samples < 1500/else/assign:locations_full, covariances_full, supports_full, d {lead}
select the best couple on the full dataset

## fast_mcd#if:(n_samples > 500) and (n_features > 1)/elif:n_features > 1/assign:n_trials {lead}
1. Find the 10 best couples (location, covariance)
considering two iterations

## fast_mcd#if:(n_samples > 500) and (n_features > 1)/elif:n_features > 1/assign:locations_full, covariances_full, supports_full, d {lead}
2. Select the best couple on the full dataset amongst the 10

## MinCovDet {doc}
Minimum Covariance Determinant (MCD): robust estimator of covariance.

    The Minimum Covariance Determinant covariance estimator is to be applied
    on Gaussian-distributed data, but could still be relevant on data
    drawn from a unimodal, symmetric distribution. It is not meant to be used
    with multi-modal data (the algorithm used to fit a MinCovDet object is
    likely to fail in such a case).
    One should consider projection pursuit methods to deal with multi-modal
    datasets.

    Read more in the :ref:`User Guide <robust_covariance>`.

    Parameters
    ----------
    store_precision : bool
        Specify if the estimated precision is stored.

    assume_centered : bool
        If True, the support of the robust location and the covariance
        estimates is computed, and a covariance estimate is recomputed from
        it, without centering the data.
        Useful to work with data whose mean is significantly equal to
        zero but is not exactly zero.
        If False, the robust location and covariance are directly computed
        with the FastMCD algorithm without additional treatment.

    support_fraction : float, 0 < support_fraction < 1
        The proportion of points to be included in the support of the raw
        MCD estimate. Default is None, which implies that the minimum
        value of support_fraction will be used within the algorithm:
        [n_sample + n_features + 1] / 2

    random_state : int, RandomState instance or None, optional (default=None)
        If int, random_state is the seed used by the random number generator;
        If RandomState instance, random_state is the random number generator;
        If None, the random number generator is the RandomState instance used
        by `np.random`.

    Attributes
    ----------
    raw_location_ : array-like, shape (n_features,)
        The raw robust estimated location before correction and re-weighting.

    raw_covariance_ : array-like, shape (n_features, n_features)
        The raw robust estimated covariance before correction and re-weighting.

    raw_support_ : array-like, shape (n_samples,)
        A mask of the observations that have been used to compute
        the raw robust estimates of location and shape, before correction
        and re-weighting.

    location_ : array-like, shape (n_features,)
        Estimated robust location

    covariance_ : array-like, shape (n_features, n_features)
        Estimated robust covariance matrix

    precision_ : array-like, shape (n_features, n_features)
        Estimated pseudo inverse matrix.
        (stored only if store_precision is True)

    support_ : array-like, shape (n_samples,)
        A mask of the observations that have been used to compute
        the robust estimates of location and shape.

    dist_ : array-like, shape (n_samples,)
        Mahalanobis distances of the training set (on which `fit` is called)
        observations.

    References
    ----------

    .. [Rouseeuw1984] `P. J. Rousseeuw. Least median of squares regression.
        J. Am Stat Ass, 79:871, 1984.`
    .. [Rousseeuw] `A Fast Algorithm for the Minimum Covariance Determinant
        Estimator, 1999, American Statistical Association and the American
        Society for Quality, TECHNOMETRICS`
    .. [ButlerDavies] `R. W. Butler, P. L. Davies and M. Jhun,
        Asymptotics For The Minimum Covariance Determinant Estimator,
        The Annals of Statistics, 1993, Vol. 21, No. 3, 1385-1400`

    

## MinCovDet.fit {doc}
Fits a Minimum Covariance Determinant with the FastMCD algorithm.

        Parameters
        ----------
        X : array-like, shape = [n_samples, n_features]
            Training data, where n_samples is the number of samples
            and n_features is the number of features.

        y
            not used, present for API consistence purpose.

        Returns
        -------
        self : object

        

## MinCovDet.fit#if:(linalg.svdvals(np.dot(X.T, X)) > 1e-8).sum() != n_features {lead}
check that the empirical covariance is full rank

## MinCovDet.fit#assign:raw_location, raw_covariance, raw_support, raw_dist {lead}
compute and store raw estimates

## MinCovDet.fit#if:self.assume_centered/assign:precision {lead}
get precision matrix in an optimized way

## MinCovDet.fit#call:self.correct_covariance {lead}
obtain consistency at normal models

## MinCovDet.fit#call:self.reweight_covariance {lead}
re-weight estimator

## MinCovDet.correct_covariance {doc}
Apply a correction to raw Minimum Covariance Determinant estimates.

        Correction using the empirical correction factor suggested
        by Rousseeuw and Van Driessen in [RVD]_.

        Parameters
        ----------
        data : array-like, shape (n_samples, n_features)
            The data matrix, with p features and n samples.
            The data set must be the one which was used to compute
            the raw estimates.

        References
        ----------

        .. [RVD] `A Fast Algorithm for the Minimum Covariance
            Determinant Estimator, 1999, American Statistical Association
            and the American Society for Quality, TECHNOMETRICS`

        Returns
        -------
        covariance_corrected : array-like, shape (n_features, n_features)
            Corrected robust covariance estimate.

        

## MinCovDet.correct_covariance#assign:n_samples {lead}
Check that the covariance of the support data is not equal to 0.
Otherwise self.dist_ = 0 and thus correction = 0.

## MinCovDet.reweight_covariance {doc}
Re-weight raw Minimum Covariance Determinant estimates.

        Re-weight observations using Rousseeuw's method (equivalent to
        deleting outlying observations from the data set before
        computing location and covariance estimates) described
        in [RVDriessen]_.

        Parameters
        ----------
        data : array-like, shape (n_samples, n_features)
            The data matrix, with p features and n samples.
            The data set must be the one which was used to compute
            the raw estimates.

        References
        ----------

        .. [RVDriessen] `A Fast Algorithm for the Minimum Covariance
            Determinant Estimator, 1999, American Statistical Association
            and the American Society for Quality, TECHNOMETRICS`

        Returns
        -------
        location_reweighted : array-like, shape (n_features, )
            Re-weighted robust location estimate.

        covariance_reweighted : array-like, shape (n_features, n_features)
            Re-weighted robust covariance estimate.

        support_reweighted : array-like, type boolean, shape (n_samples,)
            A mask of the observations that have been used to compute
            the re-weighted robust location and covariance estimates.

        
