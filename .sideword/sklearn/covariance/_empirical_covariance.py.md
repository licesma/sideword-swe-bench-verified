---
style: numpy
---

## <module> {doc}

Maximum likelihood covariance estimator.



## <module>#import:warnings {lead~1}
Author: Alexandre Gramfort <alexandre.gramfort@inria.fr>
        Gael Varoquaux <gael.varoquaux@normalesup.org>
        Virgile Fritsch <virgile.fritsch@inria.fr>

License: BSD 3 clause

## <module>#import:warnings {lead~2}
avoid division truncation

## log_likelihood {doc}
Compute the sample mean of the log_likelihood under a covariance model.

    Computes the empirical expected log-likelihood, allowing for universal
    comparison (beyond this software package), and accounts for normalization
    terms and scaling.

    Parameters
    ----------
    emp_cov : ndarray of shape (n_features, n_features)
        Maximum Likelihood Estimator of covariance.

    precision : ndarray of shape (n_features, n_features)
        The precision matrix of the covariance model to be tested.

    Returns
    -------
    log_likelihood_ : float
        Sample mean of the log-likelihood.
    

## EmpiricalCovariance._set_covariance {doc}
Saves the covariance and precision estimates

        Storage is done accordingly to `self.store_precision`.
        Precision stored only if invertible.

        Parameters
        ----------
        covariance : array-like of shape (n_features, n_features)
            Estimated covariance matrix to be stored, and from which precision
            is computed.
        

## EmpiricalCovariance.covariance_ {lead}
set covariance

## EmpiricalCovariance._set_covariance#if:self.store_precision {lead}
set precision

## EmpiricalCovariance.get_precision {doc}
Getter for the precision matrix.

        Returns
        -------
        precision_ : array-like of shape (n_features, n_features)
            The precision matrix associated to the current covariance object.
        

## EmpiricalCovariance.fit {doc}
Fit the maximum likelihood covariance estimator to X.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
          Training data, where `n_samples` is the number of samples and
          `n_features` is the number of features.

        y : Ignored
            Not used, present for API consistency by convention.

        Returns
        -------
        self : object
            Returns the instance itself.
        

## EmpiricalCovariance.score {doc}
Compute the log-likelihood of `X_test` under the estimated Gaussian model.

        The Gaussian model is defined by its mean and covariance matrix which are
        represented respectively by `self.location_` and `self.covariance_`.

        Parameters
        ----------
        X_test : array-like of shape (n_samples, n_features)
            Test data of which we compute the likelihood, where `n_samples` is
            the number of samples and `n_features` is the number of features.
            `X_test` is assumed to be drawn from the same distribution than
            the data used in fit (including centering).

        y : Ignored
            Not used, present for API consistency by convention.

        Returns
        -------
        res : float
            The log-likelihood of `X_test` with `self.location_` and `self.covariance_`
            as estimators of the Gaussian model mean and covariance matrix respectively.
        

## EmpiricalCovariance.score#assign:test_cov {lead}
compute empirical covariance of the test set

## EmpiricalCovariance.score#assign:res {lead}
compute log likelihood

## EmpiricalCovariance.error_norm {doc}
Compute the Mean Squared Error between two covariance estimators.

        Parameters
        ----------
        comp_cov : array-like of shape (n_features, n_features)
            The covariance to compare with.

        norm : {"frobenius", "spectral"}, default="frobenius"
            The type of norm used to compute the error. Available error types:
            - 'frobenius' (default): sqrt(tr(A^t.A))
            - 'spectral': sqrt(max(eigenvalues(A^t.A))
            where A is the error ``(comp_cov - self.covariance_)``.

        scaling : bool, default=True
            If True (default), the squared error norm is divided by n_features.
            If False, the squared error norm is not rescaled.

        squared : bool, default=True
            Whether to compute the squared error norm or the error norm.
            If True (default), the squared error norm is returned.
            If False, the error norm is returned.

        Returns
        -------
        result : float
            The Mean Squared Error (in the sense of the Frobenius norm) between
            `self` and `comp_cov` covariance estimators.
        

## EmpiricalCovariance.error_norm#assign:error {lead}
compute the error

## EmpiricalCovariance.error_norm#if:norm == "frobenius" {lead}
compute the error norm

## EmpiricalCovariance.error_norm#if:scaling {lead}
optionally scale the error norm

## EmpiricalCovariance.error_norm#if:squared {lead}
finally get either the squared norm or the norm

## EmpiricalCovariance.mahalanobis {doc}
Compute the squared Mahalanobis distances of given observations.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The observations, the Mahalanobis distances of the which we
            compute. Observations are assumed to be drawn from the same
            distribution than the data used in fit.

        Returns
        -------
        dist : ndarray of shape (n_samples,)
            Squared Mahalanobis distances of the observations.
        

## EmpiricalCovariance.mahalanobis#with:config_context(assume_finite=True)/assign:dist {lead}
compute mahalanobis distances
