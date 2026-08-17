---
style: numpy
---

## <module> {doc}

The :mod:`sklearn.pls` module implements Partial Least Squares (PLS).


## <module>#import:warnings {lead}
Author: Edouard Duchesnay <edouard.duchesnay@cea.fr>
License: BSD 3 clause

## _nipals_twoblocks_inner_loop {doc}
Inner loop of the iterative NIPALS algorithm.

    Provides an alternative to the svd(X'Y); returns the first left and right
    singular vectors of X'Y.  See PLS for the meaning of the parameters.  It is
    similar to the Power method for determining the eigenvectors and
    eigenvalues of a X'Y.
    

## _nipals_twoblocks_inner_loop#while:True {lead}
Inner loop of the Wold algo.

## _nipals_twoblocks_inner_loop#while:True/if:mode == "B"~1 {lead}
1.1 Update u: the X weights

## _nipals_twoblocks_inner_loop#while:True/if:mode == "B"~1/if:X_pinv is None/assign:X_pinv {lead}
We use slower pinv2 (same as np.linalg.pinv) for stability
reasons

## _nipals_twoblocks_inner_loop#while:True/if:mode == "B"~1/else {trail}
mode A

## _nipals_twoblocks_inner_loop#while:True/if:mode == "B"~1/else/assign:x_weights {lead}
Mode A regress each X column on y_score

## _nipals_twoblocks_inner_loop#while:True/if:np.dot(x_weights.T, x_weights) < eps {lead}
If y_score only has zeros x_weights will only have zeros. In
this case add an epsilon to converge to a more acceptable
solution

## _nipals_twoblocks_inner_loop#while:True/assign:x_weights {lead}
1.2 Normalize u

## _nipals_twoblocks_inner_loop#while:True/assign:x_score {lead}
1.3 Update x_score: the X latent scores

## _nipals_twoblocks_inner_loop#while:True/if:mode == "B"~2 {lead}
2.1 Update y_weights

## _nipals_twoblocks_inner_loop#while:True/if:mode == "B"~2/if:Y_pinv is None/assign:Y_pinv/arg:Y {trail}
compute once pinv(Y)

## _nipals_twoblocks_inner_loop#while:True/if:mode == "B"~2/else/assign:y_weights {lead}
Mode A regress each Y column on x_score

## _nipals_twoblocks_inner_loop#while:True/if:norm_y_weights {lead}
2.2 Normalize y_weights

## _nipals_twoblocks_inner_loop#while:True/assign:y_score {lead}
2.3 Update y_score: the Y latent scores

## _nipals_twoblocks_inner_loop#while:True/assign:x_weights_diff {lead}
y_score = np.dot(Y, y_weights) / np.dot(y_score.T, y_score) ## BUG

## _center_scale_xy {doc}
 Center X, Y and scale if the scale parameter==True

    Returns
    -------
        X, Y, x_mean, y_mean, x_std, y_std
    

## _center_scale_xy#assign:x_mean {lead}
center

## _center_scale_xy#if:scale {lead}
scale

## _PLS {doc}
Partial Least Squares (PLS)

    This class implements the generic PLS algorithm, constructors' parameters
    allow to obtain a specific implementation such as:

    - PLS2 regression, i.e., PLS 2 blocks, mode A, with asymmetric deflation
      and unnormalized y weights such as defined by [Tenenhaus 1998] p. 132.
      With univariate response it implements PLS1.

    - PLS canonical, i.e., PLS 2 blocks, mode A, with symmetric deflation and
      normalized y weights such as defined by [Tenenhaus 1998] (p. 132) and
      [Wegelin et al. 2000]. This parametrization implements the original Wold
      algorithm.

    We use the terminology defined by [Wegelin et al. 2000].
    This implementation uses the PLS Wold 2 blocks algorithm based on two
    nested loops:
        (i) The outer loop iterate over components.
        (ii) The inner loop estimates the weights vectors. This can be done
        with two algo. (a) the inner loop of the original NIPALS algo. or (b) a
        SVD on residuals cross-covariance matrices.

    n_components : int, number of components to keep. (default 2).

    scale : boolean, scale data? (default True)

    deflation_mode : str, "canonical" or "regression". See notes.

    mode : "A" classical PLS and "B" CCA. See notes.

    norm_y_weights : boolean, normalize Y weights to one? (default False)

    algorithm : string, "nipals" or "svd"
        The algorithm used to estimate the weights. It will be called
        n_components times, i.e. once for each iteration of the outer loop.

    max_iter : int (default 500)
        The maximum number of iterations
        of the NIPALS inner loop (used only if algorithm="nipals")

    tol : non-negative real, default 1e-06
        The tolerance used in the iterative algorithm.

    copy : boolean, default True
        Whether the deflation should be done on a copy. Let the default
        value to True unless you don't care about side effects.

    Attributes
    ----------
    x_weights_ : array, [p, n_components]
        X block weights vectors.

    y_weights_ : array, [q, n_components]
        Y block weights vectors.

    x_loadings_ : array, [p, n_components]
        X block loadings vectors.

    y_loadings_ : array, [q, n_components]
        Y block loadings vectors.

    x_scores_ : array, [n_samples, n_components]
        X scores.

    y_scores_ : array, [n_samples, n_components]
        Y scores.

    x_rotations_ : array, [p, n_components]
        X block to latents rotations.

    y_rotations_ : array, [q, n_components]
        Y block to latents rotations.

    coef_ : array, [p, q]
        The coefficients of the linear model: ``Y = X coef_ + Err``

    n_iter_ : array-like
        Number of iterations of the NIPALS inner loop for each
        component. Not useful if the algorithm given is "svd".

    References
    ----------

    Jacob A. Wegelin. A survey of Partial Least Squares (PLS) methods, with
    emphasis on the two-block case. Technical Report 371, Department of
    Statistics, University of Washington, Seattle, 2000.

    In French but still a reference:
    Tenenhaus, M. (1998). La regression PLS: theorie et pratique. Paris:
    Editions Technic.

    See also
    --------
    PLSCanonical
    PLSRegression
    CCA
    PLS_SVD
    

## _PLS.fit {doc}
Fit model to data.

        Parameters
        ----------
        X : array-like, shape = [n_samples, n_features]
            Training vectors, where n_samples is the number of samples and
            n_features is the number of predictors.

        Y : array-like, shape = [n_samples, n_targets]
            Target vectors, where n_samples is the number of samples and
            n_targets is the number of response variables.
        

## _PLS.fit#call:check_consistent_length {lead}
copy since this will contains the residuals (deflated) matrices

## _PLS.fit#assign:X, Y, self.x_mean_, self.y_mean_, self.x_std_, self.y_std_ {lead}
Scale (in place)

## _PLS.fit#assign:Xk {lead}
Residuals (deflated) matrices

## _PLS.x_scores_ {lead}
Results matrices

## _PLS.fit#for:k in range(self.n_components) {lead}
NIPALS algo: outer loop, over components

## _PLS.fit#for:k in range(self.n_components)/if:np.all(np.dot(Yk.T, Yk) < np.finfo(np.double).eps)/call:warnings.warn {lead}
Yk constant

## _PLS.fit#for:k in range(self.n_components)/if:self.algorithm == "nipals" {lead}
1) weights estimation (inner loop)
-----------------------------------

## _PLS.fit#for:k in range(self.n_components)/assign:x_weights, y_weights {lead}
Forces sign stability of x_weights and y_weights
Sign undeterminacy issue from svd if algorithm == "svd"
and from platform dependent computation if algorithm == 'nipals'

## _PLS.fit#for:k in range(self.n_components)/assign:x_scores {lead}
compute scores

## _PLS.fit#for:k in range(self.n_components)/if:np.dot(x_scores.T, x_scores) < np.finfo(np.double).eps {lead}
test for null variance

## _PLS.fit#for:k in range(self.n_components)/assign:x_loadings {lead}
2) Deflation (in place)
----------------------
Possible memory footprint reduction may done here: in order to
avoid the allocation of a data chunk for the rank-one
approximations matrix which is then subtracted to Xk, we suggest
to perform a column-wise deflation.

- regress Xk's on x_score

## _PLS.fit#for:k in range(self.n_components)/assign:Xk {lead}
- subtract rank-one approximations to obtain remainder matrix

## _PLS.fit#for:k in range(self.n_components)/if:self.deflation_mode == "canonical"/assign:y_loadings {lead}
- regress Yk's on y_score, then subtract rank-one approx.

## _PLS.fit#for:k in range(self.n_components)/if:self.deflation_mode == "regression"/assign:y_loadings {lead}
- regress Yk's on x_score, then subtract rank-one approx.

## _PLS.fit#for:k in range(self.n_components)/assign:self.x_scores_[:, k] {lead}
3) Store weights, scores and loadings # Notation:

## _PLS.fit#for:k in range(self.n_components)/assign:self.x_scores_[:, k] {trail}
T

## _PLS.fit#for:k in range(self.n_components)/assign:self.y_scores_[:, k] {trail}
U

## _PLS.fit#for:k in range(self.n_components)/assign:self.x_weights_[:, k] {trail}
W

## _PLS.fit#for:k in range(self.n_components)/assign:self.y_weights_[:, k] {trail}
C

## _PLS.fit#for:k in range(self.n_components)/assign:self.x_loadings_[:, k] {trail}
P

## _PLS.fit#for:k in range(self.n_components)/assign:self.y_loadings_[:, k] {trail}
Q

## _PLS.fit#for:k in range(self.n_components) {post}
Such that: X = TP' + Err and Y = UQ' + Err

## _PLS.x_rotations_ {lead}
4) rotations from input space to transformed space (scores)
T = X W(P'W)^-1 = XW* (W* : p x k matrix)
U = Y C(Q'C)^-1 = YC* (W* : q x k matrix)

## _PLS.coef_ {lead}
FIXME what's with the if?
Estimate regression coefficient
Regress Y on T
Y = TQ' + Err,
Then express in function of X
Y = X W(P'W)^-1Q' + Err = XB + Err
=> B = W*Q' (p x q)

## _PLS.transform {doc}
Apply the dimension reduction learned on the train data.

        Parameters
        ----------
        X : array-like, shape = [n_samples, n_features]
            Training vectors, where n_samples is the number of samples and
            n_features is the number of predictors.

        Y : array-like, shape = [n_samples, n_targets]
            Target vectors, where n_samples is the number of samples and
            n_targets is the number of response variables.

        copy : boolean, default True
            Whether to copy X and Y, or perform in-place normalization.

        Returns
        -------
        x_scores if Y is not given, (x_scores, y_scores) otherwise.
        

## _PLS.transform#assign:X~2 {lead}
Normalize

## _PLS.transform#assign:x_scores {lead}
Apply rotation

## _PLS.predict {doc}
Apply the dimension reduction learned on the train data.

        Parameters
        ----------
        X : array-like, shape = [n_samples, n_features]
            Training vectors, where n_samples is the number of samples and
            n_features is the number of predictors.

        copy : boolean, default True
            Whether to copy X and Y, or perform in-place normalization.

        Notes
        -----
        This call requires the estimation of a p x q matrix, which may
        be an issue in high dimensional space.
        

## _PLS.predict#assign:X~2 {lead}
Normalize

## _PLS.fit_transform {doc}
Learn and apply the dimension reduction on the train data.

        Parameters
        ----------
        X : array-like, shape = [n_samples, n_features]
            Training vectors, where n_samples is the number of samples and
            n_features is the number of predictors.

        y : array-like, shape = [n_samples, n_targets]
            Target vectors, where n_samples is the number of samples and
            n_targets is the number of response variables.

        Returns
        -------
        x_scores if Y is not given, (x_scores, y_scores) otherwise.
        

## PLSSVD {doc}
Partial Least Square SVD

    Simply perform a svd on the crosscovariance matrix: X'Y
    There are no iterative deflation here.

    Read more in the :ref:`User Guide <cross_decomposition>`.

    Parameters
    ----------
    n_components : int, default 2
        Number of components to keep.

    scale : boolean, default True
        Whether to scale X and Y.

    copy : boolean, default True
        Whether to copy X and Y, or perform in-place computations.

    Attributes
    ----------
    x_weights_ : array, [p, n_components]
        X block weights vectors.

    y_weights_ : array, [q, n_components]
        Y block weights vectors.

    x_scores_ : array, [n_samples, n_components]
        X scores.

    y_scores_ : array, [n_samples, n_components]
        Y scores.

    See also
    --------
    PLSCanonical
    CCA
    

## PLSSVD.fit {doc}
Fit model to data.

        Parameters
        ----------
        X : array-like, shape = [n_samples, n_features]
            Training vectors, where n_samples is the number of samples and
            n_features is the number of predictors.

        Y : array-like, shape = [n_samples, n_targets]
            Target vectors, where n_samples is the number of samples and
            n_targets is the number of response variables.
        

## PLSSVD.fit#call:check_consistent_length {lead}
copy since this will contains the centered data

## PLSSVD.fit#assign:X, Y, self.x_mean_, self.y_mean_, self.x_std_, self.y_std_ {lead}
Scale (in place)

## PLSSVD.fit#assign:C {lead}
svd(X'Y)

## PLSSVD.fit#if:self.n_components >= np.min(C.shape) {lead}
The arpack svds solver only works if the number of extracted
components is smaller than rank(X) - 1. Hence, if we want to extract
all the components (C.shape[1]), we have to use another one. Else,
let's use arpacks to compute only the interesting components.

## PLSSVD.fit#assign:U, V {lead}
Deterministic output

## PLSSVD.transform {doc}

        Apply the dimension reduction learned on the train data.

        Parameters
        ----------
        X : array-like, shape = [n_samples, n_features]
            Training vectors, where n_samples is the number of samples and
            n_features is the number of predictors.

        Y : array-like, shape = [n_samples, n_targets]
            Target vectors, where n_samples is the number of samples and
            n_targets is the number of response variables.
        

## PLSSVD.fit_transform {doc}
Learn and apply the dimension reduction on the train data.

        Parameters
        ----------
        X : array-like, shape = [n_samples, n_features]
            Training vectors, where n_samples is the number of samples and
            n_features is the number of predictors.

        y : array-like, shape = [n_samples, n_targets]
            Target vectors, where n_samples is the number of samples and
            n_targets is the number of response variables.

        Returns
        -------
        x_scores if Y is not given, (x_scores, y_scores) otherwise.
        
