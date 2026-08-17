---
style: numpy
---

## <module> {doc}

Ridge regression


## <module> {lead}
Author: Mathieu Blondel <mathieu@mblondel.org>
        Reuben Fletcher-Costin <reuben.fletchercostin@gmail.com>
        Fabian Pedregosa <fabian@fseoane.net>
        Michael Eickenberg <michael.eickenberg@nsup.org>
License: BSD 3 clause

## _get_rescaled_operator {doc}
Create LinearOperator for matrix products with implicit centering.

    Matrix product `LinearOperator @ coef` returns `(X - X_offset) @ coef`.
    

## _solve_sparse_cg#for:i in range(y.shape[1])/if:n_features > n_samples/assign:C {lead}
kernel ridge
w = X.T * inv(X X^t + alpha*Id) y

## _solve_sparse_cg#for:i in range(y.shape[1])/if:n_features > n_samples/try {lead}
FIXME atol

## _solve_sparse_cg#for:i in range(y.shape[1])/if:n_features > n_samples/try/except:TypeError/assign:coef, info {lead}
old scipy

## _solve_sparse_cg#for:i in range(y.shape[1])/if:n_features > n_samples/else/assign:y_column {lead}
linear ridge
w = inv(X^t X + alpha*Id) * X.T y

## _solve_sparse_cg#for:i in range(y.shape[1])/if:n_features > n_samples/else/try {lead}
FIXME atol

## _solve_sparse_cg#for:i in range(y.shape[1])/if:n_features > n_samples/else/try/except:TypeError/assign:coefs[i], info {lead}
old scipy

## _solve_lsqr {doc}
Solve Ridge regression via LSQR.

    We expect that y is always mean centered.
    If X is dense, we expect it to be mean centered such that we can solve
        ||y - Xw||_2^2 + alpha * ||w||_2^2

    If X is sparse, we expect X_offset to be given such that we can solve
        ||y - (X - X_offset)w||_2^2 + alpha * ||w||_2^2

    With sample weights S=diag(sample_weight), this becomes
        ||sqrt(S) (y - (X - X_offset) w)||_2^2 + alpha * ||w||_2^2
    and we expect y and X to already be rescaled, i.e. sqrt(S) @ y, sqrt(S) @ X. In
    this case, X_offset is the sample_weight weighted mean of X before scaling by
    sqrt(S). The objective then reads
       ||y - (X - sqrt(S) X_offset) w)||_2^2 + alpha * ||w||_2^2
    

## _solve_lsqr#if:sparse.issparse(X) and fit_intercept/else/assign:X1 {lead}
No need to touch anything

## _solve_lsqr#assign:sqrt_alpha {lead}
According to the lsqr documentation, alpha = damp^2.

## _solve_cholesky#assign:n_features {lead}
w = inv(X^t X + alpha*Id) * X.T y

## _solve_cholesky_kernel#assign:n_samples {lead}
dual_coef = inv(X X^t + alpha*Id) y

## _solve_cholesky_kernel#if:has_sw/assign:sw {lead}
Unlike other solvers, we need to support sample_weight directly
because K might be a pre-computed kernel.

## _solve_cholesky_kernel#if:one_alpha/assign:K.flat[:: n_samples + 1]~1 {lead}
Only one penalty, we can solve multi-target problems in one time.

## _solve_cholesky_kernel#if:one_alpha/try/assign:dual_coef {lead}
Note: we must use overwrite_a=False in order to be able to
      use the fall-back solution below in case a LinAlgError
      is raised

## _solve_cholesky_kernel#if:one_alpha/assign:K.flat[:: n_samples + 1]~2 {lead}
K is expensive to compute and store in memory so change it back in
case it was user-given.

## _solve_cholesky_kernel#if:one_alpha/else/assign:dual_coefs {lead}
One penalty per target. We need to solve each target separately.

## _solve_svd#assign:idx {trail}
same default value as scipy.linalg.pinv

## _solve_lbfgs {doc}
Solve ridge regression with LBFGS.

    The main purpose is fitting with forcing coefficients to be positive.
    For unconstrained ridge regression, there are faster dedicated solver methods.
    Note that with positive bounds on the coefficients, LBFGS seems faster
    than scipy.optimize.lsq_linear.
    

## ridge_regression {doc}
Solve the ridge equation by the method of normal equations.

    Read more in the :ref:`User Guide <ridge_regression>`.

    Parameters
    ----------
    X : {ndarray, sparse matrix, LinearOperator} of shape \
        (n_samples, n_features)
        Training data.

    y : ndarray of shape (n_samples,) or (n_samples, n_targets)
        Target values.

    alpha : float or array-like of shape (n_targets,)
        Constant that multiplies the L2 term, controlling regularization
        strength. `alpha` must be a non-negative float i.e. in `[0, inf)`.

        When `alpha = 0`, the objective is equivalent to ordinary least
        squares, solved by the :class:`LinearRegression` object. For numerical
        reasons, using `alpha = 0` with the `Ridge` object is not advised.
        Instead, you should use the :class:`LinearRegression` object.

        If an array is passed, penalties are assumed to be specific to the
        targets. Hence they must correspond in number.

    sample_weight : float or array-like of shape (n_samples,), default=None
        Individual weights for each sample. If given a float, every sample
        will have the same weight. If sample_weight is not None and
        solver='auto', the solver will be set to 'cholesky'.

        .. versionadded:: 0.17

    solver : {'auto', 'svd', 'cholesky', 'lsqr', 'sparse_cg', \
            'sag', 'saga', 'lbfgs'}, default='auto'
        Solver to use in the computational routines:

        - 'auto' chooses the solver automatically based on the type of data.

        - 'svd' uses a Singular Value Decomposition of X to compute the Ridge
          coefficients. It is the most stable solver, in particular more stable
          for singular matrices than 'cholesky' at the cost of being slower.

        - 'cholesky' uses the standard scipy.linalg.solve function to
          obtain a closed-form solution via a Cholesky decomposition of
          dot(X.T, X)

        - 'sparse_cg' uses the conjugate gradient solver as found in
          scipy.sparse.linalg.cg. As an iterative algorithm, this solver is
          more appropriate than 'cholesky' for large-scale data
          (possibility to set `tol` and `max_iter`).

        - 'lsqr' uses the dedicated regularized least-squares routine
          scipy.sparse.linalg.lsqr. It is the fastest and uses an iterative
          procedure.

        - 'sag' uses a Stochastic Average Gradient descent, and 'saga' uses
          its improved, unbiased version named SAGA. Both methods also use an
          iterative procedure, and are often faster than other solvers when
          both n_samples and n_features are large. Note that 'sag' and
          'saga' fast convergence is only guaranteed on features with
          approximately the same scale. You can preprocess the data with a
          scaler from sklearn.preprocessing.

        - 'lbfgs' uses L-BFGS-B algorithm implemented in
          `scipy.optimize.minimize`. It can be used only when `positive`
          is True.

        All solvers except 'svd' support both dense and sparse data. However, only
        'lsqr', 'sag', 'sparse_cg', and 'lbfgs' support sparse input when
        `fit_intercept` is True.

        .. versionadded:: 0.17
           Stochastic Average Gradient descent solver.
        .. versionadded:: 0.19
           SAGA solver.

    max_iter : int, default=None
        Maximum number of iterations for conjugate gradient solver.
        For the 'sparse_cg' and 'lsqr' solvers, the default value is determined
        by scipy.sparse.linalg. For 'sag' and saga solver, the default value is
        1000. For 'lbfgs' solver, the default value is 15000.

    tol : float, default=1e-4
        Precision of the solution. Note that `tol` has no effect for solvers 'svd' and
        'cholesky'.

        .. versionchanged:: 1.2
           Default value changed from 1e-3 to 1e-4 for consistency with other linear
           models.

    verbose : int, default=0
        Verbosity level. Setting verbose > 0 will display additional
        information depending on the solver used.

    positive : bool, default=False
        When set to ``True``, forces the coefficients to be positive.
        Only 'lbfgs' solver is supported in this case.

    random_state : int, RandomState instance, default=None
        Used when ``solver`` == 'sag' or 'saga' to shuffle the data.
        See :term:`Glossary <random_state>` for details.

    return_n_iter : bool, default=False
        If True, the method also returns `n_iter`, the actual number of
        iteration performed by the solver.

        .. versionadded:: 0.17

    return_intercept : bool, default=False
        If True and if X is sparse, the method also returns the intercept,
        and the solver is automatically changed to 'sag'. This is only a
        temporary fix for fitting the intercept with sparse data. For dense
        data, use sklearn.linear_model._preprocess_data before your regression.

        .. versionadded:: 0.17

    check_input : bool, default=True
        If False, the input arrays X and y will not be checked.

        .. versionadded:: 0.21

    Returns
    -------
    coef : ndarray of shape (n_features,) or (n_targets, n_features)
        Weight vector(s).

    n_iter : int, optional
        The actual number of iteration performed by the solver.
        Only returned if `return_n_iter` is True.

    intercept : float or ndarray of shape (n_targets,)
        The intercept of the model. Only returned if `return_intercept`
        is True and if X is a scipy sparse array.

    Notes
    -----
    This function won't compute the intercept.

    Regularization improves the conditioning of the problem and
    reduces the variance of the estimates. Larger values specify stronger
    regularization. Alpha corresponds to ``1 / (2C)`` in other linear
    models such as :class:`~sklearn.linear_model.LogisticRegression` or
    :class:`~sklearn.svm.LinearSVC`. If an array is passed, penalties are
    assumed to be specific to the targets. Hence they must correspond in
    number.
    

## _ridge_regression#if:solver == "auto"/if:positive/elif:return_intercept/assign:solver {lead}
sag supports fitting intercept directly

## _ridge_regression#if:has_sw/if:solver not in ["sag", "saga"]/assign:X, y, sample_weight_sqrt {lead}
SAG supports sample_weight directly. For other solvers,
we implement sample_weight via a simple rescaling.

## _ridge_regression#if:alpha is not None and not isinstance(alpha, np.ndarray) {lead}
Some callers of this method might pass alpha as single
element array which already has been validated.

## _ridge_regression#assign:alpha {lead}
There should be either 1 or n_targets penalties

## _ridge_regression#if:solver == "sparse_cg"/elif:solver == "cholesky"/if:n_features > n_samples/try/except:linalg.LinAlgError/assign:solver {lead}
use SVD solver if matrix is singular

## _ridge_regression#if:solver == "sparse_cg"/elif:solver == "cholesky"/if:n_features > n_samples/else/try/except:linalg.LinAlgError/assign:solver {lead}
use SVD solver if matrix is singular

## _ridge_regression#if:solver == "sparse_cg"/elif:solver in ["sag", "saga"]/assign:max_squared_sum {lead}
precompute max_squared_sum for all targets

## _ridge_regression#if:ravel/assign:coef {lead}
When y was passed as a 1d-array, we flatten the coefficients.

## _BaseRidge.fit#assign:X, y, X_offset, y_offset, X_scale {lead}
when X is sparse we only remove offset from y

## _BaseRidge.fit#if:solver == "sag" and sparse.issparse(X) and self.fit_intercept/assign:self.intercept_ {lead}
add the offset which was subtracted by _preprocess_data

## _BaseRidge.fit#if:solver == "sag" and sparse.issparse(X) and self.fit_intercept/else/if:sparse.issparse(X) and self.fit_intercept/assign:params {lead}
required to fit intercept with sparse_cg and lbfgs solver

## _BaseRidge.fit#if:solver == "sag" and sparse.issparse(X) and self.fit_intercept/else/if:sparse.issparse(X) and self.fit_intercept/else/assign:params {lead}
for dense matrices or when intercept is set to 0

## Ridge.fit {doc}
Fit Ridge regression model.

        Parameters
        ----------
        X : {ndarray, sparse matrix} of shape (n_samples, n_features)
            Training data.

        y : ndarray of shape (n_samples,) or (n_samples, n_targets)
            Target values.

        sample_weight : float or ndarray of shape (n_samples,), default=None
            Individual weights for each sample. If given a float, every sample
            will have the same weight.

        Returns
        -------
        self : object
            Fitted estimator.
        

## _RidgeClassifierMixin._prepare_data {doc}
Validate `X` and `y` and binarize `y`.

        Parameters
        ----------
        X : {ndarray, sparse matrix} of shape (n_samples, n_features)
            Training data.

        y : ndarray of shape (n_samples,)
            Target values.

        sample_weight : float or ndarray of shape (n_samples,), default=None
            Individual weights for each sample. If given a float, every sample
            will have the same weight.

        solver : str
            The solver used in `Ridge` to know which sparse format to support.

        Returns
        -------
        X : {ndarray, sparse matrix} of shape (n_samples, n_features)
            Validated training data.

        y : ndarray of shape (n_samples,)
            Validated target values.

        sample_weight : ndarray of shape (n_samples,)
            Validated sample weights.

        Y : ndarray of shape (n_samples, n_classes)
            The binarized version of `y`.
        

## _RidgeClassifierMixin.predict {doc}
Predict class labels for samples in `X`.

        Parameters
        ----------
        X : {array-like, spare matrix} of shape (n_samples, n_features)
            The data matrix for which we want to predict the targets.

        Returns
        -------
        y_pred : ndarray of shape (n_samples,) or (n_samples, n_outputs)
            Vector or matrix containing the predictions. In binary and
            multiclass problems, this is a vector containing `n_samples`. In
            a multilabel problem, it returns a matrix of shape
            `(n_samples, n_outputs)`.
        

## _RidgeClassifierMixin.predict#if:self._label_binarizer.y_type_.startswith("multilabel")/assign:scores {lead}
Threshold such that the negative label is -1 and positive label
is 1 to use the inverse transform of the label binarizer fitted
during fit.

## _RidgeClassifierMixin.classes_ {doc}
Classes labels.

## RidgeClassifier.fit {doc}
Fit Ridge classifier model.

        Parameters
        ----------
        X : {ndarray, sparse matrix} of shape (n_samples, n_features)
            Training data.

        y : ndarray of shape (n_samples,)
            Target values.

        sample_weight : float or ndarray of shape (n_samples,), default=None
            Individual weights for each sample. If given a float, every sample
            will have the same weight.

            .. versionadded:: 0.17
               *sample_weight* support to RidgeClassifier.

        Returns
        -------
        self : object
            Instance of the estimator.
        

## _check_gcv_mode#if:X.shape[0] > X.shape[1] {lead}
if X has more rows than columns, use decomposition of X^T.X,
otherwise X.X^T

## _find_smallest_angle {doc}
Find the column of vectors that is most aligned with the query.

    Both query and the columns of vectors must have their l2 norm equal to 1.

    Parameters
    ----------
    query : ndarray of shape (n_samples,)
        Normalized query vector.

    vectors : ndarray of shape (n_samples, n_features)
        Vectors to which we compare query, as columns. Must be normalized.
    

## _X_CenterStackOp {doc}
Behaves as centered and scaled X with an added intercept column.

    This operator behaves as
    np.hstack([X - sqrt_sw[:, None] * X_mean, sqrt_sw[:, None]])
    

## _XT_CenterStackOp {doc}
Behaves as transposed centered and scaled X with an intercept column.

    This operator behaves as
    np.hstack([X - sqrt_sw[:, None] * X_mean, sqrt_sw[:, None]]).T
    

## _IdentityRegressor {doc}
Fake regressor which will directly output the prediction.

## _IdentityClassifier {doc}
Fake classifier which will directly output the prediction.

    We inherit from LinearClassifierMixin to get the proper shape for the
    output `y`.
    

## _RidgeGCV {doc}
Ridge regression with built-in Leave-one-out Cross-Validation.

    This class is not intended to be used directly. Use RidgeCV instead.

    Notes
    -----

    We want to solve (K + alpha*Id)c = y,
    where K = X X^T is the kernel matrix.

    Let G = (K + alpha*Id).

    Dual solution: c = G^-1y
    Primal solution: w = X^T c

    Compute eigendecomposition K = Q V Q^T.
    Then G^-1 = Q (V + alpha*Id)^-1 Q^T,
    where (V + alpha*Id) is diagonal.
    It is thus inexpensive to inverse for many alphas.

    Let loov be the vector of prediction values for each example
    when the model was fitted with all examples but this example.

    loov = (KG^-1Y - diag(KG^-1)Y) / diag(I-KG^-1)

    Let looe be the vector of prediction errors for each example
    when the model was fitted with all examples but this example.

    looe = y - loov = c / diag(G^-1)

    The best score (negative mean squared error or user-provided scoring) is
    stored in the `best_score_` attribute, and the selected hyperparameter in
    `alpha_`.

    References
    ----------
    http://cbcl.mit.edu/publications/ps/MIT-CSAIL-TR-2007-025.pdf
    https://www.mit.edu/~9.520/spring07/Classes/rlsslides.pdf
    

## _RidgeGCV._decomp_diag#return {lead}
compute diagonal of the matrix: dot(Q, dot(diag(v_prime), Q^T))

## _RidgeGCV._diag_dot#if:len(B.shape) > 1 {lead}
compute dot(diag(D), B)

## _RidgeGCV._diag_dot#if:len(B.shape) > 1/assign:D {lead}
handle case where B is > 1-d

## _RidgeGCV._compute_gram {doc}
Computes the Gram matrix XX^T with possible centering.

        Parameters
        ----------
        X : {ndarray, sparse matrix} of shape (n_samples, n_features)
            The preprocessed design matrix.

        sqrt_sw : ndarray of shape (n_samples,)
            square roots of sample weights

        Returns
        -------
        gram : ndarray of shape (n_samples, n_samples)
            The Gram matrix.
        X_mean : ndarray of shape (n_feature,)
            The weighted mean of ``X`` for each feature.

        Notes
        -----
        When X is dense the centering has been done in preprocessing
        so the mean is 0 and we just compute XX^T.

        When X is sparse it has not been centered in preprocessing, but it has
        been scaled by sqrt(sample weights).

        When self.fit_intercept is False no centering is done.

        The centered X is never actually computed because centering would break
        the sparsity of X.
        

## _RidgeGCV._compute_gram#if:not center/assign:X_mean {lead}
in this case centering has been done in preprocessing
or we are not fitting an intercept.

## _RidgeGCV._compute_gram#assign:n_samples {lead}
X is sparse

## _RidgeGCV._compute_covariance {doc}
Computes covariance matrix X^TX with possible centering.

        Parameters
        ----------
        X : sparse matrix of shape (n_samples, n_features)
            The preprocessed design matrix.

        sqrt_sw : ndarray of shape (n_samples,)
            square roots of sample weights

        Returns
        -------
        covariance : ndarray of shape (n_features, n_features)
            The covariance matrix.
        X_mean : ndarray of shape (n_feature,)
            The weighted mean of ``X`` for each feature.

        Notes
        -----
        Since X is sparse it has not been centered in preprocessing, but it has
        been scaled by sqrt(sample weights).

        When self.fit_intercept is False no centering is done.

        The centered X is never actually computed because centering would break
        the sparsity of X.
        

## _RidgeGCV._compute_covariance#if:not self.fit_intercept/assign:X_mean {lead}
in this case centering has been done in preprocessing
or we are not fitting an intercept.

## _RidgeGCV._compute_covariance#assign:n_samples {lead}
this function only gets called for sparse X

## _RidgeGCV._sparse_multidot_diag {doc}
Compute the diagonal of (X - X_mean).dot(A).dot((X - X_mean).T)
        without explicitly centering X nor computing X.dot(A)
        when X is sparse.

        Parameters
        ----------
        X : sparse matrix of shape (n_samples, n_features)

        A : ndarray of shape (n_features, n_features)

        X_mean : ndarray of shape (n_features,)

        sqrt_sw : ndarray of shape (n_features,)
            square roots of sample weights

        Returns
        -------
        diag : np.ndarray, shape (n_samples,)
            The computed diagonal.
        

## _RidgeGCV._eigen_decompose_gram {doc}
Eigendecomposition of X.X^T, used when n_samples <= n_features.

## _RidgeGCV._eigen_decompose_gram#assign:K, X_mean {lead}
if X is dense it has already been centered in preprocessing

## _RidgeGCV._eigen_decompose_gram#if:self.fit_intercept/assign:K {lead}
to emulate centering X with sample weights,
ie removing the weighted average, we add a column
containing the square roots of the sample weights.
by centering, it is orthogonal to the other columns

## _RidgeGCV._solve_eigen_gram {doc}
Compute dual coefficients and diagonal of G^-1.

        Used when we have a decomposition of X.X^T (n_samples <= n_features).
        

## _RidgeGCV._solve_eigen_gram#if:self.fit_intercept/assign:normalized_sw {lead}
the vector containing the square roots of the sample weights (1
when no sample weights) is the eigenvector of XX^T which
corresponds to the intercept; we cancel the regularization on
this dimension. the corresponding eigenvalue is
sum(sample_weight).

## _RidgeGCV._solve_eigen_gram#if:self.fit_intercept/assign:w[intercept_dim] {trail}
cancel regularization for the intercept

## _RidgeGCV._solve_eigen_gram#if:len(y.shape) != 1 {lead}
handle case where y is 2-d

## _RidgeGCV._eigen_decompose_covariance {doc}
Eigendecomposition of X^T.X, used when n_samples > n_features
        and X is sparse.
        

## _RidgeGCV._eigen_decompose_covariance#if:not self.fit_intercept/else {lead}
to emulate centering X with sample weights,
ie removing the weighted average, we add a column
containing the square roots of the sample weights.
by centering, it is orthogonal to the other columns
when all samples have the same weight we add a column of 1

## _RidgeGCV._eigen_decompose_covariance#assign:eigvals {lead}
remove eigenvalues and vectors in the null space of X^T.X

## _RidgeGCV._solve_eigen_covariance_no_intercept {doc}
Compute dual coefficients and diagonal of G^-1.

        Used when we have a decomposition of X^T.X
        (n_samples > n_features and X is sparse), and not fitting an intercept.
        

## _RidgeGCV._solve_eigen_covariance_no_intercept#if:len(y.shape) != 1/assign:hat_diag {lead}
handle case where y is 2-d

## _RidgeGCV._solve_eigen_covariance_intercept {doc}
Compute dual coefficients and diagonal of G^-1.

        Used when we have a decomposition of X^T.X
        (n_samples > n_features and X is sparse),
        and we are fitting an intercept.
        

## _RidgeGCV._solve_eigen_covariance_intercept#assign:intercept_sv {lead}
the vector [0, 0, ..., 0, 1]
is the eigenvector of X^TX which
corresponds to the intercept; we cancel the regularization on
this dimension. the corresponding eigenvalue is
sum(sample_weight), e.g. n when uniform sample weights.

## _RidgeGCV._solve_eigen_covariance_intercept#assign:X_op {lead}
add a column to X containing the square roots of sample weights

## _RidgeGCV._solve_eigen_covariance_intercept#if:len(y.shape) != 1 {lead}
return (1 - hat_diag), (y - y_hat)

## _RidgeGCV._solve_eigen_covariance_intercept#if:len(y.shape) != 1/assign:hat_diag {lead}
handle case where y is 2-d

## _RidgeGCV._solve_eigen_covariance {doc}
Compute dual coefficients and diagonal of G^-1.

        Used when we have a decomposition of X^T.X
        (n_samples > n_features and X is sparse).
        

## _RidgeGCV._svd_decompose_design_matrix#assign:X_mean {lead}
X already centered

## _RidgeGCV._svd_decompose_design_matrix#if:self.fit_intercept/assign:intercept_column {lead}
to emulate fit_intercept=True situation, add a column
containing the square roots of the sample weights
by centering, the other columns are orthogonal to that one

## _RidgeGCV._solve_svd_design_matrix {doc}
Compute dual coefficients and diagonal of G^-1.

        Used when we have an SVD decomposition of X
        (n_samples > n_features and X is dense).
        

## _RidgeGCV._solve_svd_design_matrix#if:self.fit_intercept/assign:normalized_sw {lead}
detect intercept column

## _RidgeGCV._solve_svd_design_matrix#if:self.fit_intercept/assign:w[intercept_dim] {lead}
cancel the regularization for the intercept

## _RidgeGCV._solve_svd_design_matrix#if:len(y.shape) != 1/assign:G_inverse_diag {lead}
handle case where y is 2-d

## _RidgeGCV.fit {doc}
Fit Ridge regression model with gcv.

        Parameters
        ----------
        X : {ndarray, sparse matrix} of shape (n_samples, n_features)
            Training data. Will be cast to float64 if necessary.

        y : ndarray of shape (n_samples,) or (n_samples, n_targets)
            Target values. Will be cast to float64 if necessary.

        sample_weight : float or ndarray of shape (n_samples,), default=None
            Individual weights for each sample. If given a float, every sample
            will have the same weight.

        Returns
        -------
        self : object
        

## _RidgeGCV.fit#assert:not (self.is_clf and self.alpha_per_target) {lead}
alpha_per_target cannot be used in classifier mode. All subclasses
of _RidgeGCV that are classifiers keep alpha_per_target at its
default value: False, so the condition below should never happen.

## _RidgeGCV.fit#for:i, alpha in enumerate(np.atleast_1d(self.alphas))/if:best_score is None {lead}
Keep track of the best model

## _RidgeGCV.fit#for:i, alpha in enumerate(np.atleast_1d(self.alphas))/if:best_score is None/if:self.alpha_per_target and n_y > 1 {lead}
initialize

## _RidgeGCV.fit#for:i, alpha in enumerate(np.atleast_1d(self.alphas))/if:best_score is None/else/if:self.alpha_per_target and n_y > 1 {lead}
update

## _BaseRidgeCV.fit {doc}
Fit Ridge regression model with cv.

        Parameters
        ----------
        X : ndarray of shape (n_samples, n_features)
            Training data. If using GCV, will be cast to float64
            if necessary.

        y : ndarray of shape (n_samples,) or (n_samples, n_targets)
            Target values. Will be cast to X's dtype if necessary.

        sample_weight : float or ndarray of shape (n_samples,), default=None
            Individual weights for each sample. If given a float, every sample
            will have the same weight.

        Returns
        -------
        self : object
            Fitted estimator.

        Notes
        -----
        When sample_weight is provided, the selected hyperparameter may depend
        on whether we use leave-one-out cross-validation (cv=None or cv='auto')
        or another form of cross-validation, because only leave-one-out
        cross-validation takes the sample weights into account when computing
        the validation score.
        

## RidgeCV.fit {doc}
Fit Ridge regression model with cv.

        Parameters
        ----------
        X : ndarray of shape (n_samples, n_features)
            Training data. If using GCV, will be cast to float64
            if necessary.

        y : ndarray of shape (n_samples,) or (n_samples, n_targets)
            Target values. Will be cast to X's dtype if necessary.

        sample_weight : float or ndarray of shape (n_samples,), default=None
            Individual weights for each sample. If given a float, every sample
            will have the same weight.

        Returns
        -------
        self : object
            Fitted estimator.

        Notes
        -----
        When sample_weight is provided, the selected hyperparameter may depend
        on whether we use leave-one-out cross-validation (cv=None or cv='auto')
        or another form of cross-validation, because only leave-one-out
        cross-validation takes the sample weights into account when computing
        the validation score.
        

## RidgeClassifierCV.fit {doc}
Fit Ridge classifier with cv.

        Parameters
        ----------
        X : ndarray of shape (n_samples, n_features)
            Training vectors, where `n_samples` is the number of samples
            and `n_features` is the number of features. When using GCV,
            will be cast to float64 if necessary.

        y : ndarray of shape (n_samples,)
            Target values. Will be cast to X's dtype if necessary.

        sample_weight : float or ndarray of shape (n_samples,), default=None
            Individual weights for each sample. If given a float, every sample
            will have the same weight.

        Returns
        -------
        self : object
            Fitted estimator.
        

## RidgeClassifierCV.fit#assign:X, y, sample_weight, Y {lead}
`RidgeClassifier` does not accept "sag" or "saga" solver and thus support
csr, csc, and coo sparse matrices. By using solver="eigen" we force to accept
all sparse format.

## RidgeClassifierCV.fit#assign:target {lead}
If cv is None, gcv mode will be used and we used the binarized Y
since y will not be binarized in _RidgeGCV estimator.
If cv is not None, a GridSearchCV with some RidgeClassifier
estimators are used where y will be binarized. Thus, we pass y
instead of the binarized Y.
