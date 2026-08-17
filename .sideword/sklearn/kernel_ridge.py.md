---
style: numpy
---

## <module> {doc}
Module :mod:`sklearn.kernel_ridge` implements kernel ridge regression.

## <module>#import:numbers {lead}
Authors: Mathieu Blondel <mathieu@mblondel.org>
         Jan Hendrik Metzen <jhm@informatik.uni-bremen.de>
License: BSD 3 clause

## KernelRidge.fit {doc}
Fit Kernel Ridge regression model.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training data. If kernel == "precomputed" this is instead
            a precomputed kernel matrix, of shape (n_samples, n_samples).

        y : array-like of shape (n_samples,) or (n_samples, n_targets)
            Target values.

        sample_weight : float or array-like of shape (n_samples,), default=None
            Individual weights for each sample, ignored if None is passed.

        Returns
        -------
        self : object
            Returns the instance itself.
        

## KernelRidge.fit#assign:X, y {lead}
Convert data

## KernelRidge.predict {doc}
Predict using the kernel ridge model.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Samples. If kernel == "precomputed" this is instead a
            precomputed kernel matrix, shape = [n_samples,
            n_samples_fitted], where n_samples_fitted is the number of
            samples used in the fitting for this estimator.

        Returns
        -------
        C : ndarray of shape (n_samples,) or (n_samples, n_targets)
            Returns predicted values.
        
