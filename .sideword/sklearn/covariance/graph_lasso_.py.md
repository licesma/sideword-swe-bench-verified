---
style: numpy
---

## <module> {doc}
GraphLasso: sparse inverse covariance estimation with an l1-penalized
estimator.


## <module>#import:warnings {lead}
Author: Gael Varoquaux <gael.varoquaux@normalesup.org>
License: BSD 3 clause
Copyright: INRIA

## _objective {lead}
Helper functions to compute the objective and dual objective functions
of the l1-penalized estimator

## _objective {doc}
Evaluation of the graph-lasso objective function

    the objective function is made of a shifted scaled version of the
    normalized log-likelihood (i.e. its empirical mean over the samples) and a
    penalisation term to promote sparsity
    

## _dual_gap {doc}
Expression of the dual gap convergence criterion

    The specific definition is given in Duchi "Projected Subgradient Methods
    for Learning Sparse Gaussians".
    

## alpha_max {doc}
Find the maximum alpha for which there are some non-zeros off-diagonal.

    Parameters
    ----------
    emp_cov : 2D array, (n_features, n_features)
        The sample covariance matrix

    Notes
    -----

    This results from the bound for the all the Lasso that are solved
    in GraphLasso: each time, the row of cov corresponds to Xy. As the
    bound for alpha is given by `max(abs(Xy))`, the result follows.

    

## graph_lasso {lead}
The g-lasso algorithm

## graph_lasso {doc}
l1-penalized covariance estimator

    Read more in the :ref:`User Guide <sparse_inverse_covariance>`.

    Parameters
    ----------
    emp_cov : 2D ndarray, shape (n_features, n_features)
        Empirical covariance from which to compute the covariance estimate.

    alpha : positive float
        The regularization parameter: the higher alpha, the more
        regularization, the sparser the inverse covariance.

    cov_init : 2D array (n_features, n_features), optional
        The initial guess for the covariance.

    mode : {'cd', 'lars'}
        The Lasso solver to use: coordinate descent or LARS. Use LARS for
        very sparse underlying graphs, where p > n. Elsewhere prefer cd
        which is more numerically stable.

    tol : positive float, optional
        The tolerance to declare convergence: if the dual gap goes below
        this value, iterations are stopped.

    enet_tol : positive float, optional
        The tolerance for the elastic net solver used to calculate the descent
        direction. This parameter controls the accuracy of the search direction
        for a given column update, not of the overall parameter estimate. Only
        used for mode='cd'.

    max_iter : integer, optional
        The maximum number of iterations.

    verbose : boolean, optional
        If verbose is True, the objective function and dual gap are
        printed at each iteration.

    return_costs : boolean, optional
        If return_costs is True, the objective function and dual gap
        at each iteration are returned.

    eps : float, optional
        The machine-precision regularization in the computation of the
        Cholesky diagonal factors. Increase this for very ill-conditioned
        systems.

    return_n_iter : bool, optional
        Whether or not to return the number of iterations.

    Returns
    -------
    covariance : 2D ndarray, shape (n_features, n_features)
        The estimated covariance matrix.

    precision : 2D ndarray, shape (n_features, n_features)
        The estimated (sparse) precision matrix.

    costs : list of (objective, dual_gap) pairs
        The list of values of the objective function and the dual gap at
        each iteration. Returned only if return_costs is True.

    n_iter : int
        Number of iterations. Returned only if `return_n_iter` is set to True.

    See Also
    --------
    GraphLasso, GraphLassoCV

    Notes
    -----
    The algorithm employed to solve this problem is the GLasso algorithm,
    from the Friedman 2008 Biostatistics paper. It is the same algorithm
    as in the R `glasso` package.

    One possible difference with the `glasso` R package is that the
    diagonal coefficients are not penalized.

    

## graph_lasso#assign:covariance_ {lead}
As a trivial regularization (Tikhonov like), we scale down the
off-diagonal coefficients of our starting point: This is needed, as
in the cross-validation the cov_init can easily be
ill-conditioned, and the CV loop blows. Beside, this takes
conservative stand-point on the initial conditions, and it tends to
make the convergence go faster.

## graph_lasso#if:mode == 'cd' {lead}
The different l1 regression solver have different numerical errors

## graph_lasso#try/assign:d_gap {lead}
be robust to the max_iter=0 edge case, see:
https://github.com/scikit-learn/scikit-learn/issues/4134

## graph_lasso#try/assign:sub_covariance {lead}
set a sub_covariance buffer

## graph_lasso#try/for:i in range(max_iter)/for:idx in range(n_features)/if:idx > 0 {lead}
To keep the contiguous matrix `sub_covariance` equal to
covariance_[indices != idx].T[indices != idx]
we only need to update 1 column and 1 line when idx changes

## graph_lasso#try/for:i in range(max_iter)/for:idx in range(n_features)/with:np.errstate(**errors)/if:mode == 'cd'/assign:coefs {lead}
Use coordinate descent

## graph_lasso#try/for:i in range(max_iter)/for:idx in range(n_features)/with:np.errstate(**errors)/if:mode == 'cd'/else/assign:_, _, coefs {lead}
Use LARS

## graph_lasso#try/for:i in range(max_iter)/for:idx in range(n_features)/assign:precision_[idx, idx] {lead}
Update the precision matrix

## GraphLasso {doc}
Sparse inverse covariance estimation with an l1-penalized estimator.

    Read more in the :ref:`User Guide <sparse_inverse_covariance>`.

    Parameters
    ----------
    alpha : positive float, default 0.01
        The regularization parameter: the higher alpha, the more
        regularization, the sparser the inverse covariance.

    mode : {'cd', 'lars'}, default 'cd'
        The Lasso solver to use: coordinate descent or LARS. Use LARS for
        very sparse underlying graphs, where p > n. Elsewhere prefer cd
        which is more numerically stable.

    tol : positive float, default 1e-4
        The tolerance to declare convergence: if the dual gap goes below
        this value, iterations are stopped.

    enet_tol : positive float, optional
        The tolerance for the elastic net solver used to calculate the descent
        direction. This parameter controls the accuracy of the search direction
        for a given column update, not of the overall parameter estimate. Only
        used for mode='cd'.

    max_iter : integer, default 100
        The maximum number of iterations.

    verbose : boolean, default False
        If verbose is True, the objective function and dual gap are
        plotted at each iteration.

    assume_centered : boolean, default False
        If True, data are not centered before computation.
        Useful when working with data whose mean is almost, but not exactly
        zero.
        If False, data are centered before computation.

    Attributes
    ----------
    covariance_ : array-like, shape (n_features, n_features)
        Estimated covariance matrix

    precision_ : array-like, shape (n_features, n_features)
        Estimated pseudo inverse matrix.

    n_iter_ : int
        Number of iterations run.

    See Also
    --------
    graph_lasso, GraphLassoCV
    

## GraphLasso.fit {doc}
Fits the GraphLasso model to X.

        Parameters
        ----------
        X : ndarray, shape (n_samples, n_features)
            Data from which to compute the covariance estimate
        y : (ignored)
        

## GraphLasso.fit#assign:X {lead}
Covariance does not make sense for a single feature

## graph_lasso_path {lead}
Cross-validation with GraphLasso

## graph_lasso_path {doc}
l1-penalized covariance estimator along a path of decreasing alphas

    Read more in the :ref:`User Guide <sparse_inverse_covariance>`.

    Parameters
    ----------
    X : 2D ndarray, shape (n_samples, n_features)
        Data from which to compute the covariance estimate.

    alphas : list of positive floats
        The list of regularization parameters, decreasing order.

    X_test : 2D array, shape (n_test_samples, n_features), optional
        Optional test matrix to measure generalisation error.

    mode : {'cd', 'lars'}
        The Lasso solver to use: coordinate descent or LARS. Use LARS for
        very sparse underlying graphs, where p > n. Elsewhere prefer cd
        which is more numerically stable.

    tol : positive float, optional
        The tolerance to declare convergence: if the dual gap goes below
        this value, iterations are stopped.

    enet_tol : positive float, optional
        The tolerance for the elastic net solver used to calculate the descent
        direction. This parameter controls the accuracy of the search direction
        for a given column update, not of the overall parameter estimate. Only
        used for mode='cd'.

    max_iter : integer, optional
        The maximum number of iterations.

    verbose : integer, optional
        The higher the verbosity flag, the more information is printed
        during the fitting.

    Returns
    -------
    covariances_ : List of 2D ndarray, shape (n_features, n_features)
        The estimated covariance matrices.

    precisions_ : List of 2D ndarray, shape (n_features, n_features)
        The estimated (sparse) precision matrices.

    scores_ : List of float
        The generalisation error (log-likelihood) on the test data.
        Returned only if test data is passed.
    

## graph_lasso_path#for:alpha in alphas/try/assign:covariance_, precision_ {lead}
Capture the errors, and move on

## GraphLassoCV {doc}
Sparse inverse covariance w/ cross-validated choice of the l1 penalty

    Read more in the :ref:`User Guide <sparse_inverse_covariance>`.

    Parameters
    ----------
    alphas : integer, or list positive float, optional
        If an integer is given, it fixes the number of points on the
        grids of alpha to be used. If a list is given, it gives the
        grid to be used. See the notes in the class docstring for
        more details.

    n_refinements : strictly positive integer
        The number of times the grid is refined. Not used if explicit
        values of alphas are passed.

    cv : int, cross-validation generator or an iterable, optional
        Determines the cross-validation splitting strategy.
        Possible inputs for cv are:

        - None, to use the default 3-fold cross-validation,
        - integer, to specify the number of folds.
        - An object to be used as a cross-validation generator.
        - An iterable yielding train/test splits.

        For integer/None inputs :class:`KFold` is used.

        Refer :ref:`User Guide <cross_validation>` for the various
        cross-validation strategies that can be used here.

    tol : positive float, optional
        The tolerance to declare convergence: if the dual gap goes below
        this value, iterations are stopped.

    enet_tol : positive float, optional
        The tolerance for the elastic net solver used to calculate the descent
        direction. This parameter controls the accuracy of the search direction
        for a given column update, not of the overall parameter estimate. Only
        used for mode='cd'.

    max_iter : integer, optional
        Maximum number of iterations.

    mode : {'cd', 'lars'}
        The Lasso solver to use: coordinate descent or LARS. Use LARS for
        very sparse underlying graphs, where number of features is greater
        than number of samples. Elsewhere prefer cd which is more numerically
        stable.

    n_jobs : int, optional
        number of jobs to run in parallel (default 1).

    verbose : boolean, optional
        If verbose is True, the objective function and duality gap are
        printed at each iteration.

    assume_centered : boolean
        If True, data are not centered before computation.
        Useful when working with data whose mean is almost, but not exactly
        zero.
        If False, data are centered before computation.

    Attributes
    ----------
    covariance_ : numpy.ndarray, shape (n_features, n_features)
        Estimated covariance matrix.

    precision_ : numpy.ndarray, shape (n_features, n_features)
        Estimated precision matrix (inverse covariance).

    alpha_ : float
        Penalization parameter selected.

    cv_alphas_ : list of float
        All penalization parameters explored.

    grid_scores_ : 2D numpy.ndarray (n_alphas, n_folds)
        Log-likelihood score on left-out data across folds.

    n_iter_ : int
        Number of iterations run for the optimal alpha.

    See Also
    --------
    graph_lasso, GraphLasso

    Notes
    -----
    The search for the optimal penalization parameter (alpha) is done on an
    iteratively refined grid: first the cross-validated scores on a grid are
    computed, then a new refined grid is centered around the maximum, and so
    on.

    One of the challenges which is faced here is that the solvers can
    fail to converge to a well-conditioned estimate. The corresponding
    values of alpha then come out as missing values, but the optimum may
    be close to these missing values.
    

## GraphLassoCV.fit {doc}
Fits the GraphLasso covariance model to X.

        Parameters
        ----------
        X : ndarray, shape (n_samples, n_features)
            Data from which to compute the covariance estimate
        y : (ignored)
        

## GraphLassoCV.fit#assign:X {lead}
Covariance does not make sense for a single feature

## GraphLassoCV.fit#assign:path~1 {lead}
List of (alpha, scores, covs)

## GraphLassoCV.fit#for:i in range(n_refinements)/with:warnings.catch_warnings()/call:warnings.simplefilter {lead}
No need to see the convergence warnings on this grid:
they will always be points that will not converge
during the cross-validation

## GraphLassoCV.fit#for:i in range(n_refinements)/with:warnings.catch_warnings()/call:warnings.simplefilter/arg:'ignore' {post}
Compute the cross-validated loss on the current grid

## GraphLassoCV.fit#for:i in range(n_refinements)/with:warnings.catch_warnings()/assign:this_path {lead}
NOTE: Warm-restarting graph_lasso_path has been tried, and
this did not allow to gain anything (same execution time with
or without).

## GraphLassoCV.fit#for:i in range(n_refinements)/assign:covs, _, scores {lead}
Little danse to transform the list in what we need

## GraphLassoCV.fit#for:i in range(n_refinements)/assign:best_score {lead}
Find the maximum (avoid using built in 'max' function to
have a fully-reproducible selection of the smallest alpha
in case of equality)

## GraphLassoCV.fit#for:i in range(n_refinements)/if:best_index == 0 {lead}
Refine the grid

## GraphLassoCV.fit#for:i in range(n_refinements)/if:best_index == 0/assign:alpha_1 {lead}
We do not need to go back: we have chosen
the highest value of alpha for which there are
non-zero coefficients

## GraphLassoCV.fit#for:i in range(n_refinements)/if:best_index == 0/elif:best_index == last_finite_idx and not best_index == len(path) - 1/assign:alpha_1 {lead}
We have non-converged models on the upper bound of the
grid, we need to refine the grid there

## GraphLassoCV.fit#call:alphas.append {lead}
Finally, compute the score with alpha = 0

## GraphLassoCV.fit#assign:self.covariance_, self.precision_, self.n_iter_ {lead}
Finally fit the model with the selected alpha
