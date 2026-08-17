---
style: numpy
---

## <module> {lead}
Author: Alexandre Gramfort <alexandre.gramfort@inria.fr>
        Fabian Pedregosa <fabian.pedregosa@inria.fr>
        Olivier Grisel <olivier.grisel@ensta.org>
        Gael Varoquaux <gael.varoquaux@inria.fr>

License: BSD 3 clause

## <module>#import:. {lead}
mypy error: Module 'sklearn.linear_model' has no attribute '_cd_fast'

## _set_order {doc}
Change the order of X and y if necessary.

    Parameters
    ----------
    X : {array-like, sparse matrix} of shape (n_samples, n_features)
        Training data.

    y : ndarray of shape (n_samples,)
        Target values.

    order : {None, 'C', 'F'}
        If 'C', dense arrays are returned as C-ordered, sparse matrices in csr
        format. If 'F', dense arrays are return as F-ordered, sparse matrices
        in csc format.

    Returns
    -------
    X : {array-like, sparse matrix} of shape (n_samples, n_features)
        Training data with guaranteed order.

    y : ndarray of shape (n_samples,)
        Target values with guaranteed order.
    

## _alpha_grid {lead}
\##############################################################################
Paths functions

## _alpha_grid {doc}
Compute the grid of alpha values for elastic net parameter search

    Parameters
    ----------
    X : {array-like, sparse matrix} of shape (n_samples, n_features)
        Training data. Pass directly as Fortran-contiguous data to avoid
        unnecessary memory duplication

    y : ndarray of shape (n_samples,) or (n_samples, n_outputs)
        Target values

    Xy : array-like of shape (n_features,) or (n_features, n_outputs),\
         default=None
        Xy = np.dot(X.T, y) that can be precomputed.

    l1_ratio : float, default=1.0
        The elastic net mixing parameter, with ``0 < l1_ratio <= 1``.
        For ``l1_ratio = 0`` the penalty is an L2 penalty. (currently not
        supported) ``For l1_ratio = 1`` it is an L1 penalty. For
        ``0 < l1_ratio <1``, the penalty is a combination of L1 and L2.

    eps : float, default=1e-3
        Length of the path. ``eps=1e-3`` means that
        ``alpha_min / alpha_max = 1e-3``

    n_alphas : int, default=100
        Number of alphas along the regularization path

    fit_intercept : bool, default=True
        Whether to fit an intercept or not

    copy_X : bool, default=True
        If ``True``, X will be copied; else, it may be overwritten.
    

## _alpha_grid#if:Xy is None/if:not X_sparse/assign:X, y, _, _, _ {lead}
X can be touched inplace thanks to the above line

## _alpha_grid#if:Xy is None/if:sparse_center/assign:_, _, X_offset, _, X_scale {lead}
Workaround to find alpha_max for sparse matrices.
since we should not destroy the sparsity of such matrices.

## enet_path {doc}
Compute elastic net path with coordinate descent.

    The elastic net optimization function varies for mono and multi-outputs.

    For mono-output tasks it is::

        1 / (2 * n_samples) * ||y - Xw||^2_2
        + alpha * l1_ratio * ||w||_1
        + 0.5 * alpha * (1 - l1_ratio) * ||w||^2_2

    For multi-output tasks it is::

        (1 / (2 * n_samples)) * ||Y - XW||_Fro^2
        + alpha * l1_ratio * ||W||_21
        + 0.5 * alpha * (1 - l1_ratio) * ||W||_Fro^2

    Where::

        ||W||_21 = \\sum_i \\sqrt{\\sum_j w_{ij}^2}

    i.e. the sum of norm of each row.

    Read more in the :ref:`User Guide <elastic_net>`.

    Parameters
    ----------
    X : {array-like, sparse matrix} of shape (n_samples, n_features)
        Training data. Pass directly as Fortran-contiguous data to avoid
        unnecessary memory duplication. If ``y`` is mono-output then ``X``
        can be sparse.

    y : {array-like, sparse matrix} of shape (n_samples,) or \
        (n_samples, n_targets)
        Target values.

    l1_ratio : float, default=0.5
        Number between 0 and 1 passed to elastic net (scaling between
        l1 and l2 penalties). ``l1_ratio=1`` corresponds to the Lasso.

    eps : float, default=1e-3
        Length of the path. ``eps=1e-3`` means that
        ``alpha_min / alpha_max = 1e-3``.

    n_alphas : int, default=100
        Number of alphas along the regularization path.

    alphas : ndarray, default=None
        List of alphas where to compute the models.
        If None alphas are set automatically.

    precompute : 'auto', bool or array-like of shape \
            (n_features, n_features), default='auto'
        Whether to use a precomputed Gram matrix to speed up
        calculations. If set to ``'auto'`` let us decide. The Gram
        matrix can also be passed as argument.

    Xy : array-like of shape (n_features,) or (n_features, n_targets),\
         default=None
        Xy = np.dot(X.T, y) that can be precomputed. It is useful
        only when the Gram matrix is precomputed.

    copy_X : bool, default=True
        If ``True``, X will be copied; else, it may be overwritten.

    coef_init : ndarray of shape (n_features, ), default=None
        The initial values of the coefficients.

    verbose : bool or int, default=False
        Amount of verbosity.

    return_n_iter : bool, default=False
        Whether to return the number of iterations or not.

    positive : bool, default=False
        If set to True, forces coefficients to be positive.
        (Only allowed when ``y.ndim == 1``).

    check_input : bool, default=True
        If set to False, the input validation checks are skipped (including the
        Gram matrix when provided). It is assumed that they are handled
        by the caller.

    **params : kwargs
        Keyword arguments passed to the coordinate descent solver.

    Returns
    -------
    alphas : ndarray of shape (n_alphas,)
        The alphas along the path where models are computed.

    coefs : ndarray of shape (n_features, n_alphas) or \
            (n_targets, n_features, n_alphas)
        Coefficients along the path.

    dual_gaps : ndarray of shape (n_alphas,)
        The dual gaps at the end of the optimization for each alpha.

    n_iters : list of int
        The number of iterations taken by the coordinate descent optimizer to
        reach the specified tolerance for each alpha.
        (Is returned when ``return_n_iter`` is set to True).

    See Also
    --------
    MultiTaskElasticNet : Multi-task ElasticNet model trained with L1/L2 mixed-norm \
    as regularizer.
    MultiTaskElasticNetCV : Multi-task L1/L2 ElasticNet with built-in cross-validation.
    ElasticNet : Linear regression with combined L1 and L2 priors as regularizer.
    ElasticNetCV : Elastic Net model with iterative fitting along a regularization path.

    Notes
    -----
    For an example, see
    :ref:`examples/linear_model/plot_lasso_coordinate_descent_path.py
    <sphx_glr_auto_examples_linear_model_plot_lasso_coordinate_descent_path.py>`.
    

## enet_path#if:check_input~1 {lead}
We expect X and y to be already Fortran ordered when bypassing
checks

## enet_path#if:check_input~1/if:Xy is not None/assign:Xy {lead}
Xy should be a 1d contiguous array or a 2D C ordered array

## enet_path#if:not multi_output and sparse.isspmatrix(X) {lead}
MultiTaskElasticNet does not support sparse matrices

## enet_path#if:not multi_output and sparse.isspmatrix(X)/if:X_offset_param is not None/assign:X_sparse_scaling~1 {lead}
As sparse matrices are not actually centered we need this to be passed to
the CD solver.

## enet_path#if:check_input~2 {lead}
X should have been passed through _pre_fit already if function is called
from ElasticNet.fit

## enet_path#if:alphas is None/assign:alphas {lead}
No need to normalize of fit_intercept: it has been done
above

## enet_path#if:alphas is None/elif:len(alphas) > 1/assign:alphas/arg:alphas {trail}
make sure alphas are properly ordered

## enet_path#for:i, alpha in enumerate(alphas)/assign:l1_reg {lead}
account for n_samples scaling in objectives between here and cd_fast

## enet_path#for:i, alpha in enumerate(alphas)/if:not multi_output and sparse.isspmatrix(X)/elif:isinstance(precompute, np.ndarray)/if:check_input {lead}
We expect precompute to be already Fortran ordered when bypassing
checks

## enet_path#for:i, alpha in enumerate(alphas)/assign:dual_gaps[i] {lead}
we correct the scale of the returned dual gap, as the objective
in cd_fast is n_samples * the objective in this docstring.

## ElasticNet {lead}
\##############################################################################
ElasticNet model

## ElasticNet.fit {doc}
Fit model with coordinate descent.

        Parameters
        ----------
        X : {ndarray, sparse matrix} of (n_samples, n_features)
            Data.

        y : {ndarray, sparse matrix} of shape (n_samples,) or \
            (n_samples, n_targets)
            Target. Will be cast to X's dtype if necessary.

        sample_weight : float or array-like of shape (n_samples,), default=None
            Sample weights. Internally, the `sample_weight` vector will be
            rescaled to sum to `n_samples`.

            .. versionadded:: 0.23

        check_input : bool, default=True
            Allow to bypass several input checking.
            Don't use this parameter unless you know what you do.

        Returns
        -------
        self : object
            Fitted estimator.

        Notes
        -----
        Coordinate descent is an algorithm that considers each column of
        data at a time hence it will automatically convert the X input
        as a Fortran-contiguous numpy array if necessary.

        To avoid memory re-allocation it is advised to allocate the
        initial data in memory directly using that format.
        

## ElasticNet.fit#assign:X_copied {lead}
Remember if X is copied

## ElasticNet.fit#if:check_input {lead}
We expect X and y to be float64 or float32 Fortran ordered arrays
when bypassing checks

## ElasticNet.fit#if:sample_weight is not None/assign:sample_weight {lead}
TLDR: Rescale sw to sum up to n_samples.
Long: The objective function of Enet

   1/2 * np.average(squared error, weights=sw)
   + alpha * penalty                                             (1)

is invariant under rescaling of sw.
But enet_path coordinate descent minimizes

    1/2 * sum(squared error) + alpha' * penalty                  (2)

and therefore sets

    alpha' = n_samples * alpha                                   (3)

inside its function body, which results in objective (2) being
equivalent to (1) in case of no sw.
With sw, however, enet_path should set

    alpha' = sum(sw) * alpha                                     (4)

Therefore, we use the freedom of Eq. (1) to rescale sw before
calling enet_path, i.e.

    sw *= n_samples / sum(sw)

such that sum(sw) = n_samples. This way, (3) and (4) are the same.

## ElasticNet.fit#if:sample_weight is not None/assign:sample_weight {post}
Note: Alternatively, we could also have rescaled alpha instead
of sample_weight:

    alpha *= np.sum(sample_weight) / n_samples

## ElasticNet.fit#assign:should_copy {lead}
Ensure copying happens only once, don't do it again if done above.
X and y will be rescaled if sample_weight is not None, order='F'
ensures that the returned X and y are still F-contiguous.

## ElasticNet.fit#if:check_input or sample_weight is not None {lead}
coordinate descent needs F-ordered arrays and _pre_fit might have
called _rescale_data

## ElasticNet.fit#for:k in range(n_targets)/assign:_, this_coef, this_dual_gap, this_iter/arg:tol {lead}
from here on **params

## ElasticNet.fit#if:not all(np.isfinite(w).all() for w in [self.coef_, self.intercept_]) {lead}
check for finiteness of coefficients

## ElasticNet.fit#return {lead}
return self for chaining fit and predict calls

## ElasticNet.sparse_coef_ {doc}
Sparse representation of the fitted `coef_`.

## ElasticNet._decision_function {doc}
Decision function of the linear model.

        Parameters
        ----------
        X : numpy array or scipy.sparse matrix of shape (n_samples, n_features)

        Returns
        -------
        T : ndarray of shape (n_samples,)
            The predicted decision function.
        

## Lasso {lead}
\##############################################################################
Lasso model

## _path_residuals {lead}
\##############################################################################
Functions for CV with paths functions

## _path_residuals {doc}
Returns the MSE for the models computed by 'path'.

    Parameters
    ----------
    X : {array-like, sparse matrix} of shape (n_samples, n_features)
        Training data.

    y : array-like of shape (n_samples,) or (n_samples, n_targets)
        Target values.

    sample_weight : None or array-like of shape (n_samples,)
        Sample weights.

    train : list of indices
        The indices of the train set.

    test : list of indices
        The indices of the test set.

    path : callable
        Function returning a list of models on the path. See
        enet_path for an example of signature.

    path_params : dictionary
        Parameters passed to the path function.

    alphas : array-like, default=None
        Array of float that is used for cross-validation. If not
        provided, computed using 'path'.

    l1_ratio : float, default=1
        float between 0 and 1 passed to ElasticNet (scaling between
        l1 and l2 penalties). For ``l1_ratio = 0`` the penalty is an
        L2 penalty. For ``l1_ratio = 1`` it is an L1 penalty. For ``0
        < l1_ratio < 1``, the penalty is a combination of L1 and L2.

    X_order : {'F', 'C'}, default=None
        The order of the arrays expected by the path function to
        avoid memory copies.

    dtype : a numpy dtype, default=None
        The dtype of the arrays expected by the path function to
        avoid memory copies.
    

## _path_residuals#if:sample_weight is None~1/else/assign:sw_train~2 {lead}
TLDR: Rescale sw_train to sum up to n_samples on the training set.
See TLDR and long comment inside ElasticNet.fit.

## _path_residuals#if:sample_weight is None~1/else/assign:sw_train~2 {post}
Note: Alternatively, we could also have rescaled alpha instead
of sample_weight:

    alpha *= np.sum(sample_weight) / n_samples

## _path_residuals#if:not sparse.issparse(X)/for:array, array_input in ( (X_train, X), (y_train, y), (X_test, X), (y_test, y), )/if:array.base is not array_input and not array.flags["WRITEABLE"]/call:array.setflags {lead}
fancy indexing should create a writable copy but it doesn't
for read-only memmaps (cf. numpy#14132).

## _path_residuals#if:y.ndim == 1~1/else/assign:precompute {lead}
No Gram variant of multi-task exists right now.
Fall back to default enet_multitask

## _path_residuals#assign:path_params["sample_weight"] {lead}
needed for sparse cd solver

## _path_residuals#assign:X_train~2 {lead}
Do the ordering and type casting here, as if it is done in the path,
X is copied and a reference is kept here

## _path_residuals#if:y.ndim == 1~2/assign:coefs {lead}
Doing this so that it becomes coherent with multioutput.

## LinearModelCV {doc}
Base class for iterative model fitting along a regularization path.

## LinearModelCV._get_estimator {doc}
Model to be fitted after the best alpha has been determined.

## LinearModelCV._is_multitask {doc}
Bool indicating if class is meant for multidimensional target.

## LinearModelCV.path {doc}
Compute path with coordinate descent.

## LinearModelCV.fit {doc}
Fit linear model with coordinate descent.

        Fit is on grid of alphas and best alpha estimated by cross-validation.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training data. Pass directly as Fortran-contiguous data
            to avoid unnecessary memory duplication. If y is mono-output,
            X can be sparse.

        y : array-like of shape (n_samples,) or (n_samples, n_targets)
            Target values.

        sample_weight : float or array-like of shape (n_samples,), \
                default=None
            Sample weights used for fitting and evaluation of the weighted
            mean squared error of each cv-fold. Note that the cross validated
            MSE that is finally used to find the best model is the unweighted
            mean over the (weighted) MSEs of each test fold.

        Returns
        -------
        self : object
            Returns an instance of fitted model.
        

## LinearModelCV.fit#assign:copy_X {lead}
This makes sure that there is no duplication in memory.
Dealing right with copy_X is important in the following:
Multiple functions touch X and subsamples of X and can induce a
lot of duplication of memory

## LinearModelCV.fit#if:isinstance(X, np.ndarray) or sparse.isspmatrix(X)/assign:reference_to_old_X {lead}
Keep a reference to X

## LinearModelCV.fit#if:isinstance(X, np.ndarray) or sparse.isspmatrix(X)/assign:reference_to_old_X {post}
Let us not impose fortran ordering so far: it is
not useful for the cross-validation loop and will be done
by the model fitting itself

## LinearModelCV.fit#if:isinstance(X, np.ndarray) or sparse.isspmatrix(X)/assign:check_X_params {lead}
Need to validate separately here.
We can't pass multi_output=True because that would allow y to be
csr. We also want to allow y to be 64 or 32 but check_X_y only
allows to convert for 64.

## LinearModelCV.fit#if:isinstance(X, np.ndarray) or sparse.isspmatrix(X)/if:sparse.isspmatrix(X)/if:hasattr(reference_to_old_X, "data") and not np.may_share_memory( reference_to_old_X.data, X.data )/assign:copy_X {lead}
X is a sparse matrix and has been copied

## LinearModelCV.fit#if:isinstance(X, np.ndarray) or sparse.isspmatrix(X)/if:sparse.isspmatrix(X)/elif:not np.may_share_memory(reference_to_old_X, X)/assign:copy_X {lead}
X has been copied

## LinearModelCV.fit#if:isinstance(X, np.ndarray) or sparse.isspmatrix(X)/else/assign:check_X_params {lead}
Need to validate separately here.
We can't pass multi_output=True because that would allow y to be
csr. We also want to allow y to be 64 or 32 but check_X_y only
allows to convert for 64.

## LinearModelCV.fit#assign:path_params {lead}
All LinearModelCV parameters except 'cv' are acceptable

## LinearModelCV.fit#call:path_params.pop~1 {lead}
Pop `intercept` that is not parameter of the path function

## LinearModelCV.fit#if:"l1_ratio" in path_params/assign:path_params["l1_ratio"] {lead}
For the first path, we need to set l1_ratio

## LinearModelCV.fit#if:alphas is None/else/for:index, alpha in enumerate(alphas) {lead}
Making sure alphas entries are scalars.

## LinearModelCV.fit#if:alphas is None/else/assign:alphas {lead}
Making sure alphas is properly ordered.

## LinearModelCV.fit#assign:n_alphas {lead}
We want n_alphas to be the number of alphas used for each l1_ratio.

## LinearModelCV.fit#if:effective_n_jobs(self.n_jobs) > 1 {lead}
We are not computing in parallel, we can modify X
inplace in the folds

## LinearModelCV.fit#assign:cv {lead}
init cross-validation generator

## LinearModelCV.fit#assign:folds {lead}
Compute path for all folds and compute MSE to get the best alpha

## LinearModelCV.fit#assign:jobs {lead}
We do a double for loop folded in one, in order to be able to
iterate in parallel on l1_ratio and folds

## LinearModelCV.fit#assign:mean_mse {lead}
The mean is computed over folds.

## LinearModelCV.fit#if:self.alphas is None/else {lead}
Remove duplicate alphas in case alphas is provided.

## LinearModelCV.fit#assign:common_params {lead}
Refit the model with the parameters selected

## LinearModelCV.fit#if:sample_weight is None/call:model.fit {lead}
MultiTaskElasticNetCV does not (yet) support sample_weight, even
not sample_weight=None.

## LinearModelCV._more_tags#return {lead}
Note: check_sample_weights_invariance(kind='ones') should work, but
currently we can only mark a whole test as xfail.

## MultiTaskElasticNet {lead}
\##############################################################################
Multi Task ElasticNet and Lasso models (with joint feature selection)

## MultiTaskElasticNet.fit {doc}
Fit MultiTaskElasticNet model with coordinate descent.

        Parameters
        ----------
        X : ndarray of shape (n_samples, n_features)
            Data.
        y : ndarray of shape (n_samples, n_targets)
            Target. Will be cast to X's dtype if necessary.

        Returns
        -------
        self : object
            Fitted estimator.

        Notes
        -----
        Coordinate descent is an algorithm that considers each column of
        data at a time hence it will automatically convert the X input
        as a Fortran-contiguous numpy array if necessary.

        To avoid memory re-allocation it is advised to allocate the
        initial data in memory directly using that format.
        

## MultiTaskElasticNet.fit#assign:check_X_params {lead}
Need to validate separately here.
We can't pass multi_output=True because that would allow y to be csr.

## MultiTaskElasticNet.fit#assign:self.coef_/arg:self.coef_ {trail}
coef contiguous in memory

## MultiTaskElasticNet.fit#assign:self.dual_gap_ {lead}
account for different objective scaling here and in cd_fast

## MultiTaskElasticNet.fit#return {lead}
return self for chaining fit and predict calls

## MultiTaskElasticNetCV.fit {lead}
This is necessary as LinearModelCV now supports sample_weight while
MultiTaskElasticNet does not (yet).

## MultiTaskElasticNetCV.fit {doc}
Fit MultiTaskElasticNet model with coordinate descent.

        Fit is on grid of alphas and best alpha estimated by cross-validation.

        Parameters
        ----------
        X : ndarray of shape (n_samples, n_features)
            Training data.
        y : ndarray of shape (n_samples, n_targets)
            Training target variable. Will be cast to X's dtype if necessary.

        Returns
        -------
        self : object
            Returns MultiTaskElasticNet instance.
        

## MultiTaskLassoCV.fit {lead}
This is necessary as LinearModelCV now supports sample_weight while
MultiTaskElasticNet does not (yet).

## MultiTaskLassoCV.fit {doc}
Fit MultiTaskLasso model with coordinate descent.

        Fit is on grid of alphas and best alpha estimated by cross-validation.

        Parameters
        ----------
        X : ndarray of shape (n_samples, n_features)
            Data.
        y : ndarray of shape (n_samples, n_targets)
            Target. Will be cast to X's dtype if necessary.

        Returns
        -------
        self : object
            Returns an instance of fitted model.
        
