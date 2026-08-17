---
style: numpy
---

## <module> {doc}
Principal Component Analysis Base Classes

## <module>#import:numpy {lead}
Author: Alexandre Gramfort <alexandre.gramfort@inria.fr>
        Olivier Grisel <olivier.grisel@ensta.org>
        Mathieu Blondel <mathieu@mblondel.org>
        Denis A. Engemann <denis-alexander.engemann@inria.fr>
        Kyle Kastner <kastnerkyle@gmail.com>

License: BSD 3 clause

## _BasePCA {doc}
Base class for PCA methods.

    Warning: This class should not be used directly.
    Use derived classes instead.
    

## _BasePCA.get_covariance {doc}
Compute data covariance with the generative model.

        ``cov = components_.T * S**2 * components_ + sigma2 * eye(n_features)``
        where S**2 contains the explained variances, and sigma2 contains the
        noise variances.

        Returns
        -------
        cov : array of shape=(n_features, n_features)
            Estimated covariance of data.
        

## _BasePCA.get_covariance#assign:cov.flat[:: len(cov) + 1] {trail}
modify diag inplace

## _BasePCA.get_precision {doc}
Compute data precision matrix with the generative model.

        Equals the inverse of the covariance but computed with
        the matrix inversion lemma for efficiency.

        Returns
        -------
        precision : array, shape=(n_features, n_features)
            Estimated precision of data.
        

## _BasePCA.get_precision#if:self.n_components_ == 0 {lead}
handle corner cases first

## _BasePCA.get_precision#assign:components_ {lead}
Get precision using matrix inversion lemma

## _BasePCA.fit {doc}
Placeholder for fit. Subclasses should implement this method!

        Fit the model with X.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Training data, where `n_samples` is the number of samples and
            `n_features` is the number of features.

        Returns
        -------
        self : object
            Returns the instance itself.
        

## _BasePCA.transform {doc}
Apply dimensionality reduction to X.

        X is projected on the first principal components previously extracted
        from a training set.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            New data, where `n_samples` is the number of samples
            and `n_features` is the number of features.

        Returns
        -------
        X_new : array-like of shape (n_samples, n_components)
            Projection of X in the first principal components, where `n_samples`
            is the number of samples and `n_components` is the number of the components.
        

## _BasePCA.inverse_transform {doc}
Transform data back to its original space.

        In other words, return an input `X_original` whose transform would be X.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_components)
            New data, where `n_samples` is the number of samples
            and `n_components` is the number of components.

        Returns
        -------
        X_original array-like of shape (n_samples, n_features)
            Original data, where `n_samples` is the number of samples
            and `n_features` is the number of features.

        Notes
        -----
        If whitening is enabled, inverse_transform will compute the
        exact inverse operation, which includes reversing whitening.
        

## _BasePCA._n_features_out {doc}
Number of transformed output features.
