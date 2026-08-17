---
style: numpy
---

## <module> {doc}
Truncated SVD for sparse matrices, aka latent semantic analysis (LSA).


## <module>#import:numbers {lead}
Author: Lars Buitinck
        Olivier Grisel <olivier.grisel@ensta.org>
        Michael Becker <mike@beckerfuffle.com>
License: 3-clause BSD.

## TruncatedSVD.fit {doc}
Fit model on training data X.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training data.

        y : Ignored
            Not used, present here for API consistency by convention.

        Returns
        -------
        self : object
            Returns the transformer object.
        

## TruncatedSVD.fit#call:self.fit_transform {lead}
param validation is done in fit_transform

## TruncatedSVD.fit_transform {doc}
Fit model to X and perform dimensionality reduction on X.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training data.

        y : Ignored
            Not used, present here for API consistency by convention.

        Returns
        -------
        X_new : ndarray of shape (n_samples, n_components)
            Reduced version of X. This will always be a dense array.
        

## TruncatedSVD.fit_transform#if:self.algorithm == "arpack"/assign:Sigma {lead}
svds doesn't abide by scipy.linalg.svd/randomized_svd
conventions, so reverse its outputs.

## TruncatedSVD.fit_transform#if:self.algorithm == "randomized" or ( self.algorithm == "arpack" and self.tol > 0 ) {lead}
As a result of the SVD approximation error on X ~ U @ Sigma @ V.T,
X @ V is not the same as U @ Sigma

## TruncatedSVD.fit_transform#assign:self.explained_variance_ {lead}
Calculate explained variance & explained variance ratio

## TruncatedSVD.singular_values_ {trail}
Store the singular values.

## TruncatedSVD.transform {doc}
Perform dimensionality reduction on X.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            New data.

        Returns
        -------
        X_new : ndarray of shape (n_samples, n_components)
            Reduced version of X. This will always be a dense array.
        

## TruncatedSVD.inverse_transform {doc}
Transform X back to its original space.

        Returns an array X_original whose transform would be X.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_components)
            New data.

        Returns
        -------
        X_original : ndarray of shape (n_samples, n_features)
            Note that this is always a dense array.
        

## TruncatedSVD._n_features_out {doc}
Number of transformed output features.
