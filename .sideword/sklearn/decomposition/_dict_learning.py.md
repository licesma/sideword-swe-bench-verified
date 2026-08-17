---
style: numpy
---

## <module> {doc}
 Dictionary learning.


## <module> {lead}
Author: Vlad Niculae, Gael Varoquaux, Alexandre Gramfort
License: BSD 3 clause

## _sparse_encode {doc}
Generic sparse coding.

    Each column of the result is the solution to a Lasso problem.

    Parameters
    ----------
    X : ndarray of shape (n_samples, n_features)
        Data matrix.

    dictionary : ndarray of shape (n_components, n_features)
        The dictionary matrix against which to solve the sparse coding of
        the data. Some of the algorithms assume normalized rows.

    gram : ndarray of shape (n_components, n_components) or None
        Precomputed Gram matrix, `dictionary * dictionary'`
        gram can be `None` if method is 'threshold'.

    cov : ndarray of shape (n_components, n_samples), default=None
        Precomputed covariance, `dictionary * X'`.

    algorithm : {'lasso_lars', 'lasso_cd', 'lars', 'omp', 'threshold'}, \
            default='lasso_lars'
        The algorithm used:

        * `'lars'`: uses the least angle regression method
          (`linear_model.lars_path`);
        * `'lasso_lars'`: uses Lars to compute the Lasso solution;
        * `'lasso_cd'`: uses the coordinate descent method to compute the
          Lasso solution (`linear_model.Lasso`). lasso_lars will be faster if
          the estimated components are sparse;
        * `'omp'`: uses orthogonal matching pursuit to estimate the sparse
          solution;
        * `'threshold'`: squashes to zero all coefficients less than
          regularization from the projection `dictionary * data'`.

    regularization : int or float, default=None
        The regularization parameter. It corresponds to alpha when
        algorithm is `'lasso_lars'`, `'lasso_cd'` or `'threshold'`.
        Otherwise it corresponds to `n_nonzero_coefs`.

    init : ndarray of shape (n_samples, n_components), default=None
        Initialization value of the sparse code. Only used if
        `algorithm='lasso_cd'`.

    max_iter : int, default=1000
        Maximum number of iterations to perform if `algorithm='lasso_cd'` or
        `'lasso_lars'`.

    copy_cov : bool, default=True
        Whether to copy the precomputed covariance matrix; if `False`, it may
        be overwritten.

    check_input : bool, default=True
        If `False`, the input arrays `X` and dictionary will not be checked.

    verbose : int, default=0
        Controls the verbosity; the higher, the more messages.

    positive: bool, default=False
        Whether to enforce a positivity constraint on the sparse code.

        .. versionadded:: 0.20

    Returns
    -------
    code : ndarray of shape (n_components, n_features)
        The sparse codes.

    See Also
    --------
    sklearn.linear_model.lars_path
    sklearn.linear_model.orthogonal_mp
    sklearn.linear_model.Lasso
    SparseCoder
    

## _sparse_encode#if:cov is None and algorithm != "lasso_cd"/assign:copy_cov {lead}
overwriting cov is safe

## _sparse_encode#if:algorithm == "lasso_lars"/assign:alpha {trail}
account for scaling

## _sparse_encode#if:algorithm == "lasso_lars"/try/assign:lasso_lars {lead}
Not passing in verbose=max(0, verbose-1) because Lars.fit already
corrects the verbosity level.

## _sparse_encode#if:algorithm == "lasso_lars"/elif:algorithm == "lasso_cd"/assign:alpha {trail}
account for scaling

## _sparse_encode#if:algorithm == "lasso_lars"/elif:algorithm == "lasso_cd"/assign:clf {lead}
TODO: Make verbosity argument for Lasso?
sklearn.linear_model.coordinate_descent.enet_path has a verbosity
argument that we could pass in from Lasso.

## _sparse_encode#if:algorithm == "lasso_lars"/elif:algorithm == "lasso_cd"/if:init is not None/if:not init.flags["WRITEABLE"] {lead}
In some workflows using coordinate descent algorithms:
 - users might provide NumPy arrays with read-only buffers
 - `joblib` might memmap arrays making their buffer read-only
TODO: move this handling (which is currently too broad)
closer to the actual private function which need buffers to be writable.

## _sparse_encode#if:algorithm == "lasso_lars"/elif:algorithm == "lars"/try/assign:lars {lead}
Not passing in verbose=max(0, verbose-1) because Lars.fit already
corrects the verbosity level.

## sparse_encode {lead}
XXX : could be moved to the linear_model module

## sparse_encode {doc}
Sparse coding.

    Each row of the result is the solution to a sparse coding problem.
    The goal is to find a sparse array `code` such that::

        X ~= code * dictionary

    Read more in the :ref:`User Guide <SparseCoder>`.

    Parameters
    ----------
    X : array-like of shape (n_samples, n_features)
        Data matrix.

    dictionary : array-like of shape (n_components, n_features)
        The dictionary matrix against which to solve the sparse coding of
        the data. Some of the algorithms assume normalized rows for meaningful
        output.

    gram : array-like of shape (n_components, n_components), default=None
        Precomputed Gram matrix, `dictionary * dictionary'`.

    cov : array-like of shape (n_components, n_samples), default=None
        Precomputed covariance, `dictionary' * X`.

    algorithm : {'lasso_lars', 'lasso_cd', 'lars', 'omp', 'threshold'}, \
            default='lasso_lars'
        The algorithm used:

        * `'lars'`: uses the least angle regression method
          (`linear_model.lars_path`);
        * `'lasso_lars'`: uses Lars to compute the Lasso solution;
        * `'lasso_cd'`: uses the coordinate descent method to compute the
          Lasso solution (`linear_model.Lasso`). lasso_lars will be faster if
          the estimated components are sparse;
        * `'omp'`: uses orthogonal matching pursuit to estimate the sparse
          solution;
        * `'threshold'`: squashes to zero all coefficients less than
          regularization from the projection `dictionary * data'`.

    n_nonzero_coefs : int, default=None
        Number of nonzero coefficients to target in each column of the
        solution. This is only used by `algorithm='lars'` and `algorithm='omp'`
        and is overridden by `alpha` in the `omp` case. If `None`, then
        `n_nonzero_coefs=int(n_features / 10)`.

    alpha : float, default=None
        If `algorithm='lasso_lars'` or `algorithm='lasso_cd'`, `alpha` is the
        penalty applied to the L1 norm.
        If `algorithm='threshold'`, `alpha` is the absolute value of the
        threshold below which coefficients will be squashed to zero.
        If `algorithm='omp'`, `alpha` is the tolerance parameter: the value of
        the reconstruction error targeted. In this case, it overrides
        `n_nonzero_coefs`.
        If `None`, default to 1.

    copy_cov : bool, default=True
        Whether to copy the precomputed covariance matrix; if `False`, it may
        be overwritten.

    init : ndarray of shape (n_samples, n_components), default=None
        Initialization value of the sparse codes. Only used if
        `algorithm='lasso_cd'`.

    max_iter : int, default=1000
        Maximum number of iterations to perform if `algorithm='lasso_cd'` or
        `'lasso_lars'`.

    n_jobs : int, default=None
        Number of parallel jobs to run.
        ``None`` means 1 unless in a :obj:`joblib.parallel_backend` context.
        ``-1`` means using all processors. See :term:`Glossary <n_jobs>`
        for more details.

    check_input : bool, default=True
        If `False`, the input arrays X and dictionary will not be checked.

    verbose : int, default=0
        Controls the verbosity; the higher, the more messages.

    positive : bool, default=False
        Whether to enforce positivity when finding the encoding.

        .. versionadded:: 0.20

    Returns
    -------
    code : ndarray of shape (n_samples, n_components)
        The sparse codes.

    See Also
    --------
    sklearn.linear_model.lars_path : Compute Least Angle Regression or Lasso
        path using LARS algorithm.
    sklearn.linear_model.orthogonal_mp : Solves Orthogonal Matching Pursuit problems.
    sklearn.linear_model.Lasso : Train Linear Model with L1 prior as regularizer.
    SparseCoder : Find a sparse representation of data from a fixed precomputed
        dictionary.
    

## sparse_encode#assign:code {lead}
Enter parallel code block

## _update_dict {doc}
Update the dense dictionary factor in place.

    Parameters
    ----------
    dictionary : ndarray of shape (n_components, n_features)
        Value of the dictionary at the previous iteration.

    Y : ndarray of shape (n_samples, n_features)
        Data matrix.

    code : ndarray of shape (n_samples, n_components)
        Sparse coding of the data against which to optimize the dictionary.

    A : ndarray of shape (n_components, n_components), default=None
        Together with `B`, sufficient stats of the online model to update the
        dictionary.

    B : ndarray of shape (n_features, n_components), default=None
        Together with `A`, sufficient stats of the online model to update the
        dictionary.

    verbose: bool, default=False
        Degree of output the procedure will print.

    random_state : int, RandomState instance or None, default=None
        Used for randomly initializing the dictionary. Pass an int for
        reproducible results across multiple function calls.
        See :term:`Glossary <random_state>`.

    positive : bool, default=False
        Whether to enforce positivity when finding the dictionary.

        .. versionadded:: 0.20
    

## _update_dict#for:k in range(n_components)/if:A[k, k] > 1e-6/assign:dictionary[k] {lead}
1e-6 is arbitrary but consistent with the spams implementation

## _update_dict#for:k in range(n_components)/if:A[k, k] > 1e-6/else/assign:newd {lead}
kth atom is almost never used -> sample a new one from the data

## _update_dict#for:k in range(n_components)/if:A[k, k] > 1e-6/else/assign:noise_level {lead}
add small noise to avoid making the sparse coding ill conditioned

## _update_dict#for:k in range(n_components)/if:A[k, k] > 1e-6/else/assign:noise_level {trail}
avoid 0 std

## _update_dict#for:k in range(n_components)/assign:dictionary[k] {lead}
Projection on the constraint set ||V_k|| <= 1

## _dict_learning {doc}
Main dictionary learning algorithm

## _dict_learning#if:code_init is not None and dict_init is not None {lead}
Init the code and the dictionary with SVD of Y

## _dict_learning#if:code_init is not None and dict_init is not None/assign:dictionary {lead}
Don't copy V, it will happen below

## _dict_learning#if:code_init is not None and dict_init is not None/else/assign:code, dictionary {lead}
flip the initial code's sign to enforce deterministic output

## _dict_learning#if:n_components <= r {trail}
True even if n_components=None

## _dict_learning#assign:dictionary {lead}
Fortran-order dict better suited for the sparse coding which is the
bottleneck of this algorithm.

## _dict_learning#assign:ii {lead}
If max_iter is 0, number of iterations returned should be zero

## _dict_learning#for:ii in range(max_iter)/assign:code {lead}
Update code

## _dict_learning#for:ii in range(max_iter)/call:_update_dict {lead}
Update dictionary in place

## _dict_learning#for:ii in range(max_iter)/assign:current_cost {lead}
Cost function

## _dict_learning#for:ii in range(max_iter)/if:ii > 0/if:dE < tol * errors[-1] {lead}
assert(dE >= -tol * errors[-1])

## _dict_learning#for:ii in range(max_iter)/if:ii > 0/if:dE < tol * errors[-1]/if:verbose == 1/call:print {lead}
A line return

## dict_learning_online {doc}
Solve a dictionary learning matrix factorization problem online.

    Finds the best dictionary and the corresponding sparse code for
    approximating the data matrix X by solving::

        (U^*, V^*) = argmin 0.5 || X - U V ||_Fro^2 + alpha * || U ||_1,1
                     (U,V)
                     with || V_k ||_2 = 1 for all  0 <= k < n_components

    where V is the dictionary and U is the sparse code. ||.||_Fro stands for
    the Frobenius norm and ||.||_1,1 stands for the entry-wise matrix norm
    which is the sum of the absolute values of all the entries in the matrix.
    This is accomplished by repeatedly iterating over mini-batches by slicing
    the input data.

    Read more in the :ref:`User Guide <DictionaryLearning>`.

    Parameters
    ----------
    X : ndarray of shape (n_samples, n_features)
        Data matrix.

    n_components : int or None, default=2
        Number of dictionary atoms to extract. If None, then ``n_components``
        is set to ``n_features``.

    alpha : float, default=1
        Sparsity controlling parameter.

    n_iter : int, default=100
        Number of mini-batch iterations to perform.

        .. deprecated:: 1.1
           `n_iter` is deprecated in 1.1 and will be removed in 1.4. Use
           `max_iter` instead.

    max_iter : int, default=None
        Maximum number of iterations over the complete dataset before
        stopping independently of any early stopping criterion heuristics.
        If ``max_iter`` is not None, ``n_iter`` is ignored.

        .. versionadded:: 1.1

    return_code : bool, default=True
        Whether to also return the code U or just the dictionary `V`.

    dict_init : ndarray of shape (n_components, n_features), default=None
        Initial values for the dictionary for warm restart scenarios.
        If `None`, the initial values for the dictionary are created
        with an SVD decomposition of the data via :func:`~sklearn.utils.randomized_svd`.

    callback : callable, default=None
        A callable that gets invoked at the end of each iteration.

    batch_size : int, default=256
        The number of samples to take in each batch.

        .. versionchanged:: 1.3
           The default value of `batch_size` changed from 3 to 256 in version 1.3.

    verbose : bool, default=False
        To control the verbosity of the procedure.

    shuffle : bool, default=True
        Whether to shuffle the data before splitting it in batches.

    n_jobs : int, default=None
        Number of parallel jobs to run.
        ``None`` means 1 unless in a :obj:`joblib.parallel_backend` context.
        ``-1`` means using all processors. See :term:`Glossary <n_jobs>`
        for more details.

    method : {'lars', 'cd'}, default='lars'
        * `'lars'`: uses the least angle regression method to solve the lasso
          problem (`linear_model.lars_path`);
        * `'cd'`: uses the coordinate descent method to compute the
          Lasso solution (`linear_model.Lasso`). Lars will be faster if
          the estimated components are sparse.

    iter_offset : int, default=0
        Number of previous iterations completed on the dictionary used for
        initialization.

        .. deprecated:: 1.1
           `iter_offset` serves internal purpose only and will be removed in 1.4.

    random_state : int, RandomState instance or None, default=None
        Used for initializing the dictionary when ``dict_init`` is not
        specified, randomly shuffling the data when ``shuffle`` is set to
        ``True``, and updating the dictionary. Pass an int for reproducible
        results across multiple function calls.
        See :term:`Glossary <random_state>`.

    return_inner_stats : bool, default=False
        Return the inner statistics A (dictionary covariance) and B
        (data approximation). Useful to restart the algorithm in an
        online setting. If `return_inner_stats` is `True`, `return_code` is
        ignored.

        .. deprecated:: 1.1
           `return_inner_stats` serves internal purpose only and will be removed in 1.4.

    inner_stats : tuple of (A, B) ndarrays, default=None
        Inner sufficient statistics that are kept by the algorithm.
        Passing them at initialization is useful in online settings, to
        avoid losing the history of the evolution.
        `A` `(n_components, n_components)` is the dictionary covariance matrix.
        `B` `(n_features, n_components)` is the data approximation matrix.

        .. deprecated:: 1.1
           `inner_stats` serves internal purpose only and will be removed in 1.4.

    return_n_iter : bool, default=False
        Whether or not to return the number of iterations.

        .. deprecated:: 1.1
           `return_n_iter` will be removed in 1.4 and n_iter will never be returned.

    positive_dict : bool, default=False
        Whether to enforce positivity when finding the dictionary.

        .. versionadded:: 0.20

    positive_code : bool, default=False
        Whether to enforce positivity when finding the code.

        .. versionadded:: 0.20

    method_max_iter : int, default=1000
        Maximum number of iterations to perform when solving the lasso problem.

        .. versionadded:: 0.22

    tol : float, default=1e-3
        Control early stopping based on the norm of the differences in the
        dictionary between 2 steps. Used only if `max_iter` is not None.

        To disable early stopping based on changes in the dictionary, set
        `tol` to 0.0.

        .. versionadded:: 1.1

    max_no_improvement : int, default=10
        Control early stopping based on the consecutive number of mini batches
        that does not yield an improvement on the smoothed cost function. Used only if
        `max_iter` is not None.

        To disable convergence detection based on cost function, set
        `max_no_improvement` to None.

        .. versionadded:: 1.1

    Returns
    -------
    code : ndarray of shape (n_samples, n_components),
        The sparse code (only returned if `return_code=True`).

    dictionary : ndarray of shape (n_components, n_features),
        The solutions to the dictionary learning problem.

    n_iter : int
        Number of iterations run. Returned only if `return_n_iter` is
        set to `True`.

    See Also
    --------
    dict_learning : Solve a dictionary learning matrix factorization problem.
    DictionaryLearning : Find a dictionary that sparsely encodes data.
    MiniBatchDictionaryLearning : A faster, less accurate, version of the dictionary
        learning algorithm.
    SparsePCA : Sparse Principal Components Analysis.
    MiniBatchSparsePCA : Mini-batch Sparse Principal Components Analysis.
    

## dict_learning_online#assign:n_iter {lead}
TODO(1.4) remove the whole old behavior
Fallback to old behavior

## dict_learning_online#assign:alpha {lead}
Avoid integer division problems

## dict_learning_online#if:dict_init is not None {lead}
Init V with SVD of X

## dict_learning_online#assign:dictionary~1 {lead}
Fortran-order dict better suited for the sparse coding which is the
bottleneck of this algorithm.

## dict_learning_online#if:inner_stats is None {lead}
The covariance of the dictionary

## dict_learning_online#if:inner_stats is None/assign:B {lead}
The data approximation

## dict_learning_online#assign:ii {lead}
If n_iter is zero, we need to return zero.

## dict_learning_online#for:ii, batch in zip(range(iter_offset, iter_offset + n_iter), batches)/if:ii < batch_size - 1 {lead}
Update the auxiliary variables

## dict_learning_online#for:ii, batch in zip(range(iter_offset, iter_offset + n_iter), batches)/call:_update_dict {lead}
Update dictionary in place

## dict_learning_online#for:ii, batch in zip(range(iter_offset, iter_offset + n_iter), batches)/if:callback is not None {lead}
Maybe we need a stopping criteria based on the amount of
modification in the dictionary

## dict_learning {doc}
Solve a dictionary learning matrix factorization problem.

    Finds the best dictionary and the corresponding sparse code for
    approximating the data matrix X by solving::

        (U^*, V^*) = argmin 0.5 || X - U V ||_Fro^2 + alpha * || U ||_1,1
                     (U,V)
                    with || V_k ||_2 = 1 for all  0 <= k < n_components

    where V is the dictionary and U is the sparse code. ||.||_Fro stands for
    the Frobenius norm and ||.||_1,1 stands for the entry-wise matrix norm
    which is the sum of the absolute values of all the entries in the matrix.

    Read more in the :ref:`User Guide <DictionaryLearning>`.

    Parameters
    ----------
    X : array-like of shape (n_samples, n_features)
        Data matrix.

    n_components : int
        Number of dictionary atoms to extract.

    alpha : int or float
        Sparsity controlling parameter.

    max_iter : int, default=100
        Maximum number of iterations to perform.

    tol : float, default=1e-8
        Tolerance for the stopping condition.

    method : {'lars', 'cd'}, default='lars'
        The method used:

        * `'lars'`: uses the least angle regression method to solve the lasso
           problem (`linear_model.lars_path`);
        * `'cd'`: uses the coordinate descent method to compute the
          Lasso solution (`linear_model.Lasso`). Lars will be faster if
          the estimated components are sparse.

    n_jobs : int, default=None
        Number of parallel jobs to run.
        ``None`` means 1 unless in a :obj:`joblib.parallel_backend` context.
        ``-1`` means using all processors. See :term:`Glossary <n_jobs>`
        for more details.

    dict_init : ndarray of shape (n_components, n_features), default=None
        Initial value for the dictionary for warm restart scenarios. Only used
        if `code_init` and `dict_init` are not None.

    code_init : ndarray of shape (n_samples, n_components), default=None
        Initial value for the sparse code for warm restart scenarios. Only used
        if `code_init` and `dict_init` are not None.

    callback : callable, default=None
        Callable that gets invoked every five iterations.

    verbose : bool, default=False
        To control the verbosity of the procedure.

    random_state : int, RandomState instance or None, default=None
        Used for randomly initializing the dictionary. Pass an int for
        reproducible results across multiple function calls.
        See :term:`Glossary <random_state>`.

    return_n_iter : bool, default=False
        Whether or not to return the number of iterations.

    positive_dict : bool, default=False
        Whether to enforce positivity when finding the dictionary.

        .. versionadded:: 0.20

    positive_code : bool, default=False
        Whether to enforce positivity when finding the code.

        .. versionadded:: 0.20

    method_max_iter : int, default=1000
        Maximum number of iterations to perform.

        .. versionadded:: 0.22

    Returns
    -------
    code : ndarray of shape (n_samples, n_components)
        The sparse code factor in the matrix factorization.

    dictionary : ndarray of shape (n_components, n_features),
        The dictionary factor in the matrix factorization.

    errors : array
        Vector of errors at each iteration.

    n_iter : int
        Number of iterations run. Returned only if `return_n_iter` is
        set to True.

    See Also
    --------
    dict_learning_online : Solve a dictionary learning matrix factorization
        problem online.
    DictionaryLearning : Find a dictionary that sparsely encodes data.
    MiniBatchDictionaryLearning : A faster, less accurate version
        of the dictionary learning algorithm.
    SparsePCA : Sparse Principal Components Analysis.
    MiniBatchSparsePCA : Mini-batch Sparse Principal Components Analysis.
    

## _BaseSparseCoding {doc}
Base class from SparseCoder and DictionaryLearning algorithms.

## _BaseSparseCoding._transform {doc}
Private method allowing to accommodate both DictionaryLearning and
        SparseCoder.

## _BaseSparseCoding._transform#if:self.split_sign/assign:n_samples, n_features {lead}
feature vector is split into a positive and negative side

## _BaseSparseCoding.transform {doc}
Encode the data as a sparse combination of the dictionary atoms.

        Coding method is determined by the object parameter
        `transform_algorithm`.

        Parameters
        ----------
        X : ndarray of shape (n_samples, n_features)
            Test data to be transformed, must have the same number of
            features as the data used to train the model.

        Returns
        -------
        X_new : ndarray of shape (n_samples, n_components)
            Transformed data.
        

## SparseCoder.fit {doc}
Do nothing and return the estimator unchanged.

        This method is just there to implement the usual API and hence
        work in pipelines.

        Parameters
        ----------
        X : Ignored
            Not used, present for API consistency by convention.

        y : Ignored
            Not used, present for API consistency by convention.

        Returns
        -------
        self : object
            Returns the instance itself.
        

## SparseCoder.transform {doc}
Encode the data as a sparse combination of the dictionary atoms.

        Coding method is determined by the object parameter
        `transform_algorithm`.

        Parameters
        ----------
        X : ndarray of shape (n_samples, n_features)
            Training vector, where `n_samples` is the number of samples
            and `n_features` is the number of features.

        y : Ignored
            Not used, present for API consistency by convention.

        Returns
        -------
        X_new : ndarray of shape (n_samples, n_components)
            Transformed data.
        

## SparseCoder.n_components_ {doc}
Number of atoms.

## SparseCoder.n_features_in_ {doc}
Number of features seen during `fit`.

## SparseCoder._n_features_out {doc}
Number of transformed output features.

## DictionaryLearning.fit {doc}
Fit the model from data in X.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Training vector, where `n_samples` is the number of samples
            and `n_features` is the number of features.

        y : Ignored
            Not used, present for API consistency by convention.

        Returns
        -------
        self : object
            Returns the instance itself.
        

## DictionaryLearning.fit_transform {doc}
Fit the model from data in X and return the transformed data.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Training vector, where `n_samples` is the number of samples
            and `n_features` is the number of features.

        y : Ignored
            Not used, present for API consistency by convention.

        Returns
        -------
        V : ndarray of shape (n_samples, n_components)
            Transformed data.
        

## DictionaryLearning._n_features_out {doc}
Number of transformed output features.

## MiniBatchDictionaryLearning._n_components {lead}
n_components

## MiniBatchDictionaryLearning._check_params#call:_check_positive_coding {lead}
fit_algorithm

## MiniBatchDictionaryLearning._batch_size {lead}
batch_size

## MiniBatchDictionaryLearning._initialize_dict {doc}
Initialization of the dictionary.

## MiniBatchDictionaryLearning._initialize_dict#if:self.dict_init is not None/else/assign:_, S, dictionary {lead}
Init V with SVD of X

## MiniBatchDictionaryLearning._update_inner_stats {doc}
Update the inner stats inplace.

## MiniBatchDictionaryLearning._minibatch_step {doc}
Perform the update on the dictionary for one minibatch.

## MiniBatchDictionaryLearning._minibatch_step#assign:code {lead}
Compute code for this batch

## MiniBatchDictionaryLearning._minibatch_step#call:self._update_inner_stats {lead}
Update inner stats

## MiniBatchDictionaryLearning._minibatch_step#call:_update_dict {lead}
Update dictionary

## MiniBatchDictionaryLearning._check_convergence {doc}
Helper function to encapsulate the early stopping logic.

        Early stopping is based on two factors:
        - A small change of the dictionary between two minibatch updates. This is
          controlled by the tol parameter.
        - No more improvement on a smoothed estimate of the objective function for a
          a certain number of consecutive minibatch updates. This is controlled by
          the max_no_improvement parameter.
        

## MiniBatchDictionaryLearning._check_convergence#assign:step {lead}
counts steps starting from 1 for user friendly verbose mode.

## MiniBatchDictionaryLearning._check_convergence#if:step <= min(100, n_samples / batch_size) {lead}
Ignore 100 first steps or 1 epoch to avoid initializing the ewa_cost with a
too bad value

## MiniBatchDictionaryLearning._check_convergence#if:self._ewa_cost is None {lead}
Compute an Exponentially Weighted Average of the cost function to
monitor the convergence while discarding minibatch-local stochastic
variability: https://en.wikipedia.org/wiki/Moving_average

## MiniBatchDictionaryLearning._check_convergence#assign:dict_diff {lead}
Early stopping based on change of dictionary

## MiniBatchDictionaryLearning._check_convergence#if:self._ewa_cost_min is None or self._ewa_cost < self._ewa_cost_min {lead}
Early stopping heuristic due to lack of improvement on smoothed
cost function

## MiniBatchDictionaryLearning.fit {doc}
Fit the model from data in X.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Training vector, where `n_samples` is the number of samples
            and `n_features` is the number of features.

        y : Ignored
            Not used, present for API consistency by convention.

        Returns
        -------
        self : object
            Returns the instance itself.
        

## MiniBatchDictionaryLearning._A {lead}
Inner stats

## MiniBatchDictionaryLearning.fit#if:self.max_iter is not None/assign:self._ewa_cost {lead}
Attributes to monitor the convergence

## MiniBatchDictionaryLearning.fit#if:self.max_iter is not None/assign:i {trail}
to allow max_iter = 0

## MiniBatchDictionaryLearning.fit#if:self.max_iter is not None/for:i, batch in zip(range(n_steps), batches)/if:self.callback is not None {lead}
XXX callback param added for backward compat in #18975 but a common
unified callback API should be preferred

## MiniBatchDictionaryLearning.fit#if:self.max_iter is not None/else/assign:n_iter {lead}
TODO remove this branch in 1.3

## MiniBatchDictionaryLearning.partial_fit {doc}
Update the model using the data in X as a mini-batch.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Training vector, where `n_samples` is the number of samples
            and `n_features` is the number of features.

        y : Ignored
            Not used, present for API consistency by convention.

        Returns
        -------
        self : object
            Return the instance itself.
        

## MiniBatchDictionaryLearning.partial_fit#if:not has_components~2/call:self._check_params {lead}
This instance has not been fitted yet (fit or partial_fit)

## MiniBatchDictionaryLearning._n_features_out {doc}
Number of transformed output features.
