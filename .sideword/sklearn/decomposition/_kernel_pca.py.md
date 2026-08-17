---
style: numpy
---

## <module> {doc}
Kernel Principal Components Analysis.

## <module>#import:numpy {lead}
Author: Mathieu Blondel <mathieu@mblondel.org>
        Sylvain Marie <sylvain.marie@schneider-electric.com>
License: BSD 3 clause

## KernelPCA._fit_transform {doc}
Fit's using kernel K

## KernelPCA._fit_transform#assign:K {lead}
center kernel

## KernelPCA._fit_transform#if:self.n_components is None {lead}
adjust n_components according to user inputs

## KernelPCA._fit_transform#if:self.n_components is None/assign:n_components {trail}
use all dimensions

## KernelPCA._fit_transform#if:self.eigen_solver == "auto" {lead}
compute eigenvectors

## KernelPCA._fit_transform#if:eigen_solver == "dense"/assign:self.eigenvalues_, self.eigenvectors_ {lead}
Note: subset_by_index specifies the indices of smallest/largest to return

## KernelPCA.eigenvalues_ {lead}
make sure that the eigenvalues are ok and fix numerical issues

## KernelPCA._fit_transform#assign:self.eigenvectors_, _ {lead}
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
    then Phi(X)'u is an eigenvector of Phi(X)'Phi(X)

At this stage our self.eigenvectors_ (the v) have norm 1, we need to scale
them so that eigenvectors in kernel feature space (the u) have norm=1
instead

We COULD scale them here:
      self.eigenvectors_ = self.eigenvectors_ / np.sqrt(self.eigenvalues_)

But choose to perform that LATER when needed, in `fit()` and in
`transform()`.

## KernelPCA.fit {doc}
Fit the model from data in X.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training vector, where `n_samples` is the number of samples
            and `n_features` is the number of features.

        y : Ignored
            Not used, present for API consistency by convention.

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
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training vector, where `n_samples` is the number of samples
            and `n_features` is the number of features.

        y : Ignored
            Not used, present for API consistency by convention.

        **params : kwargs
            Parameters (keyword arguments) and values passed to
            the fit_transform instance.

        Returns
        -------
        X_new : ndarray of shape (n_samples, n_components)
            Returns the instance itself.
        

## KernelPCA.fit_transform#assign:X_transformed {lead}
no need to use the kernel to transform X, use shortcut expression

## KernelPCA.transform {doc}
Transform X.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training vector, where `n_samples` is the number of samples
            and `n_features` is the number of features.

        Returns
        -------
        X_new : ndarray of shape (n_samples, n_components)
            Returns the instance itself.
        

## KernelPCA.transform#assign:K {lead}
Compute centered gram matrix between X and training data X_fit_

## KernelPCA.transform#assign:non_zeros {lead}
scale eigenvectors (properly account for null-space for dot product)

## KernelPCA.transform#return {lead}
Project with a scalar product between K and the scaled eigenvectors

## KernelPCA.inverse_transform {doc}
Transform X back to original space.

        ``inverse_transform`` approximates the inverse transformation using
        a learned pre-image. The pre-image is learned by kernel ridge
        regression of the original data on their low-dimensional representation
        vectors.

        .. note:
            :meth:`~sklearn.decomposition.fit` internally uses a centered
            kernel. As the centered kernel no longer contains the information
            of the mean of kernel features, such information is not taken into
            account in reconstruction.

        .. note::
            When users want to compute inverse transformation for 'linear'
            kernel, it is recommended that they use
            :class:`~sklearn.decomposition.PCA` instead. Unlike
            :class:`~sklearn.decomposition.PCA`,
            :class:`~sklearn.decomposition.KernelPCA`'s ``inverse_transform``
            does not reconstruct the mean of data when 'linear' kernel is used
            due to the use of centered kernel.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_components)
            Training vector, where `n_samples` is the number of samples
            and `n_features` is the number of features.

        Returns
        -------
        X_new : ndarray of shape (n_samples, n_features)
            Returns the instance itself.

        References
        ----------
        `Bakır, Gökhan H., Jason Weston, and Bernhard Schölkopf.
        "Learning to find pre-images."
        Advances in neural information processing systems 16 (2004): 449-456.
        <https://papers.nips.cc/paper/2003/file/ac1ad983e08ad3304a97e147f522747e-Paper.pdf>`_
        

## KernelPCA._n_features_out {doc}
Number of transformed output features.
