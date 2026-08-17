---
style: numpy
---

## <module> {doc}

Newton solver for Generalized Linear Models


## <module>#import:warnings {lead}
Author: Christian Lorentzen <lorentzen.ch@gmail.com>
License: BSD 3 clause

## NewtonSolver {doc}
Newton solver for GLMs.

    This class implements Newton/2nd-order optimization routines for GLMs. Each Newton
    iteration aims at finding the Newton step which is done by the inner solver. With
    Hessian H, gradient g and coefficients coef, one step solves:

        H @ coef_newton = -g

    For our GLM / LinearModelLoss, we have gradient g and Hessian H:

        g = X.T @ loss.gradient + l2_reg_strength * coef
        H = X.T @ diag(loss.hessian) @ X + l2_reg_strength * identity

    Backtracking line search updates coef = coef_old + t * coef_newton for some t in
    (0, 1].

    This is a base class, actual implementations (child classes) may deviate from the
    above pattern and use structure specific tricks.

    Usage pattern:
        - initialize solver: sol = NewtonSolver(...)
        - solve the problem: sol.solve(X, y, sample_weight)

    References
    ----------
    - Jorge Nocedal, Stephen J. Wright. (2006) "Numerical Optimization"
      2nd edition
      https://doi.org/10.1007/978-0-387-40065-5

    - Stephen P. Boyd, Lieven Vandenberghe. (2004) "Convex Optimization."
      Cambridge University Press, 2004.
      https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf

    Parameters
    ----------
    coef : ndarray of shape (n_dof,), (n_classes, n_dof) or (n_classes * n_dof,)
        Initial coefficients of a linear model.
        If shape (n_classes * n_dof,), the classes of one feature are contiguous,
        i.e. one reconstructs the 2d-array via
        coef.reshape((n_classes, -1), order="F").

    linear_loss : LinearModelLoss
        The loss to be minimized.

    l2_reg_strength : float, default=0.0
        L2 regularization strength.

    tol : float, default=1e-4
        The optimization problem is solved when each of the following condition is
        fulfilled:
        1. maximum |gradient| <= tol
        2. Newton decrement d: 1/2 * d^2 <= tol

    max_iter : int, default=100
        Maximum number of Newton steps allowed.

    n_threads : int, default=1
        Number of OpenMP threads to use for the computation of the Hessian and gradient
        of the loss function.

    Attributes
    ----------
    coef_old : ndarray of shape coef.shape
        Coefficient of previous iteration.

    coef_newton : ndarray of shape coef.shape
        Newton step.

    gradient : ndarray of shape coef.shape
        Gradient of the loss wrt. the coefficients.

    gradient_old : ndarray of shape coef.shape
        Gradient of previous iteration.

    loss_value : float
        Value of objective function = loss + penalty.

    loss_value_old : float
        Value of objective function of previous itertion.

    raw_prediction : ndarray of shape (n_samples,) or (n_samples, n_classes)

    converged : bool
        Indicator for convergence of the solver.

    iteration : int
        Number of Newton steps, i.e. calls to inner_solve

    use_fallback_lbfgs_solve : bool
        If set to True, the solver will resort to call LBFGS to finish the optimisation
        procedure in case of convergence issues.

    gradient_times_newton : float
        gradient @ coef_newton, set in inner_solve and used by line_search. If the
        Newton step is a descent direction, this is negative.
    

## NewtonSolver.setup {doc}
Precomputations

        If None, initializes:
            - self.coef
        Sets:
            - self.raw_prediction
            - self.loss_value
        

## NewtonSolver.update_gradient_hessian {doc}
Update gradient and Hessian.

## NewtonSolver.inner_solve {doc}
Compute Newton step.

        Sets:
            - self.coef_newton
            - self.gradient_times_newton
        

## NewtonSolver.fallback_lbfgs_solve {doc}
Fallback solver in case of emergency.

        If a solver detects convergence problems, it may fall back to this methods in
        the hope to exit with success instead of raising an error.

        Sets:
            - self.coef
            - self.converged
        

## NewtonSolver.fallback_lbfgs_solve#assign:opt_res/arg:options/key:maxls {trail}
default is 20

## NewtonSolver.line_search {doc}
Backtracking line search.

        Sets:
            - self.coef_old
            - self.coef
            - self.loss_value_old
            - self.loss_value
            - self.gradient_old
            - self.gradient
            - self.raw_prediction
        

## NewtonSolver.line_search#assign:beta, sigma {lead}
line search parameters

## NewtonSolver.line_search#assign:beta, sigma/item:0.5 {trail}
1/2, 1/2**11

## NewtonSolver.line_search#assign:t {trail}
step size

## NewtonSolver.line_search#assign:armijo_term {lead}
gradient_times_newton = self.gradient @ self.coef_newton
was computed in inner_solve.

## NewtonSolver.line_search#assign:sum_abs_grad_old {lead}
np.sum(np.abs(self.gradient_old))

## NewtonSolver.line_search#for:i in range(21) {trail}
until and including t = beta**20 ~ 1e-6

## NewtonSolver.line_search#for:i in range(21)/assign:self.loss_value, self.gradient {post}
Note: If coef_newton is too large, loss_gradient may produce inf values,
potentially accompanied by a RuntimeWarning.
This case will be captured by the Armijo condition.

## NewtonSolver.line_search#for:i in range(21)/assign:loss_improvement {lead}
1. Check Armijo / sufficient decrease condition.
The smaller (more negative) the better.

## NewtonSolver.line_search#for:i in range(21)/assign:tiny_loss {lead}
2. Deal with relative loss differences around machine precision.

## NewtonSolver.line_search#for:i in range(21)/if:check~2/assign:sum_abs_grad {lead}
2.1 Check sum of absolute gradients as alternative condition.

## NewtonSolver.check_convergence {doc}
Check for convergence.

        Sets self.converged.
        

## NewtonSolver.check_convergence#if:self.verbose~1 {post}
Note: Checking maximum relative change of coefficient <= tol is a bad
convergence criterion because even a large step could have brought us close
to the true minimum.
coef_step = self.coef - self.coef_old
check = np.max(np.abs(coef_step) / np.maximum(1, np.abs(self.coef_old)))

## NewtonSolver.check_convergence#assign:check {lead}
1. Criterion: maximum |gradient| <= tol
   The gradient was already updated in line_search()

## NewtonSolver.check_convergence#assign:d2 {lead}
2. Criterion: For Newton decrement d, check 1/2 * d^2 <= tol
      d = sqrt(grad @ hessian^-1 @ grad)
        = sqrt(coef_newton @ hessian @ coef_newton)
   See Boyd, Vanderberghe (2009) "Convex Optimization" Chapter 9.5.1.

## NewtonSolver.finalize {doc}
Finalize the solvers results.

        Some solvers may need this, others not.
        

## NewtonSolver.solve {doc}
Solve the optimization problem.

        This is the main routine.

        Order of calls:
            self.setup()
            while iteration:
                self.update_gradient_hessian()
                self.inner_solve()
                self.line_search()
                self.check_convergence()
            self.finalize()

        Returns
        -------
        coef : ndarray of shape (n_dof,), (n_classes, n_dof) or (n_classes * n_dof,)
            Solution of the optimization problem.
        

## NewtonSolver.solve#call:self.setup {lead}
setup usually:
  - initializes self.coef if needed
  - initializes and calculates self.raw_predictions, self.loss_value

## NewtonSolver.solve#while:self.iteration <= self.max_iter and not self.converged/assign:self.use_fallback_lbfgs_solve {trail}
Fallback solver.

## NewtonSolver.solve#while:self.iteration <= self.max_iter and not self.converged/call:self.update_gradient_hessian {lead}
1. Update Hessian and gradient

## NewtonSolver.solve#while:self.iteration <= self.max_iter and not self.converged/call:self.inner_solve {lead~1}
TODO:
if iteration == 1:
We might stop early, e.g. we already are close to the optimum,
usually detected by zero gradients at this stage.

## NewtonSolver.solve#while:self.iteration <= self.max_iter and not self.converged/call:self.inner_solve {lead~2}
2. Inner solver
   Calculate Newton step/direction
   This usually sets self.coef_newton and self.gradient_times_newton.

## NewtonSolver.solve#while:self.iteration <= self.max_iter and not self.converged/call:self.line_search {lead}
3. Backtracking line search
   This usually sets self.coef_old, self.coef, self.loss_value_old
   self.loss_value, self.gradient_old, self.gradient,
   self.raw_prediction.

## NewtonSolver.solve#while:self.iteration <= self.max_iter and not self.converged/call:self.check_convergence {lead}
4. Check convergence
   Sets self.converged.

## NewtonSolver.solve#while:self.iteration <= self.max_iter and not self.converged/assign:self.iteration {lead}
5. Next iteration

## NewtonSolver.solve#if:not self.converged/if:self.use_fallback_lbfgs_solve/call:self.fallback_lbfgs_solve {lead}
Note: The fallback solver circumvents check_convergence and relies on
the convergence checks of lbfgs instead. Enough warnings have been
raised on the way.

## NewtonCholeskySolver {doc}
Cholesky based Newton solver.

    Inner solver for finding the Newton step H w_newton = -g uses Cholesky based linear
    solver.
    

## NewtonCholeskySolver.update_gradient_hessian#assign:_, _, self.hessian_warning/arg:raw_prediction {trail}
this was updated in line_search

## NewtonCholeskySolver.inner_solve#try/except:(np.linalg.LinAlgError, scipy.linalg.LinAlgWarning)/if:self.verbose {lead}
Possible causes:
1. hess_pointwise is negative. But this is already taken care in
   LinearModelLoss.gradient_hessian.
2. X is singular or ill-conditioned
   This might be the most probable cause.

There are many possible ways to deal with this situation. Most of them
add, explicitly or implicitly, a matrix to the hessian to make it
positive definite, confer to Chapter 3.4 of Nocedal & Wright 2nd ed.
Instead, we resort to lbfgs.
