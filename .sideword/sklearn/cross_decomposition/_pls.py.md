---
style: numpy
---

## <module> {doc}

The :mod:`sklearn.pls` module implements Partial Least Squares (PLS).


## <module>#import:numbers {lead}
Author: Edouard Duchesnay <edouard.duchesnay@cea.fr>
License: BSD 3 clause

## <module>#if:sp_version >= parse_version("1.7")/import:scipy.linalg {lead}
Starting in scipy 1.7 pinv2 was deprecated in favor of pinv.
pinv now uses the svd to compute the pseudo-inverse.

## _pinv2_old#assign:u, s, vh {lead}
Used previous scipy pinv2 that was updated in:
https://github.com/scipy/scipy/pull/10067
We can not set `cond` or `rcond` for pinv2 in scipy >= 1.3 to keep the
same behavior of pinv2 for scipy < 1.3, because the condition used to
determine the rank is dependent on the output of svd.

## _get_first_singular_vectors_power_method {doc}
Return the first left and right singular vectors of X'Y.

    Provides an alternative to the svd(X'Y) and uses the power method instead.
    With norm_y_weights to True and in mode A, this corresponds to the
    algorithm section 11.3 of the Wegelin's review, except this starts at the
    "update saliences" part.
    

## _get_first_singular_vectors_power_method#assign:x_weights_old {trail}
init to big value for first convergence check

## _get_first_singular_vectors_power_method#if:mode == "B"/assign:X_pinv, Y_pinv {lead}
Precompute pseudo inverse matrices
Basically: X_pinv = (X.T X)^-1 X.T
Which requires inverting a (n_features, n_features) matrix.
As a result, and as detailed in the Wegelin's review, CCA (i.e. mode
B) will be unstable if n_features > n_samples or n_targets >
n_samples

## _get_first_singular_vectors_svd {doc}
Return the first left and right singular vectors of X'Y.

    Here the whole SVD is computed.
    

## _center_scale_xy {doc}
Center X, Y and scale if the scale parameter==True

    Returns
    -------
        X, Y, x_mean, y_mean, x_std, y_std
    

## _center_scale_xy#assign:x_mean {lead}
center

## _center_scale_xy#if:scale {lead}
scale

## _svd_flip_1d {doc}
Same as svd_flip but works on 1d arrays, and is inplace

## _svd_flip_1d#assign:biggest_abs_val_idx {lead}
svd_flip would force us to convert to 2d array and would also return 2d
arrays. We don't want that.

## _PLS {doc}
Partial Least Squares (PLS)

    This class implements the generic PLS algorithm.

    Main ref: Wegelin, a survey of Partial Least Squares (PLS) methods,
    with emphasis on the two-block case
    https://stat.uw.edu/sites/default/files/files/reports/2000/tr371.pdf
    

## _PLS.fit {doc}
Fit model to data.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Training vectors, where `n_samples` is the number of samples and
            `n_features` is the number of predictors.

        Y : array-like of shape (n_samples,) or (n_samples, n_targets)
            Target vectors, where `n_samples` is the number of samples and
            `n_targets` is the number of response variables.

        Returns
        -------
        self : object
            Fitted model.
        

## _PLS.fit#assign:rank_upper_bound {lead}
With PLSRegression n_components is bounded by the rank of (X.T X) see
Wegelin page 25. With CCA and PLSCanonical, n_components is bounded
by the rank of X and the rank of Y: see Wegelin page 12

## _PLS._norm_y_weights {trail}
1.1

## _PLS.fit#assign:Xk, Yk, self._x_mean, self._y_mean, self._x_std, self._y_std {lead}
Scale (in place)

## _PLS.x_weights_#arg:(p, n_components)/item:p {trail}
U

## _PLS.y_weights_#arg:(q, n_components)/item:q {trail}
V

## _PLS._x_scores#arg:(n, n_components)/item:n {trail}
Xi

## _PLS._y_scores#arg:(n, n_components)/item:n {trail}
Omega

## _PLS.x_loadings_#arg:(p, n_components)/item:p {trail}
Gamma

## _PLS.y_loadings_#arg:(q, n_components)/item:q {trail}
Delta

## _PLS.fit#assign:Y_eps {lead}
This whole thing corresponds to the algorithm in section 4.1 of the
review from Wegelin. See above for a notation mapping from code to
paper.

## _PLS.fit#for:k in range(n_components)/if:self.algorithm == "nipals" {lead}
Find first left and right singular vectors of the X.T.dot(Y)
cross-covariance matrix.

## _PLS.fit#for:k in range(n_components)/if:self.algorithm == "nipals"/assign:Yk_mask {lead}
Replace columns that are all close to zero with zeros

## _PLS.fit#for:k in range(n_components)/call:_svd_flip_1d {lead}
inplace sign flip for consistency across solvers and archs

## _PLS.fit#for:k in range(n_components)/assign:x_scores {lead}
compute scores, i.e. the projections of X and Y

## _PLS.fit#for:k in range(n_components)/assign:x_loadings {lead}
Deflation: subtract rank-one approx to obtain Xk+1 and Yk+1

## _PLS.fit#for:k in range(n_components)/if:self.deflation_mode == "canonical"/assign:y_loadings {lead}
regress Yk on y_score

## _PLS.fit#for:k in range(n_components)/if:self.deflation_mode == "regression"/assign:y_loadings {lead}
regress Yk on x_score

## _PLS.x_rotations_ {lead~1}
X was approximated as Xi . Gamma.T + X_(R+1)
Xi . Gamma.T is a sum of n_components rank-1 matrices. X_(R+1) is
whatever is left to fully reconstruct X, and can be 0 if X is of rank
n_components.
Similarly, Y was approximated as Omega . Delta.T + Y_(R+1)

## _PLS.x_rotations_ {lead~2}
Compute transformation matrices (rotations_). See User Guide.

## _PLS._coef_ {lead}
TODO(1.3): change `self._coef_` to `self.coef_`

## _PLS.transform {doc}
Apply the dimension reduction.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Samples to transform.

        Y : array-like of shape (n_samples, n_targets), default=None
            Target vectors.

        copy : bool, default=True
            Whether to copy `X` and `Y`, or perform in-place normalization.

        Returns
        -------
        x_scores, y_scores : array-like or tuple of array-like
            Return `x_scores` if `Y` is not given, `(x_scores, y_scores)` otherwise.
        

## _PLS.transform#assign:X~2 {lead}
Normalize

## _PLS.transform#assign:x_scores {lead}
Apply rotation

## _PLS.inverse_transform {doc}
Transform data back to its original space.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_components)
            New data, where `n_samples` is the number of samples
            and `n_components` is the number of pls components.

        Y : array-like of shape (n_samples, n_components)
            New target, where `n_samples` is the number of samples
            and `n_components` is the number of pls components.

        Returns
        -------
        X_reconstructed : ndarray of shape (n_samples, n_features)
            Return the reconstructed `X` data.

        Y_reconstructed : ndarray of shape (n_samples, n_targets)
            Return the reconstructed `X` target. Only returned when `Y` is given.

        Notes
        -----
        This transformation will only be exact if `n_components=n_features`.
        

## _PLS.inverse_transform#assign:X_reconstructed~1 {lead}
From pls space to original space

## _PLS.inverse_transform#assign:X_reconstructed~2 {lead}
Denormalize

## _PLS.inverse_transform#if:Y is not None/assign:Y_reconstructed~1 {lead}
From pls space to original space

## _PLS.inverse_transform#if:Y is not None/assign:Y_reconstructed~2 {lead}
Denormalize

## _PLS.predict {doc}
Predict targets of given samples.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Samples.

        copy : bool, default=True
            Whether to copy `X` and `Y`, or perform in-place normalization.

        Returns
        -------
        y_pred : ndarray of shape (n_samples,) or (n_samples, n_targets)
            Returns predicted values.

        Notes
        -----
        This call requires the estimation of a matrix of shape
        `(n_features, n_targets)`, which may be an issue in high dimensional
        space.
        

## _PLS.predict#assign:X~2 {lead}
Normalize

## _PLS.predict#assign:Ypred {lead}
TODO(1.3): change `self._coef_` to `self.coef_`

## _PLS.fit_transform {doc}
Learn and apply the dimension reduction on the train data.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Training vectors, where `n_samples` is the number of samples and
            `n_features` is the number of predictors.

        y : array-like of shape (n_samples, n_targets), default=None
            Target vectors, where `n_samples` is the number of samples and
            `n_targets` is the number of response variables.

        Returns
        -------
        self : ndarray of shape (n_samples, n_components)
            Return `x_scores` if `Y` is not given, `(x_scores, y_scores)` otherwise.
        

## _PLS.coef_ {doc}
The coefficients of the linear model.

## _PLS.coef_#if:hasattr(self, "_coef_") and getattr(self, "_coef_warning", True) {lead}
TODO(1.3): remove and change `self._coef_` to `self.coef_`
           remove catch warnings from `_get_feature_importances`
           delete self._coef_no_warning
           update the docstring of `coef_` and `intercept_` attribute

## _PLS._coef_warning {lead}
Only warn the first time

## PLSRegression.__init__ {lead}
This implementation provides the same results that 3 PLS packages
provided in the R language (R-project):
    - "mixOmics" with function pls(X, Y, mode = "regression")
    - "plspm " with function plsreg2(X, Y)
    - "pls" with function oscorespls.fit(X, Y)

## PLSRegression.fit {doc}
Fit model to data.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Training vectors, where `n_samples` is the number of samples and
            `n_features` is the number of predictors.

        Y : array-like of shape (n_samples,) or (n_samples, n_targets)
            Target vectors, where `n_samples` is the number of samples and
            `n_targets` is the number of response variables.

        Returns
        -------
        self : object
            Fitted model.
        

## PLSRegression.x_scores_ {lead}
expose the fitted attributes `x_scores_` and `y_scores_`

## PLSCanonical.__init__ {lead}
This implementation provides the same results that the "plspm" package
provided in the R language (R-project), using the function plsca(X, Y).
Results are equal or collinear with the function
``pls(..., mode = "canonical")`` of the "mixOmics" package. The
difference relies in the fact that mixOmics implementation does not
exactly implement the Wold algorithm since it does not normalize
y_weights to one.

## PLSSVD.fit {doc}
Fit model to data.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Training samples.

        Y : array-like of shape (n_samples,) or (n_samples, n_targets)
            Targets.

        Returns
        -------
        self : object
            Fitted estimator.
        

## PLSSVD.fit#assign:n_components {lead}
we'll compute the SVD of the cross-covariance matrix = X.T.dot(Y)
This matrix rank is at most min(n_samples, n_features, n_targets) so
n_components cannot be bigger than that.

## PLSSVD.fit#assign:C {lead}
Compute SVD of cross-covariance matrix

## PLSSVD.transform {doc}

        Apply the dimensionality reduction.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Samples to be transformed.

        Y : array-like of shape (n_samples,) or (n_samples, n_targets), \
                default=None
            Targets.

        Returns
        -------
        x_scores : array-like or tuple of array-like
            The transformed data `X_transformed` if `Y is not None`,
            `(X_transformed, Y_transformed)` otherwise.
        

## PLSSVD.fit_transform {doc}
Learn and apply the dimensionality reduction.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Training samples.

        y : array-like of shape (n_samples,) or (n_samples, n_targets), \
                default=None
            Targets.

        Returns
        -------
        out : array-like or tuple of array-like
            The transformed data `X_transformed` if `Y is not None`,
            `(X_transformed, Y_transformed)` otherwise.
        
