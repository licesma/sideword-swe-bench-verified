---
style: numpy
---

## <module> {doc}

Our own implementation of the Newton algorithm

Unlike the scipy.optimize version, this version of the Newton conjugate
gradient solver uses only one function call to retrieve the
func value, the gradient value and a callable for the Hessian matvec
product. If the function call is very expensive (e.g. for logistic
regression with large design matrix), this approach gives very
significant speedups.


## <module> {lead}
This is a modified file from scipy.optimize
Original authors: Travis Oliphant, Eric Jones
Modifications by Gael Varoquaux, Mathieu Blondel and Tom Dupre la Tour
License: BSD

## _line_search_wolfe12 {doc}

    Same as line_search_wolfe1, but fall back to line_search_wolfe2 if
    suitable step length is not found, and raise an exception if a
    suitable step length is not found.

    Raises
    ------
    _LineSearchError
        If no suitable step size is found

    

## _line_search_wolfe12#if:ret[0] is None~1/assign:ret {lead}
line search failed: try different one.

## _cg {doc}

    Solve iteratively the linear system 'fhess_p . xsupi = fgrad'
    with a conjugate gradient descent.

    Parameters
    ----------
    fhess_p : callable
        Function that takes the gradient as a parameter and returns the
        matrix product of the Hessian and gradient

    fgrad : ndarray, shape (n_features,) or (n_features + 1,)
        Gradient vector

    maxiter : int
        Number of CG iterations.

    tol : float
        Stopping criterion.

    Returns
    -------
    xsupi : ndarray, shape (n_features,) or (n_features + 1,)
        Estimated solution
    

## _cg#while:i <= maxiter/assign:curv {lead}
check curvature

## _cg#while:i <= maxiter/if:0 <= curv <= 3 * np.finfo(np.float64).eps/elif:curv < 0/if:i > 0/else/assign:xsupi {lead}
fall back to steepest descent direction

## _cg#while:i <= maxiter/assign:dri0 {trail}
update np.dot(ri,ri) for next time.

## _newton_cg {doc}

    Minimization of scalar function of one or more variables using the
    Newton-CG algorithm.

    Parameters
    ----------
    grad_hess : callable
        Should return the gradient and a callable returning the matvec product
        of the Hessian.

    func : callable
        Should return the value of the function.

    grad : callable
        Should return the function value and the gradient. This is used
        by the linesearch functions.

    x0 : array of float
        Initial guess.

    args : tuple, optional
        Arguments passed to func_grad_hess, func and grad.

    tol : float
        Stopping criterion. The iteration will stop when
        ``max{|g_i | i = 1, ..., n} <= tol``
        where ``g_i`` is the i-th component of the gradient.

    maxiter : int
        Number of Newton iterations.

    maxinner : int
        Number of CG iterations.

    line_search : boolean
        Whether to use a line search or not.

    warn : boolean
        Whether to warn when didn't converge.

    Returns
    -------
    xk : ndarray of float
        Estimated minimum.
    

## _newton_cg#while:k < maxiter {lead}
Outer loop: our Newton iteration

## _newton_cg#while:k < maxiter/assign:fgrad, fhess_p {lead}
Compute a search direction pk by applying the CG method to
 del2 f(xk) p = - fgrad f(xk) starting from 0.

## _newton_cg#while:k < maxiter/assign:xsupi {lead}
Inner loop: solve the Newton update by conjugate gradient, to
avoid inverting the Hessian

## _newton_cg#while:k < maxiter/assign:xk {trail}
upcast if necessary

## _check_optimize_result {doc}
Check the OptimizeResult for successful convergence

    Parameters
    ----------
    solver: str
       solver name. Currently only `lbfgs` is supported.
    result: OptimizeResult
       result of the scipy.optimize.minimize function
    max_iter: {int, None}
       expected maximum number of iterations

    Returns
    -------
    n_iter: int
       number of iterations
    

## _check_optimize_result#if:solver == "lbfgs" {lead}
handle both scipy and scikit-learn solver names

## _check_optimize_result#if:solver == "lbfgs"/if:max_iter is not None/assign:n_iter_i {lead}
In scipy <= 1.0.0, nit may exceed maxiter for lbfgs.
See https://github.com/scipy/scipy/issues/7854
