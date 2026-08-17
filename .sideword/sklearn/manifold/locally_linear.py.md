---
style: numpy
---

## <module> {doc}
Locally Linear Embedding

## <module>#import:numpy {lead}
Author: Fabian Pedregosa -- <fabian.pedregosa@inria.fr>
        Jake Vanderplas  -- <vanderplas@astro.washington.edu>
License: BSD 3 clause (C) INRIA 2011

## barycenter_weights {doc}
Compute barycenter weights of X from Y along the first axis

    We estimate the weights to assign to each point in Y[i] to recover
    the point X[i]. The barycenter weights sum to 1.

    Parameters
    ----------
    X : array-like, shape (n_samples, n_dim)

    Z : array-like, shape (n_samples, n_neighbors, n_dim)

    reg : float, optional
        amount of regularization to add for the problem to be
        well-posed in the case of n_neighbors > n_dim

    Returns
    -------
    B : array-like, shape (n_samples, n_neighbors)

    Notes
    -----
    See developers note for more information.
    

## barycenter_weights#for:i, A in enumerate(Z.transpose(0, 2, 1)) {lead}
this might raise a LinalgError if G is singular and has trace
zero

## barycenter_weights#for:i, A in enumerate(Z.transpose(0, 2, 1))/assign:C {trail}
broadcasting

## barycenter_kneighbors_graph {doc}
Computes the barycenter weighted graph of k-Neighbors for points in X

    Parameters
    ----------
    X : {array-like, sparse matrix, BallTree, KDTree, NearestNeighbors}
        Sample data, shape = (n_samples, n_features), in the form of a
        numpy array, sparse array, precomputed tree, or NearestNeighbors
        object.

    n_neighbors : int
        Number of neighbors for each sample.

    reg : float, optional
        Amount of regularization when solving the least-squares
        problem. Only relevant if mode='barycenter'. If None, use the
        default.

    n_jobs : int, optional (default = 1)
        The number of parallel jobs to run for neighbors search.
        If ``-1``, then the number of jobs is set to the number of CPU cores.

    Returns
    -------
    A : sparse matrix in CSR format, shape = [n_samples, n_samples]
        A[i, j] is assigned the weight of edge that connects i to j.

    See also
    --------
    sklearn.neighbors.kneighbors_graph
    sklearn.neighbors.radius_neighbors_graph
    

## null_space {doc}

    Find the null space of a matrix M.

    Parameters
    ----------
    M : {array, matrix, sparse matrix, LinearOperator}
        Input covariance matrix: should be symmetric positive semi-definite

    k : integer
        Number of eigenvalues/vectors to return

    k_skip : integer, optional
        Number of low eigenvalues to skip.

    eigen_solver : string, {'auto', 'arpack', 'dense'}
        auto : algorithm will attempt to choose the best method for input data
        arpack : use arnoldi iteration in shift-invert mode.
                    For this method, M may be a dense matrix, sparse matrix,
                    or general linear operator.
                    Warning: ARPACK can be unstable for some problems.  It is
                    best to try several random seeds in order to check results.
        dense  : use standard dense matrix operations for the eigenvalue
                    decomposition.  For this method, M must be an array
                    or matrix type.  This method should be avoided for
                    large problems.

    tol : float, optional
        Tolerance for 'arpack' method.
        Not used if eigen_solver=='dense'.

    max_iter : int
        Maximum number of iterations for 'arpack' method.
        Not used if eigen_solver=='dense'

    random_state : int, RandomState instance or None, optional (default=None)
        If int, random_state is the seed used by the random number generator;
        If RandomState instance, random_state is the random number generator;
        If None, the random number generator is the RandomState instance used
        by `np.random`. Used when ``solver`` == 'arpack'.

    

## null_space#if:eigen_solver == 'arpack'/assign:v0 {lead}
initialize with [-1,1] as in ARPACK

## locally_linear_embedding {doc}
Perform a Locally Linear Embedding analysis on the data.

    Read more in the :ref:`User Guide <locally_linear_embedding>`.

    Parameters
    ----------
    X : {array-like, sparse matrix, BallTree, KDTree, NearestNeighbors}
        Sample data, shape = (n_samples, n_features), in the form of a
        numpy array, sparse array, precomputed tree, or NearestNeighbors
        object.

    n_neighbors : integer
        number of neighbors to consider for each point.

    n_components : integer
        number of coordinates for the manifold.

    reg : float
        regularization constant, multiplies the trace of the local covariance
        matrix of the distances.

    eigen_solver : string, {'auto', 'arpack', 'dense'}
        auto : algorithm will attempt to choose the best method for input data

        arpack : use arnoldi iteration in shift-invert mode.
                    For this method, M may be a dense matrix, sparse matrix,
                    or general linear operator.
                    Warning: ARPACK can be unstable for some problems.  It is
                    best to try several random seeds in order to check results.

        dense  : use standard dense matrix operations for the eigenvalue
                    decomposition.  For this method, M must be an array
                    or matrix type.  This method should be avoided for
                    large problems.

    tol : float, optional
        Tolerance for 'arpack' method
        Not used if eigen_solver=='dense'.

    max_iter : integer
        maximum number of iterations for the arpack solver.

    method : {'standard', 'hessian', 'modified', 'ltsa'}
        standard : use the standard locally linear embedding algorithm.
                   see reference [1]_
        hessian  : use the Hessian eigenmap method.  This method requires
                   n_neighbors > n_components * (1 + (n_components + 1) / 2.
                   see reference [2]_
        modified : use the modified locally linear embedding algorithm.
                   see reference [3]_
        ltsa     : use local tangent space alignment algorithm
                   see reference [4]_

    hessian_tol : float, optional
        Tolerance for Hessian eigenmapping method.
        Only used if method == 'hessian'

    modified_tol : float, optional
        Tolerance for modified LLE method.
        Only used if method == 'modified'

    random_state : int, RandomState instance or None, optional (default=None)
        If int, random_state is the seed used by the random number generator;
        If RandomState instance, random_state is the random number generator;
        If None, the random number generator is the RandomState instance used
        by `np.random`. Used when ``solver`` == 'arpack'.

    n_jobs : int, optional (default = 1)
        The number of parallel jobs to run for neighbors search.
        If ``-1``, then the number of jobs is set to the number of CPU cores.

    Returns
    -------
    Y : array-like, shape [n_samples, n_components]
        Embedding vectors.

    squared_error : float
        Reconstruction error for the embedding vectors. Equivalent to
        ``norm(Y - W Y, 'fro')**2``, where W are the reconstruction weights.

    References
    ----------

    .. [1] `Roweis, S. & Saul, L. Nonlinear dimensionality reduction
        by locally linear embedding.  Science 290:2323 (2000).`
    .. [2] `Donoho, D. & Grimes, C. Hessian eigenmaps: Locally
        linear embedding techniques for high-dimensional data.
        Proc Natl Acad Sci U S A.  100:5591 (2003).`
    .. [3] `Zhang, Z. & Wang, J. MLLE: Modified Locally Linear
        Embedding Using Multiple Weights.`
        http://citeseerx.ist.psu.edu/viewdoc/summary?doi=10.1.1.70.382
    .. [4] `Zhang, Z. & Zha, H. Principal manifolds and nonlinear
        dimensionality reduction via tangent space alignment.
        Journal of Shanghai Univ.  8:406 (2004)`
    

## locally_linear_embedding#if:method == 'standard'/if:M_sparse {lead}
we'll compute M = (I-W)'(I-W)
depending on the solver, we'll do this differently

## locally_linear_embedding#if:method == 'standard'/if:M_sparse/else/assign:M.flat[::M.shape[0] + 1] {trail}
W = W - I = W - I

## locally_linear_embedding#if:method == 'standard'/elif:method == 'hessian'/for:i in range(N)/if:use_svd {lead}
build Hessian estimator

## locally_linear_embedding#if:method == 'standard'/elif:method == 'modified'/assign:V {lead}
find the eigenvectors and eigenvalues of each local covariance
matrix. We want V[i] to be a [n_neighbors x n_neighbors] matrix,
where the columns are eigenvectors

## locally_linear_embedding#if:method == 'standard'/elif:method == 'modified'/assign:use_svd {lead}
choose the most efficient way to find the eigenvectors

## locally_linear_embedding#if:method == 'standard'/elif:method == 'modified'/assign:reg {lead}
find regularized weights: this is like normal LLE.
because we've already computed the SVD of each covariance matrix,
it's faster to use this rather than np.linalg.solve

## locally_linear_embedding#if:method == 'standard'/elif:method == 'modified'/assign:rho {lead}
calculate eta: the median of the ratio of small to large eigenvalues
across the points.  This is used to determine s_i, below

## locally_linear_embedding#if:method == 'standard'/elif:method == 'modified'/assign:s_range~1 {lead}
find s_i, the size of the "almost null space" for each point:
this is the size of the largest set of eigenvalues
such that Sum[v; v in set]/Sum[v; v not in set] < eta

## locally_linear_embedding#if:method == 'standard'/elif:method == 'modified'/assign:s_range~2 {trail}
number of zero eigenvalues

## locally_linear_embedding#if:method == 'standard'/elif:method == 'modified'/assign:M {lead}
Now calculate M.
This is the [N x N] matrix whose null space is the desired embedding

## locally_linear_embedding#if:method == 'standard'/elif:method == 'modified'/for:i in range(N)~3/assign:Vi {lead}
select bottom s_i eigenvectors and calculate alpha

## locally_linear_embedding#if:method == 'standard'/elif:method == 'modified'/for:i in range(N)~3/assign:h {lead}
compute Householder matrix which satisfies
 Hi*Vi.T*ones(n_neighbors) = alpha_i*ones(s)
using prescription from paper

## locally_linear_embedding#if:method == 'standard'/elif:method == 'modified'/for:i in range(N)~3/assign:Wi {lead}
Householder matrix is
 >> Hi = np.identity(s_i) - 2*np.outer(h,h)
Then the weight matrix is
 >> Wi = np.dot(Vi,Hi) + (1-alpha_i) * w_reg[i,:,None]
We do this much more efficiently:

## locally_linear_embedding#if:method == 'standard'/elif:method == 'modified'/for:i in range(N)~3/assign:nbrs_x, nbrs_y {lead}
Update M as follows:
>> W_hat = np.zeros( (N,s_i) )
>> W_hat[neighbors[i],:] = Wi
>> W_hat[i] -= 1
>> M += np.dot(W_hat,W_hat.T)
We can do this much more efficiently:

## locally_linear_embedding#if:method == 'standard'/elif:method == 'ltsa'/for:i in range(N)/if:use_svd {lead}
compute n_components largest eigenvalues of Xi * Xi^T

## LocallyLinearEmbedding {doc}
Locally Linear Embedding

    Read more in the :ref:`User Guide <locally_linear_embedding>`.

    Parameters
    ----------
    n_neighbors : integer
        number of neighbors to consider for each point.

    n_components : integer
        number of coordinates for the manifold

    reg : float
        regularization constant, multiplies the trace of the local covariance
        matrix of the distances.

    eigen_solver : string, {'auto', 'arpack', 'dense'}
        auto : algorithm will attempt to choose the best method for input data

        arpack : use arnoldi iteration in shift-invert mode.
                    For this method, M may be a dense matrix, sparse matrix,
                    or general linear operator.
                    Warning: ARPACK can be unstable for some problems.  It is
                    best to try several random seeds in order to check results.

        dense  : use standard dense matrix operations for the eigenvalue
                    decomposition.  For this method, M must be an array
                    or matrix type.  This method should be avoided for
                    large problems.

    tol : float, optional
        Tolerance for 'arpack' method
        Not used if eigen_solver=='dense'.

    max_iter : integer
        maximum number of iterations for the arpack solver.
        Not used if eigen_solver=='dense'.

    method : string ('standard', 'hessian', 'modified' or 'ltsa')
        standard : use the standard locally linear embedding algorithm.  see
                   reference [1]
        hessian  : use the Hessian eigenmap method. This method requires
                   ``n_neighbors > n_components * (1 + (n_components + 1) / 2``
                   see reference [2]
        modified : use the modified locally linear embedding algorithm.
                   see reference [3]
        ltsa     : use local tangent space alignment algorithm
                   see reference [4]

    hessian_tol : float, optional
        Tolerance for Hessian eigenmapping method.
        Only used if ``method == 'hessian'``

    modified_tol : float, optional
        Tolerance for modified LLE method.
        Only used if ``method == 'modified'``

    neighbors_algorithm : string ['auto'|'brute'|'kd_tree'|'ball_tree']
        algorithm to use for nearest neighbors search,
        passed to neighbors.NearestNeighbors instance

    random_state : int, RandomState instance or None, optional (default=None)
        If int, random_state is the seed used by the random number generator;
        If RandomState instance, random_state is the random number generator;
        If None, the random number generator is the RandomState instance used
        by `np.random`. Used when ``eigen_solver`` == 'arpack'.

    n_jobs : int, optional (default = 1)
        The number of parallel jobs to run.
        If ``-1``, then the number of jobs is set to the number of CPU cores.

    Attributes
    ----------
    embedding_ : array-like, shape [n_samples, n_components]
        Stores the embedding vectors

    reconstruction_error_ : float
        Reconstruction error associated with `embedding_`

    nbrs_ : NearestNeighbors object
        Stores nearest neighbors instance, including BallTree or KDtree
        if applicable.

    References
    ----------

    .. [1] `Roweis, S. & Saul, L. Nonlinear dimensionality reduction
        by locally linear embedding.  Science 290:2323 (2000).`
    .. [2] `Donoho, D. & Grimes, C. Hessian eigenmaps: Locally
        linear embedding techniques for high-dimensional data.
        Proc Natl Acad Sci U S A.  100:5591 (2003).`
    .. [3] `Zhang, Z. & Wang, J. MLLE: Modified Locally Linear
        Embedding Using Multiple Weights.`
        http://citeseerx.ist.psu.edu/viewdoc/summary?doi=10.1.1.70.382
    .. [4] `Zhang, Z. & Zha, H. Principal manifolds and nonlinear
        dimensionality reduction via tangent space alignment.
        Journal of Shanghai Univ.  8:406 (2004)`
    

## LocallyLinearEmbedding.fit {doc}
Compute the embedding vectors for data X

        Parameters
        ----------
        X : array-like of shape [n_samples, n_features]
            training set.

        y: Ignored

        Returns
        -------
        self : returns an instance of self.
        

## LocallyLinearEmbedding.fit_transform {doc}
Compute the embedding vectors for data X and transform X.

        Parameters
        ----------
        X : array-like of shape [n_samples, n_features]
            training set.

        y: Ignored

        Returns
        -------
        X_new : array-like, shape (n_samples, n_components)
        

## LocallyLinearEmbedding.transform {doc}

        Transform new points into embedding space.

        Parameters
        ----------
        X : array-like, shape = [n_samples, n_features]

        Returns
        -------
        X_new : array, shape = [n_samples, n_components]

        Notes
        -----
        Because of scaling performed by this method, it is discouraged to use
        it together with methods that are not scale-invariant (like SVMs)
        
