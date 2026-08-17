---
style: numpy
---

## <module> {doc}
 Principal Component Analysis


## <module>#import:math {lead}
Author: Alexandre Gramfort <alexandre.gramfort@inria.fr>
        Olivier Grisel <olivier.grisel@ensta.org>
        Mathieu Blondel <mathieu@mblondel.org>
        Denis A. Engemann <denis-alexander.engemann@inria.fr>
        Michael Eickenberg <michael.eickenberg@inria.fr>
        Giorgio Patrini <giorgio.patrini@anu.edu.au>

License: BSD 3 clause

## _assess_dimension_ {doc}
Compute the likelihood of a rank ``rank`` dataset

    The dataset is assumed to be embedded in gaussian noise of shape(n,
    dimf) having spectrum ``spectrum``.

    Parameters
    ----------
    spectrum : array of shape (n)
        Data spectrum.
    rank : int
        Tested rank value.
    n_samples : int
        Number of samples.
    n_features : int
        Number of features.

    Returns
    -------
    ll : float,
        The log-likelihood

    Notes
    -----
    This implements the method of `Thomas P. Minka:
    Automatic Choice of Dimensionality for PCA. NIPS 2000: 598-604`
    

## _infer_dimension_ {doc}
Infers the dimension of a dataset of shape (n_samples, n_features)

    The dataset is described by its spectrum `spectrum`.
    

## PCA.fit {doc}
Fit the model with X.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            Training data, where n_samples in the number of samples
            and n_features is the number of features.

        y : Ignored

        Returns
        -------
        self : object
            Returns the instance itself.
        

## PCA.fit_transform {doc}
Fit the model with X and apply the dimensionality reduction on X.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            Training data, where n_samples is the number of samples
            and n_features is the number of features.

        y : Ignored

        Returns
        -------
        X_new : array-like, shape (n_samples, n_components)

        

## PCA.fit_transform#if:self.whiten/assign:U {lead}
X_new = X * V / S * sqrt(n_samples) = U * sqrt(n_samples)

## PCA.fit_transform#if:self.whiten/else/assign:U {lead}
X_new = X * V = U * S * V^T * V = U * S

## PCA._fit {doc}
Dispatch to the right submethod depending on the chosen solver.

## PCA._fit#if:issparse(X) {lead}
Raise an error for sparse input.
This is more informative than the generic one raised by check_array.

## PCA._fit#if:self.n_components is None {lead}
Handle n_components==None

## PCA._fit#assign:svd_solver {lead}
Handle svd_solver

## PCA._fit#if:svd_solver == 'auto'/if:max(X.shape) <= 500 or n_components == 'mle' {lead}
Small problem or n_components == 'mle', just call full PCA

## PCA._fit#if:svd_solver == 'auto'/if:max(X.shape) <= 500 or n_components == 'mle'/else {lead}
This is also the case of n_components in (0,1)

## PCA._fit#if:svd_solver == 'full' {lead}
Call different fits for either full or truncated SVD

## PCA._fit_full {doc}
Fit the model by computing full SVD on X

## PCA.mean_ {lead}
Center data

## PCA._fit_full#assign:U, V {lead}
flip eigenvectors' sign to enforce deterministic output

## PCA._fit_full#assign:explained_variance_ {lead}
Get variance explained by singular values

## PCA._fit_full#assign:singular_values_ {trail}
Store the singular values.

## PCA._fit_full#if:n_components == 'mle'~2 {lead}
Postprocess the number of components required

## PCA._fit_full#if:n_components == 'mle'~2/elif:0 < n_components < 1.0/assign:ratio_cumsum {lead}
number of components for which the cumulated explained
variance percentage is superior to the desired threshold

## PCA._fit_full#if:n_components < min(n_features, n_samples) {lead}
Compute noise covariance using Probabilistic PCA model
The sigma2 maximum likelihood (cf. eq. 12.46)

## PCA._fit_truncated {doc}
Fit the model by computing truncated SVD (by ARPACK or randomized)
        on X
        

## PCA._fit_truncated#assign:self.mean_ {lead}
Center data

## PCA._fit_truncated#if:svd_solver == 'arpack'/assign:v0 {lead}
random init solution, as ARPACK does it internally

## PCA._fit_truncated#if:svd_solver == 'arpack'/assign:S {lead}
svds doesn't abide by scipy.linalg.svd/randomized_svd
conventions, so reverse its outputs.

## PCA._fit_truncated#if:svd_solver == 'arpack'/assign:U, V {lead}
flip eigenvectors' sign to enforce deterministic output

## PCA._fit_truncated#if:svd_solver == 'arpack'/elif:svd_solver == 'randomized'/assign:U, S, V {lead}
sign flipping is done inside

## PCA._fit_truncated#assign:self.explained_variance_ {lead}
Get variance explained by singular values

## PCA._fit_truncated#assign:self.singular_values_ {trail}
Store the singular values.

## PCA.score_samples {doc}
Return the log-likelihood of each sample.

        See. "Pattern Recognition and Machine Learning"
        by C. Bishop, 12.2.1 p. 574
        or http://www.miketipping.com/papers/met-mppca.pdf

        Parameters
        ----------
        X : array, shape(n_samples, n_features)
            The data.

        Returns
        -------
        ll : array, shape (n_samples,)
            Log-likelihood of each sample under the current model
        

## PCA.score {doc}
Return the average log-likelihood of all samples.

        See. "Pattern Recognition and Machine Learning"
        by C. Bishop, 12.2.1 p. 574
        or http://www.miketipping.com/papers/met-mppca.pdf

        Parameters
        ----------
        X : array, shape(n_samples, n_features)
            The data.

        y : Ignored

        Returns
        -------
        ll : float
            Average log-likelihood of the samples under the current model
        

## RandomizedPCA.fit {doc}
Fit the model with X by extracting the first principal components.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            Training data, where n_samples in the number of samples
            and n_features is the number of features.

        y : Ignored

        Returns
        -------
        self : object
            Returns the instance itself.
        

## RandomizedPCA._fit {doc}
Fit the model to the data X.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            Training vector, where n_samples in the number of samples and
            n_features is the number of features.

        Returns
        -------
        X : ndarray, shape (n_samples, n_features)
            The input data, copied, centered and whitened when requested.
        

## RandomizedPCA.mean_ {lead}
Center data

## RandomizedPCA.singular_values_ {trail}
Store the singular values.

## RandomizedPCA.transform {doc}
Apply dimensionality reduction on X.

        X is projected on the first principal components previous extracted
        from a training set.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            New data, where n_samples in the number of samples
            and n_features is the number of features.

        Returns
        -------
        X_new : array-like, shape (n_samples, n_components)

        

## RandomizedPCA.fit_transform {doc}
Fit the model with X and apply the dimensionality reduction on X.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            New data, where n_samples in the number of samples
            and n_features is the number of features.

        y : Ignored

        Returns
        -------
        X_new : array-like, shape (n_samples, n_components)

        

## RandomizedPCA.inverse_transform {doc}
Transform data back to its original space.

        Returns an array X_original whose transform would be X.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_components)
            New data, where n_samples in the number of samples
            and n_components is the number of components.

        Returns
        -------
        X_original array-like, shape (n_samples, n_features)

        Notes
        -----
        If whitening is enabled, inverse_transform does not compute the
        exact inverse operation of transform.
        
