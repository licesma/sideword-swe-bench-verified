---
style: numpy
---

## <module> {doc}
GraphicalLasso: sparse inverse covariance estimation with an l1-penalized
estimator.


## <module>#import:warnings {lead}
Author: Gael Varoquaux <gael.varoquaux@normalesup.org>
License: BSD 3 clause
Copyright: INRIA

## <module>#import:..linear_model~1 {lead}
mypy error: Module 'sklearn.linear_model' has no attribute '_cd_fast'

## _objective {lead}
Helper functions to compute the objective and dual objective functions
of the l1-penalized estimator

## _objective {doc}
Evaluation of the graphical-lasso objective function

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
    emp_cov : ndarray of shape (n_features, n_features)
        The sample covariance matrix.

    Notes
    -----
    This results from the bound for the all the Lasso that are solved
    in GraphicalLasso: each time, the row of cov corresponds to Xy. As the
    bound for alpha is given by `max(abs(Xy))`, the result follows.
    

## graphical_lasso {lead}
The g-lasso algorithm

## graphical_lasso {doc}
L1-penalized covariance estimator.

    Read more in the :ref:`User Guide <sparse_inverse_covariance>`.

    .. versionchanged:: v0.20
        graph_lasso has been renamed to graphical_lasso

    Parameters
    ----------
    emp_cov : ndarray of shape (n_features, n_features)
        Empirical covariance from which to compute the covariance estimate.

    alpha : float
        The regularization parameter: the higher alpha, the more
        regularization, the sparser the inverse covariance.
        Range is (0, inf].

    cov_init : array of shape (n_features, n_features), default=None
        The initial guess for the covariance. If None, then the empirical
        covariance is used.

    mode : {'cd', 'lars'}, default='cd'
        The Lasso solver to use: coordinate descent or LARS. Use LARS for
        very sparse underlying graphs, where p > n. Elsewhere prefer cd
        which is more numerically stable.

    tol : float, default=1e-4
        The tolerance to declare convergence: if the dual gap goes below
        this value, iterations are stopped. Range is (0, inf].

    enet_tol : float, default=1e-4
        The tolerance for the elastic net solver used to calculate the descent
        direction. This parameter controls the accuracy of the search direction
        for a given column update, not of the overall parameter estimate. Only
        used for mode='cd'. Range is (0, inf].

    max_iter : int, default=100
        The maximum number of iterations.

    verbose : bool, default=False
        If verbose is True, the objective function and dual gap are
        printed at each iteration.

    return_costs : bool, default=False
        If return_costs is True, the objective function and dual gap
        at each iteration are returned.

    eps : float, default=eps
        The machine-precision regularization in the computation of the
        Cholesky diagonal factors. Increase this for very ill-conditioned
        systems. Default is `np.finfo(np.float64).eps`.

    return_n_iter : bool, default=False
        Whether or not to return the number of iterations.

    Returns
    -------
    covariance : ndarray of shape (n_features, n_features)
        The estimated covariance matrix.

    precision : ndarray of shape (n_features, n_features)
        The estimated (sparse) precision matrix.

    costs : list of (objective, dual_gap) pairs
        The list of values of the objective function and the dual gap at
        each iteration. Returned only if return_costs is True.

    n_iter : int
        Number of iterations. Returned only if `return_n_iter` is set to True.

    See Also
    --------
    GraphicalLasso : Sparse inverse covariance estimation
        with an l1-penalized estimator.
    GraphicalLassoCV : Sparse inverse covariance with
        cross-validated choice of the l1 penalty.

    Notes
    -----
    The algorithm employed to solve this problem is the GLasso algorithm,
    from the Friedman 2008 Biostatistics paper. It is the same algorithm
    as in the R `glasso` package.

    One possible difference with the `glasso` R package is that the
    diagonal coefficients are not penalized.
    

## graphical_lasso#assign:covariance_ {lead}
As a trivial regularization (Tikhonov like), we scale down the
off-diagonal coefficients of our starting point: This is needed, as
in the cross-validation the cov_init can easily be
ill-conditioned, and the CV loop blows. Beside, this takes
conservative stand-point on the initial conditions, and it tends to
make the convergence go faster.

## graphical_lasso#if:mode == "cd" {lead}
The different l1 regression solver have different numerical errors

## graphical_lasso#try/assign:d_gap {lead}
be robust to the max_iter=0 edge case, see:
https://github.com/scikit-learn/scikit-learn/issues/4134

## graphical_lasso#try/assign:sub_covariance {lead}
set a sub_covariance buffer

## graphical_lasso#try/for:i in range(max_iter)/for:idx in range(n_features)/if:idx > 0 {lead}
To keep the contiguous matrix `sub_covariance` equal to
covariance_[indices != idx].T[indices != idx]
we only need to update 1 column and 1 line when idx changes

## graphical_lasso#try/for:i in range(max_iter)/for:idx in range(n_features)/with:np.errstate(**errors)/if:mode == "cd"/assign:coefs {lead}
Use coordinate descent

## graphical_lasso#try/for:i in range(max_iter)/for:idx in range(n_features)/with:np.errstate(**errors)/if:mode == "cd"/else {trail}
mode == "lars"

## graphical_lasso#try/for:i in range(max_iter)/for:idx in range(n_features)/assign:precision_[idx, idx] {lead}
Update the precision matrix

## GraphicalLasso.fit {doc}
Fit the GraphicalLasso model to X.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Data from which to compute the covariance estimate.

        y : Ignored
            Not used, present for API consistency by convention.

        Returns
        -------
        self : object
            Returns the instance itself.
        

## GraphicalLasso.fit#assign:X {lead}
Covariance does not make sense for a single feature

## graphical_lasso_path {lead}
Cross-validation with GraphicalLasso

## graphical_lasso_path {doc}
l1-penalized covariance estimator along a path of decreasing alphas

    Read more in the :ref:`User Guide <sparse_inverse_covariance>`.

    Parameters
    ----------
    X : ndarray of shape (n_samples, n_features)
        Data from which to compute the covariance estimate.

    alphas : array-like of shape (n_alphas,)
        The list of regularization parameters, decreasing order.

    cov_init : array of shape (n_features, n_features), default=None
        The initial guess for the covariance.

    X_test : array of shape (n_test_samples, n_features), default=None
        Optional test matrix to measure generalisation error.

    mode : {'cd', 'lars'}, default='cd'
        The Lasso solver to use: coordinate descent or LARS. Use LARS for
        very sparse underlying graphs, where p > n. Elsewhere prefer cd
        which is more numerically stable.

    tol : float, default=1e-4
        The tolerance to declare convergence: if the dual gap goes below
        this value, iterations are stopped. The tolerance must be a positive
        number.

    enet_tol : float, default=1e-4
        The tolerance for the elastic net solver used to calculate the descent
        direction. This parameter controls the accuracy of the search direction
        for a given column update, not of the overall parameter estimate. Only
        used for mode='cd'. The tolerance must be a positive number.

    max_iter : int, default=100
        The maximum number of iterations. This parameter should be a strictly
        positive integer.

    verbose : int or bool, default=False
        The higher the verbosity flag, the more information is printed
        during the fitting.

    Returns
    -------
    covariances_ : list of shape (n_alphas,) of ndarray of shape \
            (n_features, n_features)
        The estimated covariance matrices.

    precisions_ : list of shape (n_alphas,) of ndarray of shape \
            (n_features, n_features)
        The estimated (sparse) precision matrices.

    scores_ : list of shape (n_alphas,), dtype=float
        The generalisation error (log-likelihood) on the test data.
        Returned only if test data is passed.
    

## graphical_lasso_path#for:alpha in alphas/try/assign:covariance_, precision_ {lead}
Capture the errors, and move on

## GraphicalLassoCV.fit {doc}
Fit the GraphicalLasso covariance model to X.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Data from which to compute the covariance estimate.

        y : Ignored
            Not used, present for API consistency by convention.

        Returns
        -------
        self : object
            Returns the instance itself.
        

## GraphicalLassoCV.fit#assign:X {lead}
Covariance does not make sense for a single feature

## GraphicalLassoCV.fit#assign:path~1 {lead}
List of (alpha, scores, covs)

## GraphicalLassoCV.fit#for:i in range(n_refinements)/with:warnings.catch_warnings()/call:warnings.simplefilter {lead}
No need to see the convergence warnings on this grid:
they will always be points that will not converge
during the cross-validation

## GraphicalLassoCV.fit#for:i in range(n_refinements)/with:warnings.catch_warnings()/call:warnings.simplefilter/arg:"ignore" {post}
Compute the cross-validated loss on the current grid

## GraphicalLassoCV.fit#for:i in range(n_refinements)/with:warnings.catch_warnings()/assign:this_path {lead}
NOTE: Warm-restarting graphical_lasso_path has been tried,
and this did not allow to gain anything
(same execution time with or without).

## GraphicalLassoCV.fit#for:i in range(n_refinements)/assign:covs, _, scores {lead}
Little danse to transform the list in what we need

## GraphicalLassoCV.fit#for:i in range(n_refinements)/assign:best_score {lead}
Find the maximum (avoid using built in 'max' function to
have a fully-reproducible selection of the smallest alpha
in case of equality)

## GraphicalLassoCV.fit#for:i in range(n_refinements)/if:best_index == 0 {lead}
Refine the grid

## GraphicalLassoCV.fit#for:i in range(n_refinements)/if:best_index == 0/assign:alpha_1 {lead}
We do not need to go back: we have chosen
the highest value of alpha for which there are
non-zero coefficients

## GraphicalLassoCV.fit#for:i in range(n_refinements)/if:best_index == 0/elif:best_index == last_finite_idx and not best_index == len(path) - 1/assign:alpha_1 {lead}
We have non-converged models on the upper bound of the
grid, we need to refine the grid there

## GraphicalLassoCV.fit#call:alphas.append {lead}
Finally, compute the score with alpha = 0

## GraphicalLassoCV.fit#assign:self.covariance_, self.precision_, self.n_iter_ {lead}
Finally fit the model with the selected alpha
