---
style: numpy
---

## <module> {doc}
 Non-negative matrix factorization


## <module> {lead}
Author: Vlad Niculae
        Lars Buitinck
        Mathieu Blondel <mathieu@mblondel.org>
        Tom Dupre la Tour
License: BSD 3 clause

## norm {doc}
Dot product-based Euclidean norm implementation

    See: http://fseoane.net/blog/2011/computing-the-vector-norm/

    Parameters
    ----------
    x : array-like
        Vector for which to compute the norm
    

## trace_dot {doc}
Trace of np.dot(X, Y.T).

    Parameters
    ----------
    X : array-like
        First matrix
    Y : array-like
        Second matrix
    

## _beta_divergence {doc}
Compute the beta-divergence of X and dot(W, H).

    Parameters
    ----------
    X : float or array-like, shape (n_samples, n_features)

    W : float or dense array-like, shape (n_samples, n_components)

    H : float or dense array-like, shape (n_components, n_features)

    beta : float, string in {'frobenius', 'kullback-leibler', 'itakura-saito'}
        Parameter of the beta-divergence.
        If beta == 2, this is half the Frobenius *squared* norm.
        If beta == 1, this is the generalized Kullback-Leibler divergence.
        If beta == 0, this is the Itakura-Saito divergence.
        Else, this is the general beta-divergence.

    square_root : boolean, default False
        If True, return np.sqrt(2 * res)
        For beta == 2, it corresponds to the Frobenius norm.

    Returns
    -------
        res : float
            Beta divergence of X and np.dot(X, H)
    

## _beta_divergence#if:not sp.issparse(X) {lead}
The method can be called with scalars

## _beta_divergence#if:beta == 2 {lead}
Frobenius norm

## _beta_divergence#if:beta == 2/if:sp.issparse(X) {lead}
Avoid the creation of the dense np.dot(W, H) if X is sparse.

## _beta_divergence#if:sp.issparse(X)/assign:WH_data {lead}
compute np.dot(W, H) only where X is nonzero

## _beta_divergence#assign:indices {lead}
do not affect the zeros: here 0 ** (-1) = 0 and not infinity

## _beta_divergence#assign:WH_data[WH_data == 0] {lead}
used to avoid division by zero

## _beta_divergence#if:beta == 1 {lead}
generalized Kullback-Leibler divergence

## _beta_divergence#if:beta == 1/assign:sum_WH {lead}
fast and memory efficient computation of np.sum(np.dot(W, H))

## _beta_divergence#if:beta == 1/assign:div {lead}
computes np.sum(X * log(X / WH)) only where X is nonzero

## _beta_divergence#if:beta == 1/assign:res~2 {lead}
add full np.sum(np.dot(W, H)) - np.sum(X)

## _beta_divergence#if:beta == 1/elif:beta == 0 {lead}
Itakura-Saito divergence

## _beta_divergence#if:beta == 1/else {lead}
beta-divergence, beta not in (0, 1, 2)

## _beta_divergence#if:beta == 1/else/if:sp.issparse(X)/assign:sum_WH_beta {lead}
slow loop, but memory efficient computation of :
np.sum(np.dot(W, H) ** beta)

## _special_sparse_dot {doc}
Computes np.dot(W, H), only where X is non zero.

## _compute_regularization {doc}
Compute L1 and L2 regularization coefficients for W and H

## _check_string_param#if:solver != 'mu' and beta_loss not in (2, 'frobenius') {lead}
'mu' is the only solver that handles other beta losses than 'frobenius'

## _beta_loss_to_float {doc}
Convert string beta_loss to float

## _initialize_nmf {doc}
Algorithms for NMF initialization.

    Computes an initial guess for the non-negative
    rank k matrix approximation for X: X = WH

    Parameters
    ----------
    X : array-like, shape (n_samples, n_features)
        The data matrix to be decomposed.

    n_components : integer
        The number of components desired in the approximation.

    init :  None | 'random' | 'nndsvd' | 'nndsvda' | 'nndsvdar'
        Method used to initialize the procedure.
        Default: None.
        Valid options:

        - None: 'nndsvd' if n_components <= min(n_samples, n_features),
            otherwise 'random'.

        - 'random': non-negative random matrices, scaled with:
            sqrt(X.mean() / n_components)

        - 'nndsvd': Nonnegative Double Singular Value Decomposition (NNDSVD)
            initialization (better for sparseness)

        - 'nndsvda': NNDSVD with zeros filled with the average of X
            (better when sparsity is not desired)

        - 'nndsvdar': NNDSVD with zeros filled with small random values
            (generally faster, less accurate alternative to NNDSVDa
            for when sparsity is not desired)

        - 'custom': use custom matrices W and H

    eps : float
        Truncate all values less then this in output to zero.

    random_state : int, RandomState instance or None, optional, default: None
        If int, random_state is the seed used by the random number generator;
        If RandomState instance, random_state is the random number generator;
        If None, the random number generator is the RandomState instance used
        by `np.random`. Used when ``random`` == 'nndsvdar' or 'random'.

    Returns
    -------
    W : array-like, shape (n_samples, n_components)
        Initial guesses for solving X ~= WH

    H : array-like, shape (n_components, n_features)
        Initial guesses for solving X ~= WH

    References
    ----------
    C. Boutsidis, E. Gallopoulos: SVD based initialization: A head start for
    nonnegative matrix factorization - Pattern Recognition, 2008
    http://tinyurl.com/nndsvd
    

## _initialize_nmf#if:init == 'random' {lead}
Random initialization

## _initialize_nmf#if:init == 'random'/call:np.abs~1 {lead}
we do not write np.abs(H, out=H) to stay compatible with
numpy 1.5 and earlier where the 'out' keyword is not
supported as a kwarg on ufuncs

## _initialize_nmf#assign:U, S, V {lead}
NNDSVD initialization

## _initialize_nmf#assign:W[:, 0] {lead}
The leading singular triplet is non-negative
so it can be used as is for initialization.

## _initialize_nmf#for:j in range(1, n_components)/assign:x_p, y_p {lead}
extract positive and negative parts of column vectors

## _initialize_nmf#for:j in range(1, n_components)/assign:x_p_nrm, y_p_nrm {lead}
and their norms

## _initialize_nmf#for:j in range(1, n_components)/if:m_p > m_n {lead}
choose update

## _update_coordinate_descent {doc}
Helper function for _fit_coordinate_descent

    Update W to minimize the objective function, iterating once over all
    coordinates. By symmetry, to update H, one can call
    _update_coordinate_descent(X.T, Ht, W, ...)

    

## _update_coordinate_descent#if:l2_reg != 0. {lead}
L2 regularization corresponds to increase of the diagonal of HHt

## _update_coordinate_descent#if:l2_reg != 0./assign:HHt.flat[::n_components + 1] {lead}
adds l2_reg only on the diagonal

## _update_coordinate_descent#if:l1_reg != 0. {lead}
L1 regularization corresponds to decrease of each element of XHt

## _update_coordinate_descent#assign:permutation {lead}
The following seems to be required on 64-bit Windows w/ Python 3.5.

## _fit_coordinate_descent {doc}
Compute Non-negative Matrix Factorization (NMF) with Coordinate Descent

    The objective function is minimized with an alternating minimization of W
    and H. Each minimization is done with a cyclic (up to a permutation of the
    features) Coordinate Descent.

    Parameters
    ----------
    X : array-like, shape (n_samples, n_features)
        Constant matrix.

    W : array-like, shape (n_samples, n_components)
        Initial guess for the solution.

    H : array-like, shape (n_components, n_features)
        Initial guess for the solution.

    tol : float, default: 1e-4
        Tolerance of the stopping condition.

    max_iter : integer, default: 200
        Maximum number of iterations before timing out.

    l1_reg_W : double, default: 0.
        L1 regularization parameter for W.

    l1_reg_H : double, default: 0.
        L1 regularization parameter for H.

    l2_reg_W : double, default: 0.
        L2 regularization parameter for W.

    l2_reg_H : double, default: 0.
        L2 regularization parameter for H.

    update_H : boolean, default: True
        Set to True, both W and H will be estimated from initial guesses.
        Set to False, only W will be estimated.

    verbose : integer, default: 0
        The verbosity level.

    shuffle : boolean, default: False
        If true, randomize the order of coordinates in the CD solver.

    random_state : int, RandomState instance or None, optional, default: None
        If int, random_state is the seed used by the random number generator;
        If RandomState instance, random_state is the random number generator;
        If None, the random number generator is the RandomState instance used
        by `np.random`.

    Returns
    -------
    W : array-like, shape (n_samples, n_components)
        Solution to the non-negative least squares problem.

    H : array-like, shape (n_components, n_features)
        Solution to the non-negative least squares problem.

    n_iter : int
        The number of iterations done by the algorithm.

    References
    ----------
    Cichocki, Andrzej, and Phan, Anh-Huy. "Fast local algorithms for
    large scale nonnegative matrix and tensor factorizations."
    IEICE transactions on fundamentals of electronics, communications and
    computer sciences 92.3: 708-721, 2009.
    

## _fit_coordinate_descent#assign:Ht {lead}
so W and Ht are both in C order in memory

## _fit_coordinate_descent#for:n_iter in range(max_iter)/assign:violation~2 {lead}
Update W

## _fit_coordinate_descent#for:n_iter in range(max_iter)/if:update_H {lead}
Update H

## _multiplicative_update_w {doc}
update W in Multiplicative Update NMF

## _multiplicative_update_w#if:beta_loss == 2/if:XHt is None {lead}
Numerator

## _multiplicative_update_w#if:beta_loss == 2/if:update_H/assign:numerator {lead}
avoid a copy of XHt, which will be re-computed (update_H=True)

## _multiplicative_update_w#if:beta_loss == 2/if:update_H/else/assign:numerator {lead}
preserve the XHt, which is not re-computed (update_H=False)

## _multiplicative_update_w#if:beta_loss == 2/if:HHt is None {lead}
Denominator

## _multiplicative_update_w#if:beta_loss == 2/else/assign:WH_safe_X {lead}
Numerator
if X is sparse, compute WH only where X is non zero

## _multiplicative_update_w#if:beta_loss == 2/else/if:sp.issparse(X)/else/assign:WH {lead}
copy used in the Denominator

## _multiplicative_update_w#if:beta_loss == 2/else/if:beta_loss - 2. < 0 {lead}
to avoid taking a negative power of zero

## _multiplicative_update_w#if:beta_loss == 2/else/if:beta_loss == 1~1/elif:beta_loss == 0/assign:WH_safe_X_data~1 {lead}
speeds up computation time
refer to /numpy/numpy/issues/9363

## _multiplicative_update_w#if:beta_loss == 2/else/if:beta_loss == 1~1/elif:beta_loss == 0/assign:WH_safe_X_data~3 {lead}
element-wise multiplication

## _multiplicative_update_w#if:beta_loss == 2/else/if:beta_loss == 1~1/else/assign:WH_safe_X_data~2 {lead}
element-wise multiplication

## _multiplicative_update_w#if:beta_loss == 2/else/assign:numerator {lead}
here numerator = dot(X * (dot(W, H) ** (beta_loss - 2)), H.T)

## _multiplicative_update_w#if:beta_loss == 2/else/if:beta_loss == 1~2 {lead}
Denominator

## _multiplicative_update_w#if:beta_loss == 2/else/if:beta_loss == 1~2/if:H_sum is None/assign:H_sum/arg:H {trail}
shape(n_components, )

## _multiplicative_update_w#if:beta_loss == 2/else/if:beta_loss == 1~2/else/if:sp.issparse(X) {lead}
computation of WHHt = dot(dot(W, H) ** beta_loss - 1, H.T)

## _multiplicative_update_w#if:beta_loss == 2/else/if:beta_loss == 1~2/else/if:sp.issparse(X)/assign:WHHt {lead}
memory efficient computation
(compute row by row, avoiding the dense matrix WH)

## _multiplicative_update_w#if:l1_reg_W > 0 {lead}
Add L1 and L2 regularization

## _multiplicative_update_w#if:gamma != 1 {lead}
gamma is in ]0, 1]

## _multiplicative_update_h {doc}
update H in Multiplicative Update NMF

## _multiplicative_update_h#if:beta_loss == 2/else/assign:WH_safe_X {lead}
Numerator

## _multiplicative_update_h#if:beta_loss == 2/else/if:sp.issparse(X)/else/assign:WH {lead}
copy used in the Denominator

## _multiplicative_update_h#if:beta_loss == 2/else/if:beta_loss - 2. < 0 {lead}
to avoid division by zero

## _multiplicative_update_h#if:beta_loss == 2/else/if:beta_loss == 1~1/elif:beta_loss == 0/assign:WH_safe_X_data~1 {lead}
speeds up computation time
refer to /numpy/numpy/issues/9363

## _multiplicative_update_h#if:beta_loss == 2/else/if:beta_loss == 1~1/elif:beta_loss == 0/assign:WH_safe_X_data~3 {lead}
element-wise multiplication

## _multiplicative_update_h#if:beta_loss == 2/else/if:beta_loss == 1~1/else/assign:WH_safe_X_data~2 {lead}
element-wise multiplication

## _multiplicative_update_h#if:beta_loss == 2/else/assign:numerator {lead}
here numerator = dot(W.T, (dot(W, H) ** (beta_loss - 2)) * X)

## _multiplicative_update_h#if:beta_loss == 2/else/if:beta_loss == 1~2 {lead}
Denominator

## _multiplicative_update_h#if:beta_loss == 2/else/if:beta_loss == 1~2/assign:W_sum/arg:W {trail}
shape(n_components, )

## _multiplicative_update_h#if:beta_loss == 2/else/if:beta_loss == 1~2/else {lead}
beta_loss not in (1, 2)

## _multiplicative_update_h#if:beta_loss == 2/else/if:beta_loss == 1~2/else/if:sp.issparse(X) {lead}
computation of WtWH = dot(W.T, dot(W, H) ** beta_loss - 1)

## _multiplicative_update_h#if:beta_loss == 2/else/if:beta_loss == 1~2/else/if:sp.issparse(X)/assign:WtWH {lead}
memory efficient computation
(compute column by column, avoiding the dense matrix WH)

## _multiplicative_update_h#if:l1_reg_H > 0 {lead}
Add L1 and L2 regularization

## _multiplicative_update_h#if:gamma != 1 {lead}
gamma is in ]0, 1]

## _fit_multiplicative_update {doc}
Compute Non-negative Matrix Factorization with Multiplicative Update

    The objective function is _beta_divergence(X, WH) and is minimized with an
    alternating minimization of W and H. Each minimization is done with a
    Multiplicative Update.

    Parameters
    ----------
    X : array-like, shape (n_samples, n_features)
        Constant input matrix.

    W : array-like, shape (n_samples, n_components)
        Initial guess for the solution.

    H : array-like, shape (n_components, n_features)
        Initial guess for the solution.

    beta_loss : float or string, default 'frobenius'
        String must be in {'frobenius', 'kullback-leibler', 'itakura-saito'}.
        Beta divergence to be minimized, measuring the distance between X
        and the dot product WH. Note that values different from 'frobenius'
        (or 2) and 'kullback-leibler' (or 1) lead to significantly slower
        fits. Note that for beta_loss <= 0 (or 'itakura-saito'), the input
        matrix X cannot contain zeros.

    max_iter : integer, default: 200
        Number of iterations.

    tol : float, default: 1e-4
        Tolerance of the stopping condition.

    l1_reg_W : double, default: 0.
        L1 regularization parameter for W.

    l1_reg_H : double, default: 0.
        L1 regularization parameter for H.

    l2_reg_W : double, default: 0.
        L2 regularization parameter for W.

    l2_reg_H : double, default: 0.
        L2 regularization parameter for H.

    update_H : boolean, default: True
        Set to True, both W and H will be estimated from initial guesses.
        Set to False, only W will be estimated.

    verbose : integer, default: 0
        The verbosity level.

    Returns
    -------
    W : array, shape (n_samples, n_components)
        Solution to the non-negative least squares problem.

    H : array, shape (n_components, n_features)
        Solution to the non-negative least squares problem.

    n_iter : int
        The number of iterations done by the algorithm.

    References
    ----------
    Fevotte, C., & Idier, J. (2011). Algorithms for nonnegative matrix
    factorization with the beta-divergence. Neural Computation, 23(9).
    

## _fit_multiplicative_update#if:beta_loss < 1 {lead}
gamma for Maximization-Minimization (MM) algorithm [Fevotte 2011]

## _fit_multiplicative_update#assign:error_at_init {lead}
used for the convergence criterion

## _fit_multiplicative_update#for:n_iter in range(1, max_iter + 1)/assign:delta_W, H_sum, HHt, XHt {lead}
update W
H_sum, HHt and XHt are saved and reused if not update_H

## _fit_multiplicative_update#for:n_iter in range(1, max_iter + 1)/if:beta_loss < 1 {lead}
necessary for stability with beta_loss < 1

## _fit_multiplicative_update#for:n_iter in range(1, max_iter + 1)/if:update_H {lead}
update H

## _fit_multiplicative_update#for:n_iter in range(1, max_iter + 1)/if:update_H/assign:H_sum, HHt, XHt {lead}
These values will be recomputed since H changed

## _fit_multiplicative_update#for:n_iter in range(1, max_iter + 1)/if:update_H/if:beta_loss <= 1 {lead}
necessary for stability with beta_loss < 1

## _fit_multiplicative_update#for:n_iter in range(1, max_iter + 1)/if:tol > 0 and n_iter % 10 == 0 {lead}
test convergence criterion every 10 iterations

## _fit_multiplicative_update#if:verbose and (tol == 0 or n_iter % 10 != 0) {lead}
do not print if we have already printed in the convergence test

## non_negative_factorization#if:init == 'custom' and update_H {lead}
check W and H, or initialize them

## non_negative_factorization#if:init == 'custom' and update_H/elif:not update_H/if:solver == 'mu' {lead}
'mu' solver should not be initialized by zeros

## NMF.fit_transform {doc}
Learn a NMF model for the data X and returns the transformed data.

        This is more efficient than calling fit followed by transform.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            Data matrix to be decomposed

        y : Ignored

        W : array-like, shape (n_samples, n_components)
            If init='custom', it is used as initial guess for the solution.

        H : array-like, shape (n_components, n_features)
            If init='custom', it is used as initial guess for the solution.

        Returns
        -------
        W : array, shape (n_samples, n_components)
            Transformed data.
        

## NMF.fit {doc}
Learn a NMF model for the data X.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            Data matrix to be decomposed

        y : Ignored

        Returns
        -------
        self
        

## NMF.transform {doc}
Transform the data X according to the fitted NMF model

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            Data matrix to be transformed by the model

        Returns
        -------
        W : array, shape (n_samples, n_components)
            Transformed data
        

## NMF.inverse_transform {doc}
Transform data back to its original space.

        Parameters
        ----------
        W : {array-like, sparse matrix}, shape (n_samples, n_components)
            Transformed data matrix

        Returns
        -------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            Data matrix of original shape

        .. versionadded:: 0.18
        
