---
style: numpy
---

## <module> {doc}
Truncated SVD for sparse matrices, aka latent semantic analysis (LSA).


## <module>#import:numpy {lead}
Author: Lars Buitinck
        Olivier Grisel <olivier.grisel@ensta.org>
        Michael Becker <mike@beckerfuffle.com>
License: 3-clause BSD.

## TruncatedSVD.fit {doc}
Fit LSI model on training data X.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            Training data.

        y : Ignored

        Returns
        -------
        self : object
            Returns the transformer object.
        

## TruncatedSVD.fit_transform {doc}
Fit LSI model to X and perform dimensionality reduction on X.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            Training data.

        y : Ignored

        Returns
        -------
        X_new : array, shape (n_samples, n_components)
            Reduced version of X. This will always be a dense array.
        

## TruncatedSVD.fit_transform#if:self.algorithm == "arpack"/assign:Sigma {lead}
svds doesn't abide by scipy.linalg.svd/randomized_svd
conventions, so reverse its outputs.

## TruncatedSVD.fit_transform#assign:X_transformed {lead}
Calculate explained variance & explained variance ratio

## TruncatedSVD.singular_values_ {trail}
Store the singular values.

## TruncatedSVD.transform {doc}
Perform dimensionality reduction on X.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            New data.

        Returns
        -------
        X_new : array, shape (n_samples, n_components)
            Reduced version of X. This will always be a dense array.
        

## TruncatedSVD.inverse_transform {doc}
Transform X back to its original space.

        Returns an array X_original whose transform would be X.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_components)
            New data.

        Returns
        -------
        X_original : array, shape (n_samples, n_features)
            Note that this is always a dense array.
        
