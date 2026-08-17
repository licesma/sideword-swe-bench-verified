---
style: numpy
---

## <module> {doc}

Benchmarks of Non-Negative Matrix Factorization


## <module> {lead}
Authors: Tom Dupre la Tour (benchmark)
         Chih-Jen Linn (original projected gradient NMF implementation)
         Anthony Di Franco (projected gradient, Python and NumPy port)
License: BSD 3 clause

## _norm {lead}
\##################
Start of _PGNMF #
\##################
This class implements a projected gradient solver for the NMF.
The projected gradient solver was removed from scikit-learn in version 0.19,
and a simplified copy is used here for comparison purpose only.
It is not tested, and it may change or disappear without notice.

## _norm {doc}
Dot product-based Euclidean norm implementation
    See: http://fseoane.net/blog/2011/computing-the-vector-norm/
    

## _nls_subproblem {doc}
Non-negative least square solver
    Solves a non-negative least squares subproblem using the projected
    gradient descent algorithm.
    Parameters
    ----------
    X : array-like, shape (n_samples, n_features)
        Constant matrix.
    W : array-like, shape (n_samples, n_components)
        Constant matrix.
    H : array-like, shape (n_components, n_features)
        Initial guess for the solution.
    tol : float
        Tolerance of the stopping condition.
    max_iter : int
        Maximum number of iterations before timing out.
    alpha : double, default: 0.
        Constant that multiplies the regularization terms. Set it to zero to
        have no regularization.
    l1_ratio : double, default: 0.
        The regularization mixing parameter, with 0 <= l1_ratio <= 1.
        For l1_ratio = 0 the penalty is an L2 penalty.
        For l1_ratio = 1 it is an L1 penalty.
        For 0 < l1_ratio < 1, the penalty is a combination of L1 and L2.
    sigma : float
        Constant used in the sufficient decrease condition checked by the line
        search.  Smaller values lead to a looser sufficient decrease condition,
        thus reducing the time taken by the line search, but potentially
        increasing the number of iterations of the projected gradient
        procedure. 0.01 is a commonly used value in the optimization
        literature.
    beta : float
        Factor by which the step size is decreased (resp. increased) until
        (resp. as long as) the sufficient decrease condition is satisfied.
        Larger values allow to find a better step size but lead to longer line
        search. 0.1 is a commonly used value in the optimization literature.
    Returns
    -------
    H : array-like, shape (n_components, n_features)
        Solution to the non-negative least squares problem.
    grad : array-like, shape (n_components, n_features)
        The gradient.
    n_iter : int
        The number of iterations done by the algorithm.
    References
    ----------
    C.-J. Lin. Projected gradient methods for non-negative matrix
    factorization. Neural Computation, 19(2007), 2756-2779.
    https://www.csie.ntu.edu.tw/~cjlin/nmf/
    

## _nls_subproblem#assign:gamma {lead}
values justified in the paper (alpha is renamed gamma)

## _nls_subproblem#for:n_iter in range(1, max_iter + 1)/if:_norm(grad * np.logical_or(grad < 0, H > 0)) < tol {lead}
The following multiplication with a boolean array is more than twice
as fast as indexing into grad.

## _nls_subproblem#for:n_iter in range(1, max_iter + 1)/for:inner_iter in range(20)/assign:Hn~1 {lead}
Gradient step.

## _nls_subproblem#for:n_iter in range(1, max_iter + 1)/for:inner_iter in range(20)/assign:Hn~2 {lead}
Projection step.

## _fit_projected_gradient#assign:tolW {lead}
max(0.001, tol) to force alternating minimizations of W and H

## _fit_projected_gradient#for:n_iter in range(1, max_iter + 1)/assign:proj_grad_W {lead}
stopping condition as discussed in paper

## _fit_projected_gradient#for:n_iter in range(1, max_iter + 1)/assign:Wt, gradWt, iterW {lead}
update W

## _fit_projected_gradient#for:n_iter in range(1, max_iter + 1)/assign:H, gradH, iterH {lead}
update H

## _fit_projected_gradient#assign:H[H == 0] {trail}
fix up negative zeros

## _PGNMF {doc}
Non-Negative Matrix Factorization (NMF) with projected gradient solver.

    This class is private and for comparison purpose only.
    It may change or disappear without notice.

    

## _PGNMF._fit_transform#if:self.init == "custom" and update_H {lead}
check W and H, or initialize them

## _PGNMF._fit_transform#if:update_H {trail}
fit_transform

## _PGNMF._fit_transform#if:update_H/else {trail}
transform

## plot_results {lead}
\################
End of _PGNMF #
\################

## bench_one#decorator:mem.cache {lead}
use joblib to cache the results.
X_shape is specified in arguments for avoiding hashing X

## run_bench#for:name, clf_type, iter_range, clf_params in clfs/for:rs, init in enumerate(("nndsvd", "nndsvdar", "random"))/for:max_iter in iter_range/call:print {lead}
print("loss: %.6f, time: %.3f sec" % (this_loss, duration))

## run_bench#assign:results_df {lead}
Use a panda dataframe to organize the results

## run_bench#call:plot_results {lead}
plot the results

## plot_name {lead}
first benchmark on 20 newsgroup dataset: sparse, shape(11314, 39116)

## <module>#if:__name__ == "__main__"/assign:plot_name~2 {lead}
second benchmark on Olivetti faces dataset: dense, shape(400, 4096)
