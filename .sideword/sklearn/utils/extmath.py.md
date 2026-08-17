---
style: numpy
---

## <module> {doc}

Extended math utilities.


## <module> {lead}
Authors: Gael Varoquaux
         Alexandre Gramfort
         Alexandre T. Passos
         Olivier Grisel
         Lars Buitinck
         Stefan van der Walt
         Kyle Kastner
         Giorgio Patrini
License: BSD 3 clause

## squared_norm {doc}
Squared Euclidean or Frobenius norm of x.

    Faster than norm(x) ** 2.

    Parameters
    ----------
    x : array-like
        The input array which could be either be a vector or a 2 dimensional array.

    Returns
    -------
    float
        The Euclidean norm when x is a vector, the Frobenius norm when x
        is a matrix (2-d array).
    

## row_norms {doc}
Row-wise (squared) Euclidean norm of X.

    Equivalent to np.sqrt((X * X).sum(axis=1)), but also supports sparse
    matrices and does not create an X.shape-sized temporary.

    Performs no input validation.

    Parameters
    ----------
    X : array-like
        The input array.
    squared : bool, default=False
        If True, return squared norms.

    Returns
    -------
    array-like
        The row-wise (squared) Euclidean norm of X.
    

## density {doc}
Compute density of a sparse vector.

    Parameters
    ----------
    w : array-like
        The sparse vector.
    **kwargs : keyword arguments
        Ignored.

        .. deprecated:: 1.2
            ``**kwargs`` were deprecated in version 1.2 and will be removed in
            1.4.

    Returns
    -------
    float
        The density of w, between 0 and 1.
    

## safe_sparse_dot {doc}
Dot product that handle the sparse matrix case correctly.

    Parameters
    ----------
    a : {ndarray, sparse matrix}
    b : {ndarray, sparse matrix}
    dense_output : bool, default=False
        When False, ``a`` and ``b`` both being sparse will yield sparse output.
        When True, output will always be a dense array.

    Returns
    -------
    dot_product : {ndarray, sparse matrix}
        Sparse if ``a`` and ``b`` are sparse and ``dense_output=False``.
    

## safe_sparse_dot#if:a.ndim > 2 or b.ndim > 2/if:sparse.issparse(a)/assign:b_ {lead}
sparse is always 2D. Implies b is 3D+
[i, j] @ [k, ..., l, m, n] -> [i, k, ..., l, n]

## safe_sparse_dot#if:a.ndim > 2 or b.ndim > 2/if:sparse.issparse(a)/elif:sparse.issparse(b)/assign:a_2d {lead}
sparse is always 2D. Implies a is 3D+
[k, ..., l, m] @ [i, j] -> [k, ..., l, j]

## randomized_range_finder {doc}
Compute an orthonormal matrix whose range approximates the range of A.

    Parameters
    ----------
    A : 2D array
        The input data matrix.

    size : int
        Size of the return array.

    n_iter : int
        Number of power iterations used to stabilize the result.

    power_iteration_normalizer : {'auto', 'QR', 'LU', 'none'}, default='auto'
        Whether the power iterations are normalized with step-by-step
        QR factorization (the slowest but most accurate), 'none'
        (the fastest but numerically unstable when `n_iter` is large, e.g.
        typically 5 or larger), or 'LU' factorization (numerically stable
        but can lose slightly in accuracy). The 'auto' mode applies no
        normalization if `n_iter` <= 2 and switches to LU otherwise.

        .. versionadded:: 0.18

    random_state : int, RandomState instance or None, default=None
        The seed of the pseudo random number generator to use when shuffling
        the data, i.e. getting the random vectors to initialize the algorithm.
        Pass an int for reproducible results across multiple function calls.
        See :term:`Glossary <random_state>`.

    Returns
    -------
    Q : ndarray
        A (size x size) projection matrix, the range of which
        approximates well the range of the input matrix A.

    Notes
    -----

    Follows Algorithm 4.3 of
    :arxiv:`"Finding structure with randomness:
    Stochastic algorithms for constructing approximate matrix decompositions"
    <0909.4061>`
    Halko, et al. (2009)

    An implementation of a randomized algorithm for principal component
    analysis
    A. Szlam et al. 2014
    

## randomized_range_finder#assign:Q {lead}
Generating normal random vectors with shape: (A.shape[1], size)

## randomized_range_finder#if:hasattr(A, "dtype") and A.dtype.kind == "f"/assign:Q {lead}
Ensure f32 is preserved as f32

## randomized_range_finder#if:power_iteration_normalizer == "auto" {lead}
Deal with "auto" mode

## randomized_range_finder#for:i in range(n_iter) {lead}
Perform power iterations with Q to further 'imprint' the top
singular vectors of A in Q

## randomized_range_finder#assign:Q, _ {lead}
Sample the range of A using by linear projection of Q
Extract an orthonormal basis

## randomized_svd#if:n_iter == "auto"/assign:n_iter {lead}
Checks if the number of iterations is explicitly specified
Adjust n_iter. 7 was found a good compromise for PCA. See #5299

## randomized_svd#if:transpose~1/assign:M {lead}
this implementation is a bit faster with smaller shape[1]

## randomized_svd#assign:B {lead}
project M to the (k + p) dimensional space using the basis vectors

## randomized_svd#assign:Uhat, s, Vt {lead}
compute the SVD on the thin matrix: (k + p) wide

## randomized_svd#if:flip_sign/if:not transpose/else/assign:U, Vt {lead}
In case of transpose u_based_decision=false
to actually flip based on u and not v.

## randomized_svd#if:transpose~2/return {lead}
transpose back the results according to the input convention

## _randomized_eigsh {doc}
Computes a truncated eigendecomposition using randomized methods

    This method solves the fixed-rank approximation problem described in the
    Halko et al paper.

    The choice of which components to select can be tuned with the `selection`
    parameter.

    .. versionadded:: 0.24

    Parameters
    ----------
    M : ndarray or sparse matrix
        Matrix to decompose, it should be real symmetric square or complex
        hermitian

    n_components : int
        Number of eigenvalues and vectors to extract.

    n_oversamples : int, default=10
        Additional number of random vectors to sample the range of M so as
        to ensure proper conditioning. The total number of random vectors
        used to find the range of M is n_components + n_oversamples. Smaller
        number can improve speed but can negatively impact the quality of
        approximation of eigenvectors and eigenvalues. Users might wish
        to increase this parameter up to `2*k - n_components` where k is the
        effective rank, for large matrices, noisy problems, matrices with
        slowly decaying spectrums, or to increase precision accuracy. See Halko
        et al (pages 5, 23 and 26).

    n_iter : int or 'auto', default='auto'
        Number of power iterations. It can be used to deal with very noisy
        problems. When 'auto', it is set to 4, unless `n_components` is small
        (< .1 * min(X.shape)) in which case `n_iter` is set to 7.
        This improves precision with few components. Note that in general
        users should rather increase `n_oversamples` before increasing `n_iter`
        as the principle of the randomized method is to avoid usage of these
        more costly power iterations steps. When `n_components` is equal
        or greater to the effective matrix rank and the spectrum does not
        present a slow decay, `n_iter=0` or `1` should even work fine in theory
        (see Halko et al paper, page 9).

    power_iteration_normalizer : {'auto', 'QR', 'LU', 'none'}, default='auto'
        Whether the power iterations are normalized with step-by-step
        QR factorization (the slowest but most accurate), 'none'
        (the fastest but numerically unstable when `n_iter` is large, e.g.
        typically 5 or larger), or 'LU' factorization (numerically stable
        but can lose slightly in accuracy). The 'auto' mode applies no
        normalization if `n_iter` <= 2 and switches to LU otherwise.

    selection : {'value', 'module'}, default='module'
        Strategy used to select the n components. When `selection` is `'value'`
        (not yet implemented, will become the default when implemented), the
        components corresponding to the n largest eigenvalues are returned.
        When `selection` is `'module'`, the components corresponding to the n
        eigenvalues with largest modules are returned.

    random_state : int, RandomState instance, default=None
        The seed of the pseudo random number generator to use when shuffling
        the data, i.e. getting the random vectors to initialize the algorithm.
        Pass an int for reproducible results across multiple function calls.
        See :term:`Glossary <random_state>`.

    Notes
    -----
    This algorithm finds a (usually very good) approximate truncated
    eigendecomposition using randomized methods to speed up the computations.

    This method is particularly fast on large matrices on which
    you wish to extract only a small number of components. In order to
    obtain further speed up, `n_iter` can be set <=2 (at the cost of
    loss of precision). To increase the precision it is recommended to
    increase `n_oversamples`, up to `2*k-n_components` where k is the
    effective rank. Usually, `n_components` is chosen to be greater than k
    so increasing `n_oversamples` up to `n_components` should be enough.

    Strategy 'value': not implemented yet.
    Algorithms 5.3, 5.4 and 5.5 in the Halko et al paper should provide good
    condidates for a future implementation.

    Strategy 'module':
    The principle is that for diagonalizable matrices, the singular values and
    eigenvalues are related: if t is an eigenvalue of A, then :math:`|t|` is a
    singular value of A. This method relies on a randomized SVD to find the n
    singular components corresponding to the n singular values with largest
    modules, and then uses the signs of the singular vectors to find the true
    sign of t: if the sign of left and right singular vectors are different
    then the corresponding eigenvalue is negative.

    Returns
    -------
    eigvals : 1D array of shape (n_components,) containing the `n_components`
        eigenvalues selected (see ``selection`` parameter).
    eigvecs : 2D array of shape (M.shape[0], n_components) containing the
        `n_components` eigenvectors corresponding to the `eigvals`, in the
        corresponding order. Note that this follows the `scipy.linalg.eigh`
        convention.

    See Also
    --------
    :func:`randomized_svd`

    References
    ----------
    * :arxiv:`"Finding structure with randomness:
      Stochastic algorithms for constructing approximate matrix decompositions"
      (Algorithm 4.3 for strategy 'module') <0909.4061>`
      Halko, et al. (2009)
    

## _randomized_eigsh#if:selection == "value"/raise:NotImplementedError {lead}
to do : an algorithm can be found in the Halko et al reference

## _randomized_eigsh#if:selection == "value"/elif:selection == "module"/assign:U, S, Vt {lead}
Note: no need for deterministic U and Vt (flip_sign=True),
as we only use the dot product UVt afterwards

## _randomized_eigsh#if:selection == "value"/elif:selection == "module"/assign:diag_VtU {lead}
Conversion of Singular values into Eigenvalues:
For any eigenvalue t, the corresponding singular value is |t|.
So if there is a negative eigenvalue t, the corresponding singular
value will be -t, and the left (U) and right (V) singular vectors
will have opposite signs.
Fastest way: see <https://stackoverflow.com/a/61974002/7262247>

## weighted_mode#assign:scores/arg:np.ravel(a)/arg:a {trail}
get ALL unique values

## cartesian#if:out is None/assign:dtype/arg:*arrays {trail}
find the most permissive dtype

## svd_flip {doc}
Sign correction to ensure deterministic output from SVD.

    Adjusts the columns of u and the rows of v such that the loadings in the
    columns in u that are largest in absolute value are always positive.

    Parameters
    ----------
    u : ndarray
        Parameters u and v are the output of `linalg.svd` or
        :func:`~sklearn.utils.extmath.randomized_svd`, with matching inner
        dimensions so one can compute `np.dot(u * s, v)`.

    v : ndarray
        Parameters u and v are the output of `linalg.svd` or
        :func:`~sklearn.utils.extmath.randomized_svd`, with matching inner
        dimensions so one can compute `np.dot(u * s, v)`.
        The input v should really be called vt to be consistent with scipy's
        output.

    u_based_decision : bool, default=True
        If True, use the columns of u as the basis for sign flipping.
        Otherwise, use the rows of v. The choice of which variable to base the
        decision on is generally algorithm dependent.

    Returns
    -------
    u_adjusted : ndarray
        Array u with adjusted columns and the same dimensions as u.

    v_adjusted : ndarray
        Array v with adjusted rows and the same dimensions as v.
    

## svd_flip#if:u_based_decision/assign:max_abs_cols {lead}
columns of u, rows of v

## svd_flip#if:u_based_decision/else/assign:max_abs_rows {lead}
rows of v, columns of u

## log_logistic {doc}
Compute the log of the logistic function, ``log(1 / (1 + e ** -x))``.

    This implementation is numerically stable because it splits positive and
    negative values::

        -log(1 + exp(-x_i))     if x_i > 0
        x_i - log(1 + exp(x_i)) if x_i <= 0

    For the ordinary logistic function, use ``scipy.special.expit``.

    Parameters
    ----------
    X : array-like of shape (M, N) or (M,)
        Argument to the logistic function.

    out : array-like of shape (M, N) or (M,), default=None
        Preallocated output array.

    Returns
    -------
    out : ndarray of shape (M, N) or (M,)
        Log of the logistic function evaluated at every point in x.

    Notes
    -----
    See the blog post describing this implementation:
    http://fa.bianp.net/blog/2013/numerical-optimizers-for-logistic-regression/
    

## softmax {doc}

    Calculate the softmax function.

    The softmax function is calculated by
    np.exp(X) / np.sum(np.exp(X), axis=1)

    This will cause overflow when large values are exponentiated.
    Hence the largest value in each row is subtracted from each data
    point to prevent this.

    Parameters
    ----------
    X : array-like of float of shape (M, N)
        Argument to the logistic function.

    copy : bool, default=True
        Copy X or not.

    Returns
    -------
    out : ndarray of shape (M, N)
        Softmax function evaluated at every point in x.
    

## softmax#if:xp.__name__ in {"numpy", "numpy.array_api"}/call:np.exp {lead}
optimization for NumPy arrays

## softmax#if:xp.__name__ in {"numpy", "numpy.array_api"}/else/assign:X {lead}
array_api does not have `out=`

## make_nonnegative {doc}
Ensure `X.min()` >= `min_value`.

    Parameters
    ----------
    X : array-like
        The matrix to make non-negative.
    min_value : float, default=0
        The threshold value.

    Returns
    -------
    array-like
        The thresholded array.

    Raises
    ------
    ValueError
        When X is sparse.
    

## _safe_accumulator_op {lead}
Use at least float64 for the accumulating functions to avoid precision issue
see https://github.com/numpy/numpy/issues/9393. The float64 is also retained
as it is in case the float overflows

## _safe_accumulator_op {doc}

    This function provides numpy accumulator functions with a float64 dtype
    when used on a floating point input. This prevents accumulator overflow on
    smaller floating point dtypes.

    Parameters
    ----------
    op : function
        A numpy accumulator function such as np.mean or np.sum.
    x : ndarray
        A numpy array to apply the accumulator function.
    *args : positional arguments
        Positional arguments passed to the accumulator function after the
        input x.
    **kwargs : keyword arguments
        Keyword arguments passed to the accumulator function.

    Returns
    -------
    result
        The output of the accumulator function passed to this function.
    

## _incremental_mean_and_var {doc}
Calculate mean update and a Youngs and Cramer variance update.

    If sample_weight is given, the weighted mean and variance is computed.

    Update a given mean and (possibly) variance according to new data given
    in X. last_mean is always required to compute the new mean.
    If last_variance is None, no variance is computed and None return for
    updated_variance.

    From the paper "Algorithms for computing the sample variance: analysis and
    recommendations", by Chan, Golub, and LeVeque.

    Parameters
    ----------
    X : array-like of shape (n_samples, n_features)
        Data to use for variance update.

    last_mean : array-like of shape (n_features,)

    last_variance : array-like of shape (n_features,)

    last_sample_count : array-like of shape (n_features,)
        The number of samples encountered until now if sample_weight is None.
        If sample_weight is not None, this is the sum of sample_weight
        encountered.

    sample_weight : array-like of shape (n_samples,) or None
        Sample weights. If None, compute the unweighted mean/variance.

    Returns
    -------
    updated_mean : ndarray of shape (n_features,)

    updated_variance : ndarray of shape (n_features,)
        None if last_variance was None.

    updated_sample_count : ndarray of shape (n_features,)

    Notes
    -----
    NaNs are ignored during the algorithm.

    References
    ----------
    T. Chan, G. Golub, R. LeVeque. Algorithms for computing the sample
        variance: recommendations, The American Statistician, Vol. 37, No. 3,
        pp. 242-247

    Also, see the sparse implementation of this in
    `utils.sparsefuncs.incr_mean_variance_axis` and
    `utils.sparsefuncs_fast.incr_mean_variance_axis0`
    

## _incremental_mean_and_var#assign:last_sum {lead}
old = stats until now
new = the current increment
updated = the aggregated stats

## _incremental_mean_and_var#if:sample_weight is not None/assign:new_sum {lead}
equivalent to np.nansum(X * sample_weight, axis=0)
safer because np.float64(X*W) != np.float64(X)*np.float64(W)

## _incremental_mean_and_var#if:last_variance is None/else/if:sample_weight is not None/assign:correction {lead}
equivalent to np.nansum((X-T)**2 * sample_weight, axis=0)
safer because np.float64(X*W) != np.float64(X)*np.float64(W)

## _incremental_mean_and_var#if:last_variance is None/else/assign:new_unnormalized_variance {lead}
correction term of the corrected 2 pass algorithm.
See "Algorithms for computing the sample variance: analysis
and recommendations", by Chan, Golub, and LeVeque.

## _deterministic_vector_sign_flip {doc}
Modify the sign of vectors for reproducibility.

    Flips the sign of elements of all the vectors (rows of u) such that
    the absolute maximum element of each vector is positive.

    Parameters
    ----------
    u : ndarray
        Array with vectors as its rows.

    Returns
    -------
    u_flipped : ndarray with same shape as u
        Array with the sign flipped vectors as its rows.
    

## stable_cumsum {doc}
Use high precision for cumsum and check that final value matches sum.

    Warns if the final cumulative sum does not match the sum (up to the chosen
    tolerance).

    Parameters
    ----------
    arr : array-like
        To be cumulatively summed as flat.
    axis : int, default=None
        Axis along which the cumulative sum is computed.
        The default (None) is to compute the cumsum over the flattened array.
    rtol : float, default=1e-05
        Relative tolerance, see ``np.allclose``.
    atol : float, default=1e-08
        Absolute tolerance, see ``np.allclose``.

    Returns
    -------
    out : ndarray
        Array with the cumulative sums along the chosen axis.
    
