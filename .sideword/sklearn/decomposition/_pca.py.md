---
style: numpy
---

## <module> {doc}
 Principal Component Analysis.


## <module>#import:math {lead}
Author: Alexandre Gramfort <alexandre.gramfort@inria.fr>
        Olivier Grisel <olivier.grisel@ensta.org>
        Mathieu Blondel <mathieu@mblondel.org>
        Denis A. Engemann <denis-alexander.engemann@inria.fr>
        Michael Eickenberg <michael.eickenberg@inria.fr>
        Giorgio Patrini <giorgio.patrini@anu.edu.au>

License: BSD 3 clause

## _assess_dimension {doc}
Compute the log-likelihood of a rank ``rank`` dataset.

    The dataset is assumed to be embedded in gaussian noise of shape(n,
    dimf) having spectrum ``spectrum``. This implements the method of
    T. P. Minka.

    Parameters
    ----------
    spectrum : ndarray of shape (n_features,)
        Data spectrum.
    rank : int
        Tested rank value. It should be strictly lower than n_features,
        otherwise the method isn't specified (division by zero in equation
        (31) from the paper).
    n_samples : int
        Number of samples.

    Returns
    -------
    ll : float
        The log-likelihood.

    References
    ----------
    This implements the method of `Thomas P. Minka:
    Automatic Choice of Dimensionality for PCA. NIPS 2000: 598-604
    <https://proceedings.neurips.cc/paper/2000/file/7503cfacd12053d309b6bed5c89de212-Paper.pdf>`_
    

## _assess_dimension#if:spectrum[rank - 1] < eps/return {lead}
When the tested rank is associated with a small eigenvalue, there's
no point in computing the log-likelihood: it's going to be very
small and won't be the max anyway. Also, it can lead to numerical
issues below when computing pa, in particular in log((spectrum[i] -
spectrum[j]) because this will take the log of something very small.

## _infer_dimension {doc}
Infers the dimension of a dataset with a given spectrum.

    The returned value will be in [1, n_features - 1].
    

## _infer_dimension#assign:ll[0] {trail}
we don't want to return n_components = 0

## PCA.n_features_#decorator:deprecated {lead}
TODO(1.4): remove in 1.4
mypy error: Decorated property not supported

## PCA.fit {doc}
Fit the model with X.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Training data, where `n_samples` is the number of samples
            and `n_features` is the number of features.

        y : Ignored
            Ignored.

        Returns
        -------
        self : object
            Returns the instance itself.
        

## PCA.fit_transform {doc}
Fit the model with X and apply the dimensionality reduction on X.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Training data, where `n_samples` is the number of samples
            and `n_features` is the number of features.

        y : Ignored
            Ignored.

        Returns
        -------
        X_new : ndarray of shape (n_samples, n_components)
            Transformed values.

        Notes
        -----
        This method returns a Fortran-ordered array. To convert it to a
        C-ordered array, use 'np.ascontiguousarray'.
        

## PCA.fit_transform#if:self.whiten/assign:U {lead}
X_new = X * V / S * sqrt(n_samples) = U * sqrt(n_samples)

## PCA.fit_transform#if:self.whiten/else/assign:U {lead}
X_new = X * V = U * S * Vt * V = U * S

## PCA._fit {doc}
Dispatch to the right submethod depending on the chosen solver.

## PCA._fit#if:issparse(X) {lead}
Raise an error for sparse input.
This is more informative than the generic one raised by check_array.

## PCA._fit#if:self.n_components is None {lead}
Handle n_components==None

## PCA._fit_svd_solver {lead}
Handle svd_solver

## PCA._fit#if:self._fit_svd_solver == "auto"/if:max(X.shape) <= 500 or n_components == "mle" {lead}
Small problem or n_components == 'mle', just call full PCA

## PCA._fit#if:self._fit_svd_solver == "auto"/if:max(X.shape) <= 500 or n_components == "mle"/else {lead}
This is also the case of n_components in (0,1)

## PCA._fit#if:self._fit_svd_solver == "full" {lead}
Call different fits for either full or truncated SVD

## PCA._fit_full {doc}
Fit the model by computing full SVD on X.

## PCA.mean_ {lead}
Center data

## PCA._fit_full#assign:U, Vt {lead}
flip eigenvectors' sign to enforce deterministic output

## PCA._fit_full#assign:explained_variance_ {lead}
Get variance explained by singular values

## PCA._fit_full#assign:singular_values_ {trail}
Store the singular values.

## PCA._fit_full#if:n_components == "mle"~2 {lead}
Postprocess the number of components required

## PCA._fit_full#if:n_components == "mle"~2/elif:0 < n_components < 1.0/assign:ratio_cumsum {lead}
number of components for which the cumulated explained
variance percentage is superior to the desired threshold
side='right' ensures that number of features selected
their variance is always greater than n_components float
passed. More discussion in issue: #15669

## PCA._fit_full#if:n_components < min(n_features, n_samples) {lead}
Compute noise covariance using Probabilistic PCA model
The sigma2 maximum likelihood (cf. eq. 12.46)

## PCA._fit_truncated {doc}
Fit the model by computing truncated SVD (by ARPACK or randomized)
        on X.
        

## PCA._fit_truncated#assign:self.mean_ {lead}
Center data

## PCA._fit_truncated#if:svd_solver == "arpack"/assign:S {lead}
svds doesn't abide by scipy.linalg.svd/randomized_svd
conventions, so reverse its outputs.

## PCA._fit_truncated#if:svd_solver == "arpack"/assign:U, Vt {lead}
flip eigenvectors' sign to enforce deterministic output

## PCA._fit_truncated#if:svd_solver == "arpack"/elif:svd_solver == "randomized"/assign:U, S, Vt {lead}
sign flipping is done inside

## PCA._fit_truncated#assign:self.explained_variance_ {lead}
Get variance explained by singular values

## PCA._fit_truncated#assign:N {lead}
Workaround in-place variance calculation since at the time numpy
did not have a way to calculate variance in-place.

## PCA._fit_truncated#assign:self.singular_values_ {trail}
Store the singular values.

## PCA.score_samples {doc}
Return the log-likelihood of each sample.

        See. "Pattern Recognition and Machine Learning"
        by C. Bishop, 12.2.1 p. 574
        or http://www.miketipping.com/papers/met-mppca.pdf

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The data.

        Returns
        -------
        ll : ndarray of shape (n_samples,)
            Log-likelihood of each sample under the current model.
        

## PCA.score {doc}
Return the average log-likelihood of all samples.

        See. "Pattern Recognition and Machine Learning"
        by C. Bishop, 12.2.1 p. 574
        or http://www.miketipping.com/papers/met-mppca.pdf

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The data.

        y : Ignored
            Ignored.

        Returns
        -------
        ll : float
            Average log-likelihood of the samples under the current model.
        
