---
style: numpy
---

## <module> {doc}
Kernel Principal Components Analysis

## <module>#import:numpy {lead}
Author: Mathieu Blondel <mathieu@mblondel.org>
License: BSD 3 clause

## KernelPCA._fit_transform {doc}
 Fit's using kernel K

## KernelPCA._fit_transform#assign:K {lead}
center kernel

## KernelPCA._fit_transform#if:self.eigen_solver == 'auto' {lead}
compute eigenvectors

## KernelPCA._fit_transform#if:eigen_solver == 'dense'/elif:eigen_solver == 'arpack'/assign:v0 {lead}
initialize with [-1,1] as in ARPACK

## KernelPCA._fit_transform#assign:indices {lead}
sort eigenvectors in descending order

## KernelPCA._fit_transform#if:self.remove_zero_eig or self.n_components is None {lead}
remove eigenvectors with a zero eigenvalue

## KernelPCA.fit {doc}
Fit the model from data in X.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            Training vector, where n_samples in the number of samples
            and n_features is the number of features.

        Returns
        -------
        self : object
            Returns the instance itself.
        

## KernelPCA.fit_transform {doc}
Fit the model from data in X and transform X.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            Training vector, where n_samples in the number of samples
            and n_features is the number of features.

        Returns
        -------
        X_new : array-like, shape (n_samples, n_components)
        

## KernelPCA.transform {doc}
Transform X.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)

        Returns
        -------
        X_new : array-like, shape (n_samples, n_components)
        

## KernelPCA.inverse_transform {doc}
Transform X back to original space.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_components)

        Returns
        -------
        X_new : array-like, shape (n_samples, n_features)

        References
        ----------
        "Learning to Find Pre-Images", G BakIr et al, 2004.
        
