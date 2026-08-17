---
style: numpy
---

## <module> {doc}

Least Angle Regression algorithm. See the documentation on the
Generalized Linear Model for a complete discussion.


## <module>#import:math {lead}
Author: Fabian Pedregosa <fabian.pedregosa@inria.fr>
        Alexandre Gramfort <alexandre.gramfort@inria.fr>
        Gael Varoquaux

License: BSD 3 clause

## lars_path {doc}
Compute Least Angle Regression or Lasso path using LARS algorithm [1]

    The optimization objective for the case method='lasso' is::

    (1 / (2 * n_samples)) * ||y - Xw||^2_2 + alpha * ||w||_1

    in the case of method='lars', the objective function is only known in
    the form of an implicit equation (see discussion in [1])

    Read more in the :ref:`User Guide <least_angle_regression>`.

    Parameters
    -----------
    X : array, shape: (n_samples, n_features)
        Input data.

    y : array, shape: (n_samples)
        Input targets.

    Xy : array-like, shape (n_samples,) or (n_samples, n_targets), \
            optional
        Xy = np.dot(X.T, y) that can be precomputed. It is useful
        only when the Gram matrix is precomputed.

    Gram : None, 'auto', array, shape: (n_features, n_features), optional
        Precomputed Gram matrix (X' * X), if ``'auto'``, the Gram
        matrix is precomputed from the given X, if there are more samples
        than features.

    max_iter : integer, optional (default=500)
        Maximum number of iterations to perform, set to infinity for no limit.

    alpha_min : float, optional (default=0)
        Minimum correlation along the path. It corresponds to the
        regularization parameter alpha parameter in the Lasso.

    method : {'lar', 'lasso'}, optional (default='lar')
        Specifies the returned model. Select ``'lar'`` for Least Angle
        Regression, ``'lasso'`` for the Lasso.

    copy_X : bool, optional (default=True)
        If ``False``, ``X`` is overwritten.

    eps : float, optional (default=``np.finfo(np.float).eps``)
        The machine-precision regularization in the computation of the
        Cholesky diagonal factors. Increase this for very ill-conditioned
        systems.

    copy_Gram : bool, optional (default=True)
        If ``False``, ``Gram`` is overwritten.

    verbose : int (default=0)
        Controls output verbosity.

    return_path : bool, optional (default=True)
        If ``return_path==True`` returns the entire path, else returns only the
        last point of the path.

    return_n_iter : bool, optional (default=False)
        Whether to return the number of iterations.

    positive : boolean (default=False)
        Restrict coefficients to be >= 0.
        This option is only allowed with method 'lasso'. Note that the model
        coefficients will not converge to the ordinary-least-squares solution
        for small values of alpha. Only coefficients up to the smallest alpha
        value (``alphas_[alphas_ > 0.].min()`` when fit_path=True) reached by
        the stepwise Lars-Lasso algorithm are typically in congruence with the
        solution of the coordinate descent lasso_path function.

    Returns
    --------
    alphas : array, shape: [n_alphas + 1]
        Maximum of covariances (in absolute value) at each iteration.
        ``n_alphas`` is either ``max_iter``, ``n_features`` or the
        number of nodes in the path with ``alpha >= alpha_min``, whichever
        is smaller.

    active : array, shape [n_alphas]
        Indices of active variables at the end of the path.

    coefs : array, shape (n_features, n_alphas + 1)
        Coefficients along the path

    n_iter : int
        Number of iterations run. Returned only if return_n_iter is set
        to True.

    See also
    --------
    lasso_path
    LassoLars
    Lars
    LassoLarsCV
    LarsCV
    sklearn.decomposition.sparse_encode

    References
    ----------
    .. [1] "Least Angle Regression", Effron et al.
           http://statweb.stanford.edu/~tibs/ftp/lars.pdf

    .. [2] `Wikipedia entry on the Least-angle regression
           <https://en.wikipedia.org/wiki/Least-angle_regression>`_

    .. [3] `Wikipedia entry on the Lasso
           <https://en.wikipedia.org/wiki/Lasso_(statistics)>`_

    

## lars_path#if:return_path~1/else/assign:alpha, prev_alpha/item:np.array([0.])~1/arg:[0.]/item:0. {trail}
better ideas?

## lars_path#assign:sign_active {lead}
holds the sign of covariance

## lars_path#assign:L {lead}
will hold the cholesky factorization. Only lower part is
referenced.
We are initializing this to "zeros" and not empty, because
it is passed to scipy linalg functions and thus if it has NaNs,
even if they are in the upper part that it not used, we
get errors raised.
Once we support only scipy > 0.12 we can use check_finite=False and
go back to "empty"

## lars_path#if:Gram is None or Gram is False/if:copy_X/assign:X {lead}
force copy. setting the array to be fortran-ordered
speeds up the calculation of the (partial) Gram matrix
and allows to easily swap columns

## lars_path#assign:tiny32/arg:np.float32 {trail}
to avoid division by 0 warning

## lars_path#while:True/if:alpha[0] <= alpha_min + equality_tolerance {trail}
early stopping

## lars_path#while:True/if:alpha[0] <= alpha_min + equality_tolerance/if:abs(alpha[0] - alpha_min) > equality_tolerance/if:n_iter > 0 {lead}
interpolation factor 0 <= ss < 1

## lars_path#while:True/if:alpha[0] <= alpha_min + equality_tolerance/if:abs(alpha[0] - alpha_min) > equality_tolerance/if:n_iter > 0/assign:ss {lead}
In the first iteration, all alphas are zero, the formula
below would make ss a NaN

## lars_path#while:True/if:not drop/if:positive {lead}
\#########################################################
Append x_j to the Cholesky factorization of (Xa * Xa') #
                                                       #
           ( L   0 )                                   #
    L  ->  (       )  , where L * w = Xa' x_j          #
           ( w   z )    and z = ||x_j||                #
                                                       #
\#########################################################

## lars_path#while:True/if:not drop/assign:Cov {trail}
remove Cov[0]

## lars_path#while:True/if:not drop/if:Gram is None/else/assign:Gram[m], Gram[n] {lead}
swap does only work inplace if matrix is fortran
contiguous ...

## lars_path#while:True/if:not drop/if:n_active {lead}
Update the cholesky decomposition for the Gram matrix

## lars_path#while:True/if:not drop/if:diag < 1e-7/call:warnings.warn {lead~1}
The system is becoming too ill-conditioned.
We have degenerate vectors in our active set.
We'll 'drop for good' the last regressor added.

## lars_path#while:True/if:not drop/if:diag < 1e-7/call:warnings.warn {lead~2}
Note: this case is very rare. It is no longer triggered by
the test suite. The `equality_tolerance` margin added in 0.16
to get early stopping to work consistently on all versions of
Python including 32 bit Python under Windows seems to make it
very difficult to trigger the 'drop for good' strategy.

## lars_path#while:True/if:not drop/if:diag < 1e-7/assign:Cov {lead}
XXX: need to figure a 'drop for good' way

## lars_path#while:True/if:method == 'lasso' and n_iter > 0 and prev_alpha[0] < alpha[0]/call:warnings.warn {lead}
alpha is increasing. This is because the updates of Cov are
bringing in too much numerical error that is greater than
than the remaining correlation with the
regressors. Time to bail out

## lars_path#while:True/assign:least_squares, info {lead}
least squares solution

## lars_path#while:True/if:least_squares.size == 1 and least_squares == 0/assign:least_squares[...] {lead}
This happens because sign_active[:n_active] = 0

## lars_path#while:True/if:least_squares.size == 1 and least_squares == 0/else/assign:AA {lead}
is this really needed ?

## lars_path#while:True/if:least_squares.size == 1 and least_squares == 0/else/if:not np.isfinite(AA)/assign:i {lead}
L is too ill-conditioned

## lars_path#while:True/if:Gram is None/assign:eq_dir {lead}
equiangular direction of variables in the active set

## lars_path#while:True/if:Gram is None/assign:corr_eq_dir {lead}
correlation between each unactive variables and
eqiangular vector

## lars_path#while:True/if:Gram is None/else/assign:corr_eq_dir {lead}
if huge number of features, this takes 50% of time, I
think could be avoided if we just update it using an
orthogonal (QR) decomposition of X

## lars_path#while:True/assign:drop {lead}
TODO: better names for these variables: z

## lars_path#while:True/if:z_pos < gamma_/assign:idx {lead}
some coefficients have changed sign

## lars_path#while:True/if:z_pos < gamma_/assign:sign_active[idx] {lead}
update the sign, important for LAR

## lars_path#while:True/if:return_path~2/if:n_iter >= coefs.shape[0]/assign:add_features {lead}
resize the coefs and alphas array

## lars_path#while:True/if:return_path~2/else/assign:prev_coef {lead}
mimic the effect of incrementing n_iter on the array references

## lars_path#while:True/assign:Cov {lead}
update correlations

## lars_path#while:True/if:drop and method == 'lasso' {lead}
See if any coefficient has changed sign

## lars_path#while:True/if:drop and method == 'lasso'/expr:[arrayfuncs.cholesky_delete(L[:n_active, :n_active], ii) for ii in idx] {lead}
handle the case when idx is not length of 1

## lars_path#while:True/if:drop and method == 'lasso'/assign:drop_idx {lead}
handle the case when idx is not length of 1

## lars_path#while:True/if:drop and method == 'lasso'/if:Gram is None/for:ii in idx {lead}
propagate dropped variable

## lars_path#while:True/if:drop and method == 'lasso'/if:Gram is None/for:ii in idx/for:i in range(ii, n_active)/assign:indices[i], indices[i + 1] {lead}
yeah this is stupid

## lars_path#while:True/if:drop and method == 'lasso'/if:Gram is None/assign:residual {lead}
TODO: this could be updated

## lars_path#while:True/if:drop and method == 'lasso'/if:Gram is None/else/assign:residual {lead~1}
Cov_n = Cov_j + x_j * X + increment(betas) TODO:
will this still work with multiple drops ?

## lars_path#while:True/if:drop and method == 'lasso'/if:Gram is None/else/assign:residual {lead~2}
recompute covariance. Probably could be done better
wrong as Xy is not swapped with the rest of variables

## lars_path#while:True/if:drop and method == 'lasso'/if:Gram is None/else/assign:residual {lead~3}
TODO: this could be updated

## lars_path#while:True/if:drop and method == 'lasso'/assign:sign_active~2/arg:sign_active {trail}
just to maintain size

## lars_path#if:return_path~2/assign:alphas {lead}
resize coefs in case of early stop

## Lars {lead}
\##############################################################################
Estimator classes

## Lars._fit {doc}
Auxiliary method to fit the model using X, y as training data

## Lars.fit {doc}
Fit the model using X, y as training data.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            Training data.

        y : array-like, shape (n_samples,) or (n_samples, n_targets)
            Target values.

        Xy : array-like, shape (n_samples,) or (n_samples, n_targets), \
                optional
            Xy = np.dot(X.T, y) that can be precomputed. It is useful
            only when the Gram matrix is precomputed.

        Returns
        -------
        self : object
            returns an instance of self.
        

## Lars.fit#if:hasattr(self, 'n_nonzero_coefs')/assign:alpha {trail}
n_nonzero_coefs parametrization takes priority

## _check_copy_and_writeable {lead}
\##############################################################################
Cross-validated estimator classes

## _lars_path_residues {doc}
Compute the residues on left-out data for a full LARS path

    Parameters
    -----------
    X_train : array, shape (n_samples, n_features)
        The data to fit the LARS on

    y_train : array, shape (n_samples)
        The target variable to fit LARS on

    X_test : array, shape (n_samples, n_features)
        The data to compute the residues on

    y_test : array, shape (n_samples)
        The target variable to compute the residues on

    Gram : None, 'auto', array, shape: (n_features, n_features), optional
        Precomputed Gram matrix (X' * X), if ``'auto'``, the Gram
        matrix is precomputed from the given X, if there are more samples
        than features

    copy : boolean, optional
        Whether X_train, X_test, y_train and y_test should be copied;
        if False, they may be overwritten.

    method : 'lar' | 'lasso'
        Specifies the returned model. Select ``'lar'`` for Least Angle
        Regression, ``'lasso'`` for the Lasso.

    verbose : integer, optional
        Sets the amount of verbosity

    fit_intercept : boolean
        whether to calculate the intercept for this model. If set
        to false, no intercept will be used in calculations
        (e.g. data is expected to be already centered).

    positive : boolean (default=False)
        Restrict coefficients to be >= 0. Be aware that you might want to
        remove fit_intercept which is set True by default.
        See reservations for using this option in combination with method
        'lasso' for expected small values of alpha in the doc of LassoLarsCV
        and LassoLarsIC.

    normalize : boolean, optional, default True
        This parameter is ignored when ``fit_intercept`` is set to False.
        If True, the regressors X will be normalized before regression by
        subtracting the mean and dividing by the l2-norm.
        If you wish to standardize, please use
        :class:`sklearn.preprocessing.StandardScaler` before calling ``fit``
        on an estimator with ``normalize=False``.

    max_iter : integer, optional
        Maximum number of iterations to perform.

    eps : float, optional
        The machine-precision regularization in the computation of the
        Cholesky diagonal factors. Increase this for very ill-conditioned
        systems. Unlike the ``tol`` parameter in some iterative
        optimization-based algorithms, this parameter does not control
        the tolerance of the optimization.


    Returns
    --------
    alphas : array, shape (n_alphas,)
        Maximum of covariances (in absolute value) at each iteration.
        ``n_alphas`` is either ``max_iter`` or ``n_features``, whichever
        is smaller.

    active : list
        Indices of active variables at the end of the path.

    coefs : array, shape (n_features, n_alphas)
        Coefficients along the path

    residues : array, shape (n_alphas, n_samples)
        Residues of the prediction on the test data
    

## LarsCV {doc}
Cross-validated Least Angle Regression model

    Read more in the :ref:`User Guide <least_angle_regression>`.

    Parameters
    ----------
    fit_intercept : boolean
        whether to calculate the intercept for this model. If set
        to false, no intercept will be used in calculations
        (e.g. data is expected to be already centered).

    verbose : boolean or integer, optional
        Sets the verbosity amount

    max_iter : integer, optional
        Maximum number of iterations to perform.

    normalize : boolean, optional, default True
        This parameter is ignored when ``fit_intercept`` is set to False.
        If True, the regressors X will be normalized before regression by
        subtracting the mean and dividing by the l2-norm.
        If you wish to standardize, please use
        :class:`sklearn.preprocessing.StandardScaler` before calling ``fit``
        on an estimator with ``normalize=False``.

    precompute : True | False | 'auto' | array-like
        Whether to use a precomputed Gram matrix to speed up
        calculations. If set to ``'auto'`` let us decide. The Gram matrix
        cannot be passed as argument since we will use only subsets of X.

    cv : int, cross-validation generator or an iterable, optional
        Determines the cross-validation splitting strategy.
        Possible inputs for cv are:

        - None, to use the default 3-fold cross-validation,
        - integer, to specify the number of folds.
        - An object to be used as a cross-validation generator.
        - An iterable yielding train/test splits.

        For integer/None inputs, :class:`KFold` is used.

        Refer :ref:`User Guide <cross_validation>` for the various
        cross-validation strategies that can be used here.

    max_n_alphas : integer, optional
        The maximum number of points on the path used to compute the
        residuals in the cross-validation

    n_jobs : integer, optional
        Number of CPUs to use during the cross validation. If ``-1``, use
        all the CPUs

    eps : float, optional
        The machine-precision regularization in the computation of the
        Cholesky diagonal factors. Increase this for very ill-conditioned
        systems.

    copy_X : boolean, optional, default True
        If ``True``, X will be copied; else, it may be overwritten.

    positive : boolean (default=False)
        Restrict coefficients to be >= 0. Be aware that you might want to
        remove fit_intercept which is set True by default.

        .. deprecated:: 0.20
            The option is broken and deprecated. It will be removed in v0.22.

    Attributes
    ----------
    coef_ : array, shape (n_features,)
        parameter vector (w in the formulation formula)

    intercept_ : float
        independent term in decision function

    coef_path_ : array, shape (n_features, n_alphas)
        the varying values of the coefficients along the path

    alpha_ : float
        the estimated regularization parameter alpha

    alphas_ : array, shape (n_alphas,)
        the different values of alpha along the path

    cv_alphas_ : array, shape (n_cv_alphas,)
        all the values of alpha along the path for the different folds

    mse_path_ : array, shape (n_folds, n_cv_alphas)
        the mean square error on left-out for each fold along the path
        (alpha values given by ``cv_alphas``)

    n_iter_ : array-like or int
        the number of iterations run by Lars with the optimal alpha.

    See also
    --------
    lars_path, LassoLars, LassoLarsCV
    

## LarsCV.fit {doc}
Fit the model using X, y as training data.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            Training data.

        y : array-like, shape (n_samples,)
            Target values.

        Returns
        -------
        self : object
            returns an instance of self.
        

## LarsCV.fit#assign:cv {lead}
init cross-validation generator

## LarsCV.fit#assign:Gram {lead}
As we use cross-validation, the Gram matrix is not precomputed here

## LarsCV.fit#assign:all_alphas~2 {lead}
Unique also sorts

## LarsCV.fit#assign:stride {lead}
Take at most max_n_alphas values

## LarsCV.fit#assign:i_best_alpha {lead}
Select the alpha that minimizes left-out error

## LarsCV.alpha_ {lead}
Store our parameters

## LarsCV.fit#call:self._fit {lead}
Now compute the full model
it will call a lasso internally when self if LassoLarsCV
as self.method == 'lasso'

## LarsCV.alpha#return {lead}
impedance matching for the above Lars.fit (should not be documented)

## LassoLarsCV {doc}
Cross-validated Lasso, using the LARS algorithm

    The optimization objective for Lasso is::

    (1 / (2 * n_samples)) * ||y - Xw||^2_2 + alpha * ||w||_1

    Read more in the :ref:`User Guide <least_angle_regression>`.

    Parameters
    ----------
    fit_intercept : boolean
        whether to calculate the intercept for this model. If set
        to false, no intercept will be used in calculations
        (e.g. data is expected to be already centered).

    verbose : boolean or integer, optional
        Sets the verbosity amount

    max_iter : integer, optional
        Maximum number of iterations to perform.

    normalize : boolean, optional, default True
        This parameter is ignored when ``fit_intercept`` is set to False.
        If True, the regressors X will be normalized before regression by
        subtracting the mean and dividing by the l2-norm.
        If you wish to standardize, please use
        :class:`sklearn.preprocessing.StandardScaler` before calling ``fit``
        on an estimator with ``normalize=False``.

    precompute : True | False | 'auto'
        Whether to use a precomputed Gram matrix to speed up
        calculations. If set to ``'auto'`` let us decide. The Gram matrix
        cannot be passed as argument since we will use only subsets of X.

    cv : int, cross-validation generator or an iterable, optional
        Determines the cross-validation splitting strategy.
        Possible inputs for cv are:

        - None, to use the default 3-fold cross-validation,
        - integer, to specify the number of folds.
        - An object to be used as a cross-validation generator.
        - An iterable yielding train/test splits.

        For integer/None inputs, :class:`KFold` is used.

        Refer :ref:`User Guide <cross_validation>` for the various
        cross-validation strategies that can be used here.

    max_n_alphas : integer, optional
        The maximum number of points on the path used to compute the
        residuals in the cross-validation

    n_jobs : integer, optional
        Number of CPUs to use during the cross validation. If ``-1``, use
        all the CPUs

    eps : float, optional
        The machine-precision regularization in the computation of the
        Cholesky diagonal factors. Increase this for very ill-conditioned
        systems.

    copy_X : boolean, optional, default True
        If True, X will be copied; else, it may be overwritten.

    positive : boolean (default=False)
        Restrict coefficients to be >= 0. Be aware that you might want to
        remove fit_intercept which is set True by default.
        Under the positive restriction the model coefficients do not converge
        to the ordinary-least-squares solution for small values of alpha.
        Only coefficients up to the smallest alpha value (``alphas_[alphas_ >
        0.].min()`` when fit_path=True) reached by the stepwise Lars-Lasso
        algorithm are typically in congruence with the solution of the
        coordinate descent Lasso estimator.
        As a consequence using LassoLarsCV only makes sense for problems where
        a sparse solution is expected and/or reached.

    Attributes
    ----------
    coef_ : array, shape (n_features,)
        parameter vector (w in the formulation formula)

    intercept_ : float
        independent term in decision function.

    coef_path_ : array, shape (n_features, n_alphas)
        the varying values of the coefficients along the path

    alpha_ : float
        the estimated regularization parameter alpha

    alphas_ : array, shape (n_alphas,)
        the different values of alpha along the path

    cv_alphas_ : array, shape (n_cv_alphas,)
        all the values of alpha along the path for the different folds

    mse_path_ : array, shape (n_folds, n_cv_alphas)
        the mean square error on left-out for each fold along the path
        (alpha values given by ``cv_alphas``)

    n_iter_ : array-like or int
        the number of iterations run by Lars with the optimal alpha.

    Notes
    -----

    The object solves the same problem as the LassoCV object. However,
    unlike the LassoCV, it find the relevant alphas values by itself.
    In general, because of this property, it will be more stable.
    However, it is more fragile to heavily multicollinear datasets.

    It is more efficient than the LassoCV if only a small number of
    features are selected compared to the total number, for instance if
    there are very few samples compared to the number of features.

    See also
    --------
    lars_path, LassoLars, LarsCV, LassoCV
    

## LassoLarsCV.positive {post}
XXX : we don't use super(LarsCV, self).__init__
to avoid setting n_nonzero_coefs

## LassoLarsIC.fit {doc}
Fit the model using X, y as training data.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            training data.

        y : array-like, shape (n_samples,)
            target values. Will be cast to X's dtype if necessary

        copy_X : boolean, optional, default True
            If ``True``, X will be copied; else, it may be overwritten.

        Returns
        -------
        self : object
            returns an instance of self.
        

## LassoLarsIC.fit#if:self.criterion == 'aic'/assign:K {trail}
AIC

## LassoLarsIC.fit#if:self.criterion == 'aic'/elif:self.criterion == 'bic'/assign:K/arg:n_samples {trail}
BIC

## LassoLarsIC.fit#assign:R {trail}
residuals

## LassoLarsIC.fit#assign:df/arg:coef_path_.shape[1] {trail}
Degrees of freedom

## LassoLarsIC.fit#for:k, coef in enumerate(coef_path_.T)/assign:df[k] {lead}
get the number of degrees of freedom equal to:
Xc = X[:, mask]
Trace(Xc * inv(Xc.T, Xc) * Xc.T) ie the number of non-zero coefs

## LassoLarsIC.criterion_ {trail}
Eqns. 2.15--16 in (Zou et al, 2007)
