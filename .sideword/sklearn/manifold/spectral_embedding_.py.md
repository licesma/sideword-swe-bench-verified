---
style: numpy
---

## <module> {doc}
Spectral Embedding

## <module>#import:__future__ {lead}
Author: Gael Varoquaux <gael.varoquaux@normalesup.org>
        Wei LI <kuantkid@gmail.com>
License: BSD 3 clause

## _graph_connected_component {doc}
Find the largest graph connected components that contains one
    given node

    Parameters
    ----------
    graph : array-like, shape: (n_samples, n_samples)
        adjacency matrix of the graph, non-zero weight means an edge
        between the nodes

    node_id : int
        The index of the query node of the graph

    Returns
    -------
    connected_components_matrix : array-like, shape: (n_samples,)
        An array of bool value indicating the indexes of the nodes
        belonging to the largest connected components of the given query
        node
    

## _graph_connected_component#if:sparse.issparse(graph)/assign:graph {lead}
speed up row-wise access to boolean connection mask

## _graph_is_connected {doc}
 Return whether the graph is connected (True) or Not (False)

    Parameters
    ----------
    graph : array-like or sparse matrix, shape: (n_samples, n_samples)
        adjacency matrix of the graph, non-zero weight means an edge
        between the nodes

    Returns
    -------
    is_connected : bool
        True means the graph is fully connected and False means not
    

## _graph_is_connected#if:sparse.isspmatrix(graph)/assign:n_connected_components, _ {lead}
sparse graph, find all the connected components

## _graph_is_connected#if:sparse.isspmatrix(graph)/else/return {lead}
dense graph, find all connected components start from node 0

## _set_diag {doc}
Set the diagonal of the laplacian matrix and convert it to a
    sparse format well suited for eigenvalue decomposition

    Parameters
    ----------
    laplacian : array or sparse matrix
        The graph laplacian
    value : float
        The value of the diagonal
    norm_laplacian : bool
        Whether the value of the diagonal should be changed or not

    Returns
    -------
    laplacian : array or sparse matrix
        An array of matrix in a form that is well suited to fast
        eigenvalue decomposition, depending on the band width of the
        matrix.
    

## _set_diag#if:not sparse.isspmatrix(laplacian) {lead}
We need all entries in the diagonal to values

## _set_diag#if:not sparse.isspmatrix(laplacian)/else/assign:n_diags {lead}
If the matrix has a small number of diagonals (as in the
case of structured matrices coming from images), the
dia format might be best suited for matvec products:

## _set_diag#if:not sparse.isspmatrix(laplacian)/else/if:n_diags <= 7/assign:laplacian {lead}
3 or less outer diagonals on each side

## _set_diag#if:not sparse.isspmatrix(laplacian)/else/if:n_diags <= 7/else/assign:laplacian {lead}
csr has the fastest matvec and is thus best suited to
arpack

## spectral_embedding {doc}
Project the sample on the first eigenvectors of the graph Laplacian.

    The adjacency matrix is used to compute a normalized graph Laplacian
    whose spectrum (especially the eigenvectors associated to the
    smallest eigenvalues) has an interpretation in terms of minimal
    number of cuts necessary to split the graph into comparably sized
    components.

    This embedding can also 'work' even if the ``adjacency`` variable is
    not strictly the adjacency matrix of a graph but more generally
    an affinity or similarity matrix between samples (for instance the
    heat kernel of a euclidean distance matrix or a k-NN matrix).

    However care must taken to always make the affinity matrix symmetric
    so that the eigenvector decomposition works as expected.

    Note : Laplacian Eigenmaps is the actual algorithm implemented here.

    Read more in the :ref:`User Guide <spectral_embedding>`.

    Parameters
    ----------
    adjacency : array-like or sparse matrix, shape: (n_samples, n_samples)
        The adjacency matrix of the graph to embed.

    n_components : integer, optional, default 8
        The dimension of the projection subspace.

    eigen_solver : {None, 'arpack', 'lobpcg', or 'amg'}, default None
        The eigenvalue decomposition strategy to use. AMG requires pyamg
        to be installed. It can be faster on very large, sparse problems,
        but may also lead to instabilities.

    random_state : int, RandomState instance or None, optional, default: None
        A pseudo random number generator used for the initialization of the
        lobpcg eigenvectors decomposition.  If int, random_state is the seed
        used by the random number generator; If RandomState instance,
        random_state is the random number generator; If None, the random number
        generator is the RandomState instance used by `np.random`. Used when
        ``solver`` == 'amg'.

    eigen_tol : float, optional, default=0.0
        Stopping criterion for eigendecomposition of the Laplacian matrix
        when using arpack eigen_solver.

    norm_laplacian : bool, optional, default=True
        If True, then compute normalized Laplacian.

    drop_first : bool, optional, default=True
        Whether to drop the first eigenvector. For spectral embedding, this
        should be True as the first eigenvector should be constant vector for
        connected graph, but for spectral clustering, this should be kept as
        False to retain the first eigenvector.

    Returns
    -------
    embedding : array, shape=(n_samples, n_components)
        The reduced samples.

    Notes
    -----
    Spectral Embedding (Laplacian Eigenmaps) is most useful when the graph
    has one connected component. If there graph has many components, the first
    few eigenvectors will simply uncover the connected components of the graph.

    References
    ----------
    * https://en.wikipedia.org/wiki/LOBPCG

    * Toward the Optimal Preconditioned Eigensolver: Locally Optimal
      Block Preconditioned Conjugate Gradient Method
      Andrew V. Knyazev
      http://dx.doi.org/10.1137%2FS1064827500366124
    

## spectral_embedding#if:drop_first~1 {lead}
Whether to drop the first eigenvector

## spectral_embedding#if:eigen_solver == 'arpack' or eigen_solver != 'lobpcg' and (not sparse.isspmatrix(laplacian) or n_nodes < 5 * n_components)/assign:laplacian {lead}
lobpcg used with eigen_solver='amg' has bugs for low number of nodes
for details see the source code in scipy:
https://github.com/scipy/scipy/blob/v0.11.0/scipy/sparse/linalg/eigen
/lobpcg/lobpcg.py#L237
or matlab:
http://www.mathworks.com/matlabcentral/fileexchange/48-lobpcg-m

## spectral_embedding#if:eigen_solver == 'arpack' or eigen_solver != 'lobpcg' and (not sparse.isspmatrix(laplacian) or n_nodes < 5 * n_components)/try {lead}
Here we'll use shift-invert mode for fast eigenvalues
(see http://docs.scipy.org/doc/scipy/reference/tutorial/arpack.html
 for a short explanation of what this means)
Because the normalized Laplacian has eigenvalues between 0 and 2,
I - L has eigenvalues between -1 and 1.  ARPACK is most efficient
when finding eigenvalues of largest magnitude (keyword which='LM')
and when these eigenvalues are very large compared to the rest.
For very large, very sparse graphs, I - L can have many, many
eigenvalues very near 1.0.  This leads to slow convergence.  So
instead, we'll use ARPACK's shift-invert mode, asking for the
eigenvalues near 1.0.  This effectively spreads-out the spectrum
near 1.0 and leads to much faster convergence: potentially an
orders-of-magnitude speedup over simply using keyword which='LA'
in standard mode.

## spectral_embedding#if:eigen_solver == 'arpack' or eigen_solver != 'lobpcg' and (not sparse.isspmatrix(laplacian) or n_nodes < 5 * n_components)/try/assign:laplacian {lead}
We are computing the opposite of the laplacian inplace so as
to spare a memory allocation of a possibly very large array

## spectral_embedding#if:eigen_solver == 'arpack' or eigen_solver != 'lobpcg' and (not sparse.isspmatrix(laplacian) or n_nodes < 5 * n_components)/try/except:RuntimeError/assign:eigen_solver {lead}
When submatrices are exactly singular, an LU decomposition
in arpack fails. We fallback to lobpcg

## spectral_embedding#if:eigen_solver == 'arpack' or eigen_solver != 'lobpcg' and (not sparse.isspmatrix(laplacian) or n_nodes < 5 * n_components)/try/except:RuntimeError/assign:laplacian {lead}
Revert the laplacian to its opposite to have lobpcg work

## spectral_embedding#if:eigen_solver == 'amg'/if:not sparse.issparse(laplacian) {lead}
Use AMG to get a preconditioner and speed up the eigenvalue
problem.

## spectral_embedding#if:eigen_solver == 'amg'/assign:laplacian~1 {lead}
lobpcg needs double precision floats

## spectral_embedding#if:eigen_solver == 'amg'/elif:eigen_solver == "lobpcg"/assign:laplacian {lead}
lobpcg needs double precision floats

## spectral_embedding#if:eigen_solver == 'amg'/elif:eigen_solver == "lobpcg"/if:n_nodes < 5 * n_components + 1/if:sparse.isspmatrix(laplacian) {lead}
see note above under arpack why lobpcg has problems with small
number of nodes
lobpcg will fallback to eigh, so we short circuit it

## spectral_embedding#if:eigen_solver == 'amg'/elif:eigen_solver == "lobpcg"/if:n_nodes < 5 * n_components + 1/else/assign:X {lead}
We increase the number of eigenvectors requested, as lobpcg
doesn't behave well in low dimension

## SpectralEmbedding {doc}
Spectral embedding for non-linear dimensionality reduction.

    Forms an affinity matrix given by the specified function and
    applies spectral decomposition to the corresponding graph laplacian.
    The resulting transformation is given by the value of the
    eigenvectors for each data point.

    Note : Laplacian Eigenmaps is the actual algorithm implemented here.

    Read more in the :ref:`User Guide <spectral_embedding>`.

    Parameters
    -----------
    n_components : integer, default: 2
        The dimension of the projected subspace.

    affinity : string or callable, default : "nearest_neighbors"
        How to construct the affinity matrix.
         - 'nearest_neighbors' : construct affinity matrix by knn graph
         - 'rbf' : construct affinity matrix by rbf kernel
         - 'precomputed' : interpret X as precomputed affinity matrix
         - callable : use passed in function as affinity
           the function takes in data matrix (n_samples, n_features)
           and return affinity matrix (n_samples, n_samples).

    gamma : float, optional, default : 1/n_features
        Kernel coefficient for rbf kernel.

    random_state : int, RandomState instance or None, optional, default: None
        A pseudo random number generator used for the initialization of the
        lobpcg eigenvectors.  If int, random_state is the seed used by the
        random number generator; If RandomState instance, random_state is the
        random number generator; If None, the random number generator is the
        RandomState instance used by `np.random`. Used when ``solver`` ==
        'amg'.

    eigen_solver : {None, 'arpack', 'lobpcg', or 'amg'}
        The eigenvalue decomposition strategy to use. AMG requires pyamg
        to be installed. It can be faster on very large, sparse problems,
        but may also lead to instabilities.

    n_neighbors : int, default : max(n_samples/10 , 1)
        Number of nearest neighbors for nearest_neighbors graph building.

    n_jobs : int, optional (default = 1)
        The number of parallel jobs to run.
        If ``-1``, then the number of jobs is set to the number of CPU cores.

    Attributes
    ----------

    embedding_ : array, shape = (n_samples, n_components)
        Spectral embedding of the training matrix.

    affinity_matrix_ : array, shape = (n_samples, n_samples)
        Affinity_matrix constructed from samples or precomputed.

    References
    ----------

    - A Tutorial on Spectral Clustering, 2007
      Ulrike von Luxburg
      http://citeseerx.ist.psu.edu/viewdoc/summary?doi=10.1.1.165.9323

    - On Spectral Clustering: Analysis and an algorithm, 2001
      Andrew Y. Ng, Michael I. Jordan, Yair Weiss
      http://citeseerx.ist.psu.edu/viewdoc/summary?doi=10.1.1.19.8100

    - Normalized cuts and image segmentation, 2000
      Jianbo Shi, Jitendra Malik
      http://citeseer.ist.psu.edu/viewdoc/summary?doi=10.1.1.160.2324
    

## SpectralEmbedding._get_affinity_matrix {doc}
Calculate the affinity matrix from data
        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            Training vector, where n_samples is the number of samples
            and n_features is the number of features.

            If affinity is "precomputed"
            X : array-like, shape (n_samples, n_samples),
            Interpret X as precomputed adjacency graph computed from
            samples.

        Y: Ignored

        Returns
        -------
        affinity_matrix, shape (n_samples, n_samples)
        

## SpectralEmbedding._get_affinity_matrix#if:self.affinity == 'nearest_neighbors'/if:sparse.issparse(X)/else/assign:self.affinity_matrix_~2 {lead}
currently only symmetric affinity_matrix supported

## SpectralEmbedding.fit {doc}
Fit the model from data in X.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            Training vector, where n_samples is the number of samples
            and n_features is the number of features.

            If affinity is "precomputed"
            X : array-like, shape (n_samples, n_samples),
            Interpret X as precomputed adjacency graph computed from
            samples.

        Y: Ignored

        Returns
        -------
        self : object
            Returns the instance itself.
        

## SpectralEmbedding.fit_transform {doc}
Fit the model from data in X and transform X.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            Training vector, where n_samples is the number of samples
            and n_features is the number of features.

            If affinity is "precomputed"
            X : array-like, shape (n_samples, n_samples),
            Interpret X as precomputed adjacency graph computed from
            samples.

        Y: Ignored

        Returns
        -------
        X_new : array-like, shape (n_samples, n_components)
        
