---
style: numpy
---

## <module> {lead}
Author: Alexander Fabisch  -- <afabisch@informatik.uni-bremen.de>
Author: Christopher Moody <chrisemoody@gmail.com>
Author: Nick Travers <nickt@squareup.com>
License: BSD 3 clause (C) 2014

## <module>#import:warnings {lead}
This is the exact and Barnes-Hut t-SNE implementation. There are other
modifications of the algorithm:
* Fast Optimization for t-SNE:
  https://cseweb.ucsd.edu/~lvdmaaten/workshops/nips2010/papers/vandermaaten.pdf

## <module>#import:.~1 {lead}
mypy error: Module 'sklearn.manifold' has no attribute '_utils'

## <module>#import:.~2 {lead}
mypy error: Module 'sklearn.manifold' has no attribute '_barnes_hut_tsne'

## _joint_probabilities {doc}
Compute joint probabilities p_ij from distances.

    Parameters
    ----------
    distances : ndarray of shape (n_samples * (n_samples-1) / 2,)
        Distances of samples are stored as condensed matrices, i.e.
        we omit the diagonal and duplicate entries and store everything
        in a one-dimensional array.

    desired_perplexity : float
        Desired perplexity of the joint probability distributions.

    verbose : int
        Verbosity level.

    Returns
    -------
    P : ndarray of shape (n_samples * (n_samples-1) / 2,)
        Condensed joint probability matrix.
    

## _joint_probabilities#assign:distances {lead}
Compute conditional probabilities such that they approximately match
the desired perplexity

## _joint_probabilities_nn {doc}
Compute joint probabilities p_ij from distances using just nearest
    neighbors.

    This method is approximately equal to _joint_probabilities. The latter
    is O(N), but limiting the joint probability to nearest neighbors improves
    this substantially to O(uN).

    Parameters
    ----------
    distances : sparse matrix of shape (n_samples, n_samples)
        Distances of samples to its n_neighbors nearest neighbors. All other
        distances are left to zero (and are not materialized in memory).
        Matrix should be of CSR format.

    desired_perplexity : float
        Desired perplexity of the joint probability distributions.

    verbose : int
        Verbosity level.

    Returns
    -------
    P : sparse matrix of shape (n_samples, n_samples)
        Condensed joint probability matrix with only nearest neighbors. Matrix
        will be of CSR format.
    

## _joint_probabilities_nn#call:distances.sort_indices {lead}
Compute conditional probabilities such that they approximately match
the desired perplexity

## _joint_probabilities_nn#assign:P~1 {lead}
Symmetrize the joint probability distribution using sparse operations

## _joint_probabilities_nn#assign:sum_P {lead}
Normalize the joint probability distribution

## _kl_divergence {doc}
t-SNE objective function: gradient of the KL divergence
    of p_ijs and q_ijs and the absolute error.

    Parameters
    ----------
    params : ndarray of shape (n_params,)
        Unraveled embedding.

    P : ndarray of shape (n_samples * (n_samples-1) / 2,)
        Condensed joint probability matrix.

    degrees_of_freedom : int
        Degrees of freedom of the Student's-t distribution.

    n_samples : int
        Number of samples.

    n_components : int
        Dimension of the embedded space.

    skip_num_points : int, default=0
        This does not compute the gradient for points with indices below
        `skip_num_points`. This is useful when computing transforms of new
        data where you'd like to keep the old data fixed.

    compute_error: bool, default=True
        If False, the kl_divergence is not computed and returns NaN.

    Returns
    -------
    kl_divergence : float
        Kullback-Leibler divergence of p_ij and q_ij.

    grad : ndarray of shape (n_params,)
        Unraveled gradient of the Kullback-Leibler divergence with respect to
        the embedding.
    

## _kl_divergence#assign:dist~1 {lead}
Q is a heavy-tailed distribution: Student's t-distribution

## _kl_divergence#if:compute_error {lead~1}
Optimization trick below: np.dot(x, y) is faster than
np.sum(x * y) because it calls BLAS

## _kl_divergence#if:compute_error {lead~2}
Objective: C (Kullback-Leibler divergence of P and Q)

## _kl_divergence#assign:grad~1 {lead}
Gradient: dC/dY
pdist always returns double precision distances. Thus we need to take

## _kl_divergence_bh {doc}
t-SNE objective function: KL divergence of p_ijs and q_ijs.

    Uses Barnes-Hut tree methods to calculate the gradient that
    runs in O(NlogN) instead of O(N^2).

    Parameters
    ----------
    params : ndarray of shape (n_params,)
        Unraveled embedding.

    P : sparse matrix of shape (n_samples, n_sample)
        Sparse approximate joint probability matrix, computed only for the
        k nearest-neighbors and symmetrized. Matrix should be of CSR format.

    degrees_of_freedom : int
        Degrees of freedom of the Student's-t distribution.

    n_samples : int
        Number of samples.

    n_components : int
        Dimension of the embedded space.

    angle : float, default=0.5
        This is the trade-off between speed and accuracy for Barnes-Hut T-SNE.
        'angle' is the angular size (referred to as theta in [3]) of a distant
        node as measured from a point. If this size is below 'angle' then it is
        used as a summary node of all points contained within it.
        This method is not very sensitive to changes in this parameter
        in the range of 0.2 - 0.8. Angle less than 0.2 has quickly increasing
        computation time and angle greater 0.8 has quickly increasing error.

    skip_num_points : int, default=0
        This does not compute the gradient for points with indices below
        `skip_num_points`. This is useful when computing transforms of new
        data where you'd like to keep the old data fixed.

    verbose : int, default=False
        Verbosity level.

    compute_error: bool, default=True
        If False, the kl_divergence is not computed and returns NaN.

    num_threads : int, default=1
        Number of threads used to compute the gradient. This is set here to
        avoid calling _openmp_effective_n_threads for each gradient step.

    Returns
    -------
    kl_divergence : float
        Kullback-Leibler divergence of p_ij and q_ij.

    grad : ndarray of shape (n_params,)
        Unraveled gradient of the Kullback-Leibler divergence with respect to
        the embedding.
    

## _gradient_descent {doc}
Batch gradient descent with momentum and individual gains.

    Parameters
    ----------
    objective : callable
        Should return a tuple of cost and gradient for a given parameter
        vector. When expensive to compute, the cost can optionally
        be None and can be computed every n_iter_check steps using
        the objective_error function.

    p0 : array-like of shape (n_params,)
        Initial parameter vector.

    it : int
        Current number of iterations (this function will be called more than
        once during the optimization).

    n_iter : int
        Maximum number of gradient descent iterations.

    n_iter_check : int, default=1
        Number of iterations before evaluating the global error. If the error
        is sufficiently low, we abort the optimization.

    n_iter_without_progress : int, default=300
        Maximum number of iterations without progress before we abort the
        optimization.

    momentum : float within (0.0, 1.0), default=0.8
        The momentum generates a weight for previous gradients that decays
        exponentially.

    learning_rate : float, default=200.0
        The learning rate for t-SNE is usually in the range [10.0, 1000.0]. If
        the learning rate is too high, the data may look like a 'ball' with any
        point approximately equidistant from its nearest neighbours. If the
        learning rate is too low, most points may look compressed in a dense
        cloud with few outliers.

    min_gain : float, default=0.01
        Minimum individual gain for each parameter.

    min_grad_norm : float, default=1e-7
        If the gradient norm is below this threshold, the optimization will
        be aborted.

    verbose : int, default=0
        Verbosity level.

    args : sequence, default=None
        Arguments to pass to objective function.

    kwargs : dict, default=None
        Keyword arguments to pass to objective function.

    Returns
    -------
    p : ndarray of shape (n_params,)
        Optimum parameters.

    error : float
        Optimum.

    i : int
        Last iteration.
    

## _gradient_descent#for:i in range(it, n_iter)/assign:kwargs["compute_error"] {lead}
only compute the error when needed

## trustworthiness {doc}
Indicate to what extent the local structure is retained.

    The trustworthiness is within [0, 1]. It is defined as

    .. math::

        T(k) = 1 - \frac{2}{nk (2n - 3k - 1)} \sum^n_{i=1}
            \sum_{j \in \mathcal{N}_{i}^{k}} \max(0, (r(i, j) - k))

    where for each sample i, :math:`\mathcal{N}_{i}^{k}` are its k nearest
    neighbors in the output space, and every sample j is its :math:`r(i, j)`-th
    nearest neighbor in the input space. In other words, any unexpected nearest
    neighbors in the output space are penalised in proportion to their rank in
    the input space.

    Parameters
    ----------
    X : {array-like, sparse matrix} of shape (n_samples, n_features) or \
        (n_samples, n_samples)
        If the metric is 'precomputed' X must be a square distance
        matrix. Otherwise it contains a sample per row.

    X_embedded : {array-like, sparse matrix} of shape (n_samples, n_components)
        Embedding of the training data in low-dimensional space.

    n_neighbors : int, default=5
        The number of neighbors that will be considered. Should be fewer than
        `n_samples / 2` to ensure the trustworthiness to lies within [0, 1], as
        mentioned in [1]_. An error will be raised otherwise.

    metric : str or callable, default='euclidean'
        Which metric to use for computing pairwise distances between samples
        from the original input space. If metric is 'precomputed', X must be a
        matrix of pairwise distances or squared distances. Otherwise, for a list
        of available metrics, see the documentation of argument metric in
        `sklearn.pairwise.pairwise_distances` and metrics listed in
        `sklearn.metrics.pairwise.PAIRWISE_DISTANCE_FUNCTIONS`. Note that the
        "cosine" metric uses :func:`~sklearn.metrics.pairwise.cosine_distances`.

        .. versionadded:: 0.20

    Returns
    -------
    trustworthiness : float
        Trustworthiness of the low-dimensional embedding.

    References
    ----------
    .. [1] Jarkko Venna and Samuel Kaski. 2001. Neighborhood
           Preservation in Nonlinear Projection Methods: An Experimental Study.
           In Proceedings of the International Conference on Artificial Neural Networks
           (ICANN '01). Springer-Verlag, Berlin, Heidelberg, 485-491.

    .. [2] Laurens van der Maaten. Learning a Parametric Embedding by Preserving
           Local Structure. Proceedings of the Twelth International Conference on
           Artificial Intelligence and Statistics, PMLR 5:384-391, 2009.
    

## trustworthiness#call:np.fill_diagonal {lead}
we set the diagonal to np.inf to exclude the points themselves from
their own neighborhood

## trustworthiness#assign:ind_X_embedded {lead}
`ind_X[i]` is the index of sorted distances between i and other samples

## trustworthiness#assign:inverted_index {lead}
We build an inverted index of neighbors in the input space: For sample i,
we define `inverted_index[i]` as the inverted index of sorted distances:
inverted_index[i][ind_X[i]] = np.arange(1, n_sample + 1)

## TSNE._EXPLORATION_N_ITER {lead}
Control the number of exploration iterations with early_exaggeration on

## TSNE._N_ITER_CHECK {lead}
Control the number of iterations between progress checks

## TSNE._fit {doc}
Private function to fit the model using X as training data.

## TSNE.learning_rate_ {lead}
See issue #18018

## TSNE._fit#if:self.method == "exact"/if:self.metric == "precomputed" {lead}
Retrieve the distance matrix, either using the precomputed one or
computing it.

## TSNE._fit#if:self.method == "exact"/if:self.metric == "precomputed"/else/if:self.metric == "euclidean"/assign:distances {lead}
Euclidean is squared here, rather than using **= 2,
because euclidean_distances already calculates
squared distances, and returns np.sqrt(dist) for
squared=False.
Also, Euclidean is slower for n_jobs>1, so don't set here

## TSNE._fit#if:self.method == "exact"/assign:P {lead}
compute the joint probability distribution for the input space

## TSNE._fit#if:self.method == "exact"/else/assign:n_neighbors {lead}
Compute the number of nearest neighbors to find.
LvdM uses 3 * perplexity as the number of neighbors.
In the event that we have very small # of points
set the neighbors to n - 1.

## TSNE._fit#if:self.method == "exact"/else/assign:knn {lead}
Find the nearest neighbors for every point

## TSNE._fit#if:self.method == "exact"/else/del:knn {lead}
Free the memory used by the ball_tree

## TSNE._fit#if:self.method == "exact"/else/assign:distances_nn.data {lead}
knn return the euclidean distance but we need it squared
to be consistent with the 'exact' method. Note that the
the method was derived using the euclidean method as in the
input space. Not sure of the implication of using a different
metric.

## TSNE._fit#if:self.method == "exact"/else/assign:P {lead}
compute the joint probability distribution for the input space

## TSNE._fit#if:isinstance(self.init, np.ndarray)/elif:self.init == "pca"/call:pca.set_output {lead}
Always output a numpy array, no matter what is configured globally

## TSNE._fit#if:isinstance(self.init, np.ndarray)/elif:self.init == "pca"/assign:X_embedded~2 {lead}
PCA is rescaled so that PC1 has standard deviation 1e-4 which is
the default value for random initialization. See issue #18018.

## TSNE._fit#if:isinstance(self.init, np.ndarray)/elif:self.init == "random"/assign:X_embedded {lead}
The embedding is initialized with iid samples from Gaussians with
standard deviation 1e-4.

## TSNE._fit#assign:degrees_of_freedom {lead}
Degrees of freedom of the Student's t-distribution. The suggestion
degrees_of_freedom = n_components - 1 comes from
"Learning a Parametric Embedding by Preserving Local Structure"
Laurens van der Maaten, 2009.

## TSNE._tsne {doc}
Runs t-SNE.

## TSNE._tsne#assign:params {lead}
t-SNE minimizes the Kullback-Leiber divergence of the Gaussians P
and the Student's t-distributions Q. The optimization algorithm that
we use is batch gradient descent with two stages:
* initial optimization with early exaggeration and momentum at 0.5
* final optimization with momentum at 0.8

## TSNE._tsne#if:self.method == "barnes_hut"/assign:opt_args["kwargs"]["verbose"] {lead}
Repeat verbose argument for _kl_divergence_bh

## TSNE._tsne#if:self.method == "barnes_hut"/assign:opt_args["kwargs"]["num_threads"] {lead}
Get the number of threads for gradient computation here to
avoid recomputing it at each iteration.

## TSNE._tsne#assign:P~1 {lead}
Learning schedule (part 1): do 250 iteration with lower momentum but
higher learning rate controlled via the early exaggeration parameter

## TSNE._tsne#assign:P~2 {lead}
Learning schedule (part 2): disable early exaggeration and finish
optimization with a higher momentum at 0.8

## TSNE.n_iter_ {lead}
Save the final number of iterations

## TSNE.fit_transform {doc}
Fit X into an embedded space and return that transformed output.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features) or \
            (n_samples, n_samples)
            If the metric is 'precomputed' X must be a square distance
            matrix. Otherwise it contains a sample per row. If the method
            is 'exact', X may be a sparse matrix of type 'csr', 'csc'
            or 'coo'. If the method is 'barnes_hut' and the metric is
            'precomputed', X may be a precomputed sparse graph.

        y : None
            Ignored.

        Returns
        -------
        X_new : ndarray of shape (n_samples, n_components)
            Embedding of the training data in low-dimensional space.
        

## TSNE.fit {doc}
Fit X into an embedded space.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features) or \
            (n_samples, n_samples)
            If the metric is 'precomputed' X must be a square distance
            matrix. Otherwise it contains a sample per row. If the method
            is 'exact', X may be a sparse matrix of type 'csr', 'csc'
            or 'coo'. If the method is 'barnes_hut' and the metric is
            'precomputed', X may be a precomputed sparse graph.

        y : None
            Ignored.

        Returns
        -------
        X_new : array of shape (n_samples, n_components)
            Embedding of the training data in low-dimensional space.
        
