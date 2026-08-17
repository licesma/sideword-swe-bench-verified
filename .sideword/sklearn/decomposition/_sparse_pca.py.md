---
style: numpy
---

## <module> {doc}
Matrix factorization with Sparse PCA.

## <module> {lead}
Author: Vlad Niculae, Gael Varoquaux, Alexandre Gramfort
License: BSD 3 clause

## _BaseSparsePCA {doc}
Base class for SparsePCA and MiniBatchSparsePCA

## _BaseSparsePCA.fit {doc}
Fit the model from data in X.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Training vector, where `n_samples` is the number of samples
            and `n_features` is the number of features.

        y : Ignored
            Not used, present here for API consistency by convention.

        Returns
        -------
        self : object
            Returns the instance itself.
        

## _BaseSparsePCA.transform {doc}
Least Squares projection of the data onto the sparse components.

        To avoid instability issues in case the system is under-determined,
        regularization can be applied (Ridge regression) via the
        `ridge_alpha` parameter.

        Note that Sparse PCA components orthogonality is not enforced as in PCA
        hence one cannot use a simple linear projection.

        Parameters
        ----------
        X : ndarray of shape (n_samples, n_features)
            Test data to be transformed, must have the same number of
            features as the data used to train the model.

        Returns
        -------
        X_new : ndarray of shape (n_samples, n_components)
            Transformed data.
        

## _BaseSparsePCA.inverse_transform {doc}
Transform data from the latent space to the original space.

        This inversion is an approximation due to the loss of information
        induced by the forward decomposition.

        .. versionadded:: 1.2

        Parameters
        ----------
        X : ndarray of shape (n_samples, n_components)
            Data in the latent space.

        Returns
        -------
        X_original : ndarray of shape (n_samples, n_features)
            Reconstructed data in the original space.
        

## _BaseSparsePCA._n_features_out {doc}
Number of transformed output features.

## SparsePCA._fit {doc}
Specialized `fit` for SparsePCA.

## SparsePCA._fit#assign:code, dictionary {lead}
flip eigenvectors' sign to enforce deterministic output

## MiniBatchSparsePCA._fit {doc}
Specialized `fit` for MiniBatchSparsePCA.
