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

## KernelPCA._fit_transform#assign:self.alphas_, _ {lead}
flip eigenvectors' sign to enforce deterministic output

## KernelPCA._fit_transform#assign:indices {lead}
sort eigenvectors in descending order

## KernelPCA._fit_transform#if:self.remove_zero_eig or self.n_components is None {lead}
remove eigenvectors with a zero eigenvalue (null space) if required

## KernelPCA._fit_transform#return {lead}
Maintenance note on Eigenvectors normalization
----------------------------------------------
there is a link between
the eigenvectors of K=Phi(X)'Phi(X) and the ones of Phi(X)Phi(X)'
if v is an eigenvector of K
    then Phi(X)v  is an eigenvector of Phi(X)Phi(X)'
if u is an eigenvector of Phi(X)Phi(X)'
    then Phi(X)'u is an eigenvector of Phi(X)Phi(X)'

At this stage our self.alphas_ (the v) have norm 1, we need to scale
them so that eigenvectors in kernel feature space (the u) have norm=1
instead

We COULD scale them here:
      self.alphas_ = self.alphas_ / np.sqrt(self.lambdas_)

But choose to perform that LATER when needed, in `fit()` and in
`transform()`.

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
        

## KernelPCA.fit#if:self.fit_inverse_transform/assign:X_transformed {lead}
no need to use the kernel to transform X, use shortcut expression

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
        

## KernelPCA.fit_transform#assign:X_transformed {lead}
no need to use the kernel to transform X, use shortcut expression

## KernelPCA.transform {doc}
Transform X.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)

        Returns
        -------
        X_new : array-like, shape (n_samples, n_components)
        

## KernelPCA.transform#assign:K {lead}
Compute centered gram matrix between X and training data X_fit_

## KernelPCA.transform#assign:non_zeros {lead}
scale eigenvectors (properly account for null-space for dot product)

## KernelPCA.transform#return {lead}
Project with a scalar product between K and the scaled eigenvectors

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
        
