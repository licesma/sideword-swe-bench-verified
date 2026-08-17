---
style: numpy
---

## <module> {doc}
Spectral Embedding.

## <module> {lead}
Author: Gael Varoquaux <gael.varoquaux@normalesup.org>
        Wei LI <kuantkid@gmail.com>
License: BSD 3 clause

## _graph_connected_component {doc}
Find the largest graph connected components that contains one
    given node.

    Parameters
    ----------
    graph : array-like of shape (n_samples, n_samples)
        Adjacency matrix of the graph, non-zero weight means an edge
        between the nodes.

    node_id : int
        The index of the query node of the graph.

    Returns
    -------
    connected_components_matrix : array-like of shape (n_samples,)
        An array of bool value indicating the indexes of the nodes
        belonging to the largest connected components of the given query
        node.
    

## _graph_connected_component#if:sparse.issparse(graph)/assign:graph {lead}
speed up row-wise access to boolean connection mask

## _graph_is_connected {doc}
Return whether the graph is connected (True) or Not (False).

    Parameters
    ----------
    graph : {array-like, sparse matrix} of shape (n_samples, n_samples)
        Adjacency matrix of the graph, non-zero weight means an edge
        between the nodes.

    Returns
    -------
    is_connected : bool
        True means the graph is fully connected and False means not.
    

## _graph_is_connected#if:sparse.isspmatrix(graph)/assign:n_connected_components, _ {lead}
sparse graph, find all the connected components

## _graph_is_connected#if:sparse.isspmatrix(graph)/else/return {lead}
dense graph, find all connected components start from node 0

## _set_diag {doc}
Set the diagonal of the laplacian matrix and convert it to a
    sparse format well suited for eigenvalue decomposition.

    Parameters
    ----------
    laplacian : {ndarray, sparse matrix}
        The graph laplacian.

    value : float
        The value of the diagonal.

    norm_laplacian : bool
        Whether the value of the diagonal should be changed or not.

    Returns
    -------
    laplacian : {array, sparse matrix}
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
    adjacency : {array-like, sparse graph} of shape (n_samples, n_samples)
        The adjacency matrix of the graph to embed.

    n_components : int, default=8
        The dimension of the projection subspace.

    eigen_solver : {'arpack', 'lobpcg', 'amg'}, default=None
        The eigenvalue decomposition strategy to use. AMG requires pyamg
        to be installed. It can be faster on very large, sparse problems,
        but may also lead to instabilities. If None, then ``'arpack'`` is
        used.

    random_state : int, RandomState instance or None, default=None
        A pseudo random number generator used for the initialization
        of the lobpcg eigen vectors decomposition when `eigen_solver ==
        'amg'`, and for the K-Means initialization. Use an int to make
        the results deterministic across calls (See
        :term:`Glossary <random_state>`).

        .. note::
            When using `eigen_solver == 'amg'`,
            it is necessary to also fix the global numpy seed with
            `np.random.seed(int)` to get deterministic results. See
            https://github.com/pyamg/pyamg/issues/139 for further
            information.

    eigen_tol : float, default="auto"
        Stopping criterion for eigendecomposition of the Laplacian matrix.
        If `eigen_tol="auto"` then the passed tolerance will depend on the
        `eigen_solver`:

        - If `eigen_solver="arpack"`, then `eigen_tol=0.0`;
        - If `eigen_solver="lobpcg"` or `eigen_solver="amg"`, then
          `eigen_tol=None` which configures the underlying `lobpcg` solver to
          automatically resolve the value according to their heuristics. See,
          :func:`scipy.sparse.linalg.lobpcg` for details.

        Note that when using `eigen_solver="amg"` values of `tol<1e-5` may lead
        to convergence issues and should be avoided.

        .. versionadded:: 1.2
           Added 'auto' option.

    norm_laplacian : bool, default=True
        If True, then compute symmetric normalized Laplacian.

    drop_first : bool, default=True
        Whether to drop the first eigenvector. For spectral embedding, this
        should be True as the first eigenvector should be constant vector for
        connected graph, but for spectral clustering, this should be kept as
        False to retain the first eigenvector.

    Returns
    -------
    embedding : ndarray of shape (n_samples, n_components)
        The reduced samples.

    Notes
    -----
    Spectral Embedding (Laplacian Eigenmaps) is most useful when the graph
    has one connected component. If there graph has many components, the first
    few eigenvectors will simply uncover the connected components of the graph.

    References
    ----------
    * https://en.wikipedia.org/wiki/LOBPCG

    * :doi:`"Toward the Optimal Preconditioned Eigensolver: Locally Optimal
      Block Preconditioned Conjugate Gradient Method",
      Andrew V. Knyazev
      <10.1137/S1064827500366124>`
    

## spectral_embedding#if:drop_first~1 {lead}
Whether to drop the first eigenvector

## spectral_embedding#if:eigen_solver == "arpack" or eigen_solver != "lobpcg" and (not sparse.isspmatrix(laplacian) or n_nodes < 5 * n_components)/assign:laplacian {lead}
lobpcg used with eigen_solver='amg' has bugs for low number of nodes
for details see the source code in scipy:
https://github.com/scipy/scipy/blob/v0.11.0/scipy/sparse/linalg/eigen
/lobpcg/lobpcg.py#L237
or matlab:
https://www.mathworks.com/matlabcentral/fileexchange/48-lobpcg-m

## spectral_embedding#if:eigen_solver == "arpack" or eigen_solver != "lobpcg" and (not sparse.isspmatrix(laplacian) or n_nodes < 5 * n_components)/try {lead}
Here we'll use shift-invert mode for fast eigenvalues
(see https://docs.scipy.org/doc/scipy/reference/tutorial/arpack.html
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

## spectral_embedding#if:eigen_solver == "arpack" or eigen_solver != "lobpcg" and (not sparse.isspmatrix(laplacian) or n_nodes < 5 * n_components)/try/assign:tol {lead}
We are computing the opposite of the laplacian inplace so as
to spare a memory allocation of a possibly very large array

## spectral_embedding#if:eigen_solver == "arpack" or eigen_solver != "lobpcg" and (not sparse.isspmatrix(laplacian) or n_nodes < 5 * n_components)/try/if:norm_laplacian/assign:embedding {lead}
recover u = D^-1/2 x from the eigenvector output x

## spectral_embedding#if:eigen_solver == "arpack" or eigen_solver != "lobpcg" and (not sparse.isspmatrix(laplacian) or n_nodes < 5 * n_components)/try/except:RuntimeError/assign:eigen_solver {lead}
When submatrices are exactly singular, an LU decomposition
in arpack fails. We fallback to lobpcg

## spectral_embedding#if:eigen_solver == "arpack" or eigen_solver != "lobpcg" and (not sparse.isspmatrix(laplacian) or n_nodes < 5 * n_components)/try/except:RuntimeError/assign:laplacian {lead}
Revert the laplacian to its opposite to have lobpcg work

## spectral_embedding#if:eigen_solver == "arpack" or eigen_solver != "lobpcg" and (not sparse.isspmatrix(laplacian) or n_nodes < 5 * n_components)/elif:eigen_solver == "amg"/if:not sparse.issparse(laplacian) {lead}
Use AMG to get a preconditioner and speed up the eigenvalue
problem.

## spectral_embedding#if:eigen_solver == "arpack" or eigen_solver != "lobpcg" and (not sparse.isspmatrix(laplacian) or n_nodes < 5 * n_components)/elif:eigen_solver == "amg"/assign:diag_shift {lead}
The Laplacian matrix is always singular, having at least one zero
eigenvalue, corresponding to the trivial eigenvector, which is a
constant. Using a singular matrix for preconditioning may result in
random failures in LOBPCG and is not supported by the existing
theory:
    see https://doi.org/10.1007/s10208-015-9297-1
Shift the Laplacian so its diagononal is not all ones. The shift
does change the eigenpairs however, so we'll feed the shifted
matrix to the solver and afterward set it back to the original.

## spectral_embedding#if:eigen_solver == "arpack" or eigen_solver != "lobpcg" and (not sparse.isspmatrix(laplacian) or n_nodes < 5 * n_components)/elif:eigen_solver == "amg"/assign:X~1 {lead}
Create initial approximation X to eigenvectors

## spectral_embedding#if:eigen_solver == "arpack" or eigen_solver != "lobpcg" and (not sparse.isspmatrix(laplacian) or n_nodes < 5 * n_components)/elif:eigen_solver == "amg"/if:norm_laplacian/assign:embedding {lead}
recover u = D^-1/2 x from the eigenvector output x

## spectral_embedding#if:eigen_solver == "lobpcg"/if:n_nodes < 5 * n_components + 1/if:sparse.isspmatrix(laplacian) {lead}
see note above under arpack why lobpcg has problems with small
number of nodes
lobpcg will fallback to eigh, so we short circuit it

## spectral_embedding#if:eigen_solver == "lobpcg"/if:n_nodes < 5 * n_components + 1/if:norm_laplacian/assign:embedding {lead}
recover u = D^-1/2 x from the eigenvector output x

## spectral_embedding#if:eigen_solver == "lobpcg"/if:n_nodes < 5 * n_components + 1/else/assign:X~1 {lead}
We increase the number of eigenvectors requested, as lobpcg
doesn't behave well in low dimension and create initial
approximation X to eigenvectors

## spectral_embedding#if:eigen_solver == "lobpcg"/if:n_nodes < 5 * n_components + 1/else/if:norm_laplacian/assign:embedding {lead}
recover u = D^-1/2 x from the eigenvector output x

## SpectralEmbedding._get_affinity_matrix {doc}
Calculate the affinity matrix from data
        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Training vector, where `n_samples` is the number of samples
            and `n_features` is the number of features.

            If affinity is "precomputed"
            X : array-like of shape (n_samples, n_samples),
            Interpret X as precomputed adjacency graph computed from
            samples.

        Y: Ignored

        Returns
        -------
        affinity_matrix of shape (n_samples, n_samples)
        

## SpectralEmbedding._get_affinity_matrix#if:self.affinity == "nearest_neighbors"/if:sparse.issparse(X)/else/assign:self.affinity_matrix_~2 {lead}
currently only symmetric affinity_matrix supported

## SpectralEmbedding.fit {doc}
Fit the model from data in X.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training vector, where `n_samples` is the number of samples
            and `n_features` is the number of features.

            If affinity is "precomputed"
            X : {array-like, sparse matrix}, shape (n_samples, n_samples),
            Interpret X as precomputed adjacency graph computed from
            samples.

        y : Ignored
            Not used, present for API consistency by convention.

        Returns
        -------
        self : object
            Returns the instance itself.
        

## SpectralEmbedding.fit_transform {doc}
Fit the model from data in X and transform X.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training vector, where `n_samples` is the number of samples
            and `n_features` is the number of features.

            If affinity is "precomputed"
            X : {array-like, sparse matrix} of shape (n_samples, n_samples),
            Interpret X as precomputed adjacency graph computed from
            samples.

        y : Ignored
            Not used, present for API consistency by convention.

        Returns
        -------
        X_new : array-like of shape (n_samples, n_components)
            Spectral embedding of the training matrix.
        
