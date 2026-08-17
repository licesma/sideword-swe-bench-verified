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

## _solve_lsqr#assign:sqrt_alpha {lead}
According to the lsqr documentation, alpha = damp^2.

## _solve_cholesky#assign:n_samples, n_features {lead}
w = inv(X^t X + alpha*Id) * X.T y

## _solve_cholesky_kernel#assign:n_samples {lead}
dual_coef = inv(X X^t + alpha*Id) y

## _solve_cholesky_kernel#if:has_sw/assign:sw {lead}
Unlike other solvers, we need to support sample_weight directly
because K might be a pre-computed kernel.

## _solve_cholesky_kernel#if:one_alpha/assign:K.flat[::n_samples + 1]~1 {lead}
Only one penalty, we can solve multi-target problems in one time.

## _solve_cholesky_kernel#if:one_alpha/try/assign:dual_coef {lead}
Note: we must use overwrite_a=False in order to be able to
      use the fall-back solution below in case a LinAlgError
      is raised

## _solve_cholesky_kernel#if:one_alpha/assign:K.flat[::n_samples + 1]~2 {lead}
K is expensive to compute and store in memory so change it back in
case it was user-given.

## _solve_cholesky_kernel#if:one_alpha/else/assign:dual_coefs {lead}
One penalty per target. We need to solve each target separately.

## _solve_svd#assign:idx {trail}
same default value as scipy.linalg.pinv

## ridge_regression {doc}
Solve the ridge equation by the method of normal equations.

    Read more in the :ref:`User Guide <ridge_regression>`.

    Parameters
    ----------
    X : {array-like, sparse matrix, LinearOperator},
        shape = [n_samples, n_features]
        Training data

    y : array-like, shape = [n_samples] or [n_samples, n_targets]
        Target values

    alpha : {float, array-like},
        shape = [n_targets] if array-like
        Regularization strength; must be a positive float. Regularization
        improves the conditioning of the problem and reduces the variance of
        the estimates. Larger values specify stronger regularization.
        Alpha corresponds to ``C^-1`` in other linear models such as
        LogisticRegression or LinearSVC. If an array is passed, penalties are
        assumed to be specific to the targets. Hence they must correspond in
        number.

    sample_weight : float or numpy array of shape [n_samples]
        Individual weights for each sample. If sample_weight is not None and
        solver='auto', the solver will be set to 'cholesky'.

        .. versionadded:: 0.17

    solver : {'auto', 'svd', 'cholesky', 'lsqr', 'sparse_cg', 'sag', 'saga'}
        Solver to use in the computational routines:

        - 'auto' chooses the solver automatically based on the type of data.

        - 'svd' uses a Singular Value Decomposition of X to compute the Ridge
          coefficients. More stable for singular matrices than
          'cholesky'.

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


        All last five solvers support both dense and sparse data. However, only
        'sag' and 'sparse_cg' supports sparse input when`fit_intercept` is
        True.

        .. versionadded:: 0.17
           Stochastic Average Gradient descent solver.
        .. versionadded:: 0.19
           SAGA solver.

    max_iter : int, optional
        Maximum number of iterations for conjugate gradient solver.
        For the 'sparse_cg' and 'lsqr' solvers, the default value is determined
        by scipy.sparse.linalg. For 'sag' and saga solver, the default value is
        1000.

    tol : float
        Precision of the solution.

    verbose : int
        Verbosity level. Setting verbose > 0 will display additional
        information depending on the solver used.

    random_state : int, RandomState instance or None, optional, default None
        The seed of the pseudo random number generator to use when shuffling
        the data.  If int, random_state is the seed used by the random number
        generator; If RandomState instance, random_state is the random number
        generator; If None, the random number generator is the RandomState
        instance used by `np.random`. Used when ``solver`` == 'sag'.

    return_n_iter : boolean, default False
        If True, the method also returns `n_iter`, the actual number of
        iteration performed by the solver.

        .. versionadded:: 0.17

    return_intercept : boolean, default False
        If True and if X is sparse, the method also returns the intercept,
        and the solver is automatically changed to 'sag'. This is only a
        temporary fix for fitting the intercept with sparse data. For dense
        data, use sklearn.linear_model._preprocess_data before your regression.

        .. versionadded:: 0.17

    check_input : boolean, default True
        If False, the input arrays X and y will not be checked.

        .. versionadded:: 0.21

    Returns
    -------
    coef : array, shape = [n_features] or [n_targets, n_features]
        Weight vector(s).

    n_iter : int, optional
        The actual number of iteration performed by the solver.
        Only returned if `return_n_iter` is True.

    intercept : float or array, shape = [n_targets]
        The intercept of the model. Only returned if `return_intercept`
        is True and if X is a scipy sparse array.

    Notes
    -----
    This function won't compute the intercept.
    

## _ridge_regression#if:solver == 'auto'/if:return_intercept/assign:solver {lead}
only sag supports fitting intercept directly

## _ridge_regression#if:has_sw/if:solver not in ['sag', 'saga']/assign:X, y {lead}
SAG supports sample_weight directly. For other solvers,
we implement sample_weight via a simple rescaling.

## _ridge_regression#assign:alpha {lead}
There should be either 1 or n_targets penalties

## _ridge_regression#if:solver == 'sparse_cg'/elif:solver == 'cholesky'/if:n_features > n_samples/try/except:linalg.LinAlgError/assign:solver {lead}
use SVD solver if matrix is singular

## _ridge_regression#if:solver == 'sparse_cg'/elif:solver == 'cholesky'/if:n_features > n_samples/else/try/except:linalg.LinAlgError/assign:solver {lead}
use SVD solver if matrix is singular

## _ridge_regression#if:solver == 'sparse_cg'/elif:solver in ['sag', 'saga']/assign:max_squared_sum {lead}
precompute max_squared_sum for all targets

## _ridge_regression#if:ravel/assign:coef {lead}
When y was passed as a 1d-array, we flatten the coefficients.

## _BaseRidge.fit#assign:_dtype {lead}
all other solvers work at both float precision levels

## _BaseRidge.fit#assign:X, y, X_offset, y_offset, X_scale {lead}
when X is sparse we only remove offset from y

## _BaseRidge.fit#if:solver == 'sag' and sparse.issparse(X) and self.fit_intercept/assign:self.intercept_ {lead}
add the offset which was subtracted by _preprocess_data

## _BaseRidge.fit#if:solver == 'sag' and sparse.issparse(X) and self.fit_intercept/else/if:sparse.issparse(X) and self.fit_intercept/assign:params {lead}
required to fit intercept with sparse_cg solver

## _BaseRidge.fit#if:solver == 'sag' and sparse.issparse(X) and self.fit_intercept/else/if:sparse.issparse(X) and self.fit_intercept/else/assign:params {lead}
for dense matrices or when intercept is set to 0

## Ridge.fit {doc}
Fit Ridge regression model

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape = [n_samples, n_features]
            Training data

        y : array-like, shape = [n_samples] or [n_samples, n_targets]
            Target values

        sample_weight : float or numpy array of shape [n_samples]
            Individual weights for each sample

        Returns
        -------
        self : returns an instance of self.
        

## RidgeClassifier.fit {doc}
Fit Ridge regression model.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape = [n_samples,n_features]
            Training data

        y : array-like, shape = [n_samples]
            Target values

        sample_weight : float or numpy array of shape (n_samples,)
            Sample weight.

            .. versionadded:: 0.17
               *sample_weight* support to Classifier.

        Returns
        -------
        self : returns an instance of self.
        

## RidgeClassifier.fit#if:not self._label_binarizer.y_type_.startswith('multilabel')/else/raise:ValueError {lead}
we don't (yet) support multi-label classification in Ridge

## RidgeClassifier.fit#if:self.class_weight/assign:sample_weight {lead}
modify the sample weights with the corresponding class weight

## _check_gcv_mode#if:X.shape[0] > X.shape[1] {lead}
if X has more rows than columns, use decomposition of X^T.X,
otherwise X.X^T

## _find_smallest_angle {doc}
Find the column of vectors that is most aligned with the query.

    Both query and the columns of vectors must have their l2 norm equal to 1.

    Parameters
    ----------
    query : ndarray, shape (n_samples,)
        Normalized query vector.

    vectors : ndarray, shape (n_samples, n_features)
        Vectors to which we compare query, as columns. Must be normalized.
    

## _X_CenterStackOp {doc}
Behaves as centered and scaled X with an added intercept column.

    This operator behaves as
    np.hstack([X - sqrt_sw[:, None] * X_mean, sqrt_sw[:, None]])
    

## _XT_CenterStackOp {doc}
Behaves as transposed centered and scaled X with an intercept column.

    This operator behaves as
    np.hstack([X - sqrt_sw[:, None] * X_mean, sqrt_sw[:, None]]).T
    

## _RidgeGCV {doc}
Ridge regression with built-in Generalized Cross-Validation

    It allows efficient Leave-One-Out cross-validation.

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
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            The preprocessed design matrix.

        sqrt_sw : ndarray, shape (n_samples,)
            square roots of sample weights

        Returns
        -------
        gram : ndarray, shape (n_samples, n_samples)
            The Gram matrix.
        X_mean : ndarray, shape (n_feature,)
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
        X : sparse matrix, shape (n_samples, n_features)
            The preprocessed design matrix.

        sqrt_sw : ndarray, shape (n_samples,)
            square roots of sample weights

        Returns
        -------
        covariance : ndarray, shape (n_features, n_features)
            The covariance matrix.
        X_mean : ndarray, shape (n_feature,)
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
        without explicitely centering X nor computing X.dot(A)
        when X is sparse.

        Parameters
        ----------
        X : sparse matrix, shape = (n_samples, n_features)

        A : np.ndarray, shape = (n_features, n_features)

        X_mean : np.ndarray, shape = (n_features,)

        sqrt_sw : np.ndarray, shape = (n_features,)
            square roots of sample weights

        Returns
        -------
        diag : np.ndarray, shape = (n_samples,)
            The computed diagonal.
        

## _RidgeGCV._eigen_decompose_gram {doc}
Eigendecomposition of X.X^T, used when n_samples <= n_features

## _RidgeGCV._eigen_decompose_gram#assign:K, X_mean {lead}
if X is dense it has already been centered in preprocessing

## _RidgeGCV._eigen_decompose_gram#if:self.fit_intercept/assign:K {lead}
to emulate centering X with sample weights,
ie removing the weighted average, we add a column
containing the square roots of the sample weights.
by centering, it is orthogonal to the other columns

## _RidgeGCV._solve_eigen_gram {doc}
Compute dual coefficients and diagonal of G^-1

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
Compute dual coefficients and diagonal of G^-1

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
Compute dual coefficients and diagonal of G^-1

        Used when we have a decomposition of X^T.X
        (n_samples > n_features and X is sparse).
        

## _RidgeGCV._svd_decompose_design_matrix#assign:X_mean {lead}
X already centered

## _RidgeGCV._svd_decompose_design_matrix#if:self.fit_intercept/assign:intercept_column {lead}
to emulate fit_intercept=True situation, add a column
containing the square roots of the sample weights
by centering, the other columns are orthogonal to that one

## _RidgeGCV._solve_svd_design_matrix {doc}
Compute dual coefficients and diagonal of G^-1

        Used when we have an SVD decomposition of X
        (n_samples > n_features and X is dense).
        

## _RidgeGCV._solve_svd_design_matrix#if:self.fit_intercept/assign:normalized_sw {lead}
detect intercept column

## _RidgeGCV._solve_svd_design_matrix#if:self.fit_intercept/assign:w[intercept_dim] {lead}
cancel the regularization for the intercept

## _RidgeGCV._solve_svd_design_matrix#if:len(y.shape) != 1/assign:G_inverse_diag {lead}
handle case where y is 2-d

## _RidgeGCV.fit {doc}
Fit Ridge regression model

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape = [n_samples, n_features]
            Training data. Will be cast to float64 if necessary

        y : array-like, shape = [n_samples] or [n_samples, n_targets]
            Target values. Will be cast to float64 if necessary

        sample_weight : float or array-like of shape [n_samples]
            Sample weight

        Returns
        -------
        self : object
        

## _RidgeGCV.fit.identity_estimator {lead}
The scorer want an object that will make the predictions but
they are already computed efficiently by _RidgeGCV. This
identity_estimator will just return them

## _RidgeGCV.fit#if:error/else/assign:out {lead}
signature of scorer is (estimator, X, y)

## _BaseRidgeCV.fit {doc}
Fit Ridge regression model

        Parameters
        ----------
        X : array-like, shape = [n_samples, n_features]
            Training data. If using GCV, will be cast to float64
            if necessary.

        y : array-like, shape = [n_samples] or [n_samples, n_targets]
            Target values. Will be cast to X's dtype if necessary

        sample_weight : float or array-like of shape [n_samples]
            Sample weight

        Returns
        -------
        self : object

        Notes
        -----
        When sample_weight is provided, the selected hyperparameter may depend
        on whether we use generalized cross-validation (cv=None or cv='auto')
        or another form of cross-validation, because only generalized
        cross-validation takes the sample weights into account when computing
        the validation score.
        

## RidgeClassifierCV.fit {doc}
Fit the ridge classifier.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            Training vectors, where n_samples is the number of samples
            and n_features is the number of features. When using GCV,
            will be cast to float64 if necessary.

        y : array-like, shape (n_samples,)
            Target values. Will be cast to X's dtype if necessary

        sample_weight : float or numpy array of shape (n_samples,)
            Sample weight.

        Returns
        -------
        self : object
        

## RidgeClassifierCV.fit#if:self.class_weight/assign:sample_weight {lead}
modify the sample weights with the corresponding class weight
