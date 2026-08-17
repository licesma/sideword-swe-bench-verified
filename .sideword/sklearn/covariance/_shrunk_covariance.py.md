---
style: numpy
---

## <module> {doc}

Covariance estimators using shrinkage.

Shrinkage corresponds to regularising `cov` using a convex combination:
shrunk_cov = (1-shrinkage)*cov + shrinkage*structured_estimate.



## <module>#import:warnings {lead~1}
Author: Alexandre Gramfort <alexandre.gramfort@inria.fr>
        Gael Varoquaux <gael.varoquaux@normalesup.org>
        Virgile Fritsch <virgile.fritsch@inria.fr>

License: BSD 3 clause

## <module>#import:warnings {lead~2}
avoid division truncation

## _ledoit_wolf {doc}
Estimate the shrunk Ledoit-Wolf covariance matrix.

## _ledoit_wolf#if:len(X.shape) == 2 and X.shape[1] == 1 {lead}
for only one feature, the result is the same whatever the shrinkage

## _ledoit_wolf#assign:shrinkage {lead}
get Ledoit-Wolf shrinkage

## _oas {doc}
Estimate covariance with the Oracle Approximating Shrinkage algorithm.

    The formulation is based on [1]_.
    [1] "Shrinkage algorithms for MMSE covariance estimation.",
        Chen, Y., Wiesel, A., Eldar, Y. C., & Hero, A. O.
        IEEE Transactions on Signal Processing, 58(10), 5016-5029, 2010.
        https://arxiv.org/pdf/0907.4698.pdf
    

## _oas#if:len(X.shape) == 2 and X.shape[1] == 1/if:not assume_centered {lead}
for only one feature, the result is the same whatever the shrinkage

## _oas#assign:alpha {lead~1}
The shrinkage is defined as:
shrinkage = min(
trace(S @ S.T) + trace(S)**2) / ((n + 1) (trace(S @ S.T) - trace(S)**2 / p), 1
)
where n and p are n_samples and n_features, respectively (cf. Eq. 23 in [1]).
The factor 2 / p is omitted since it does not impact the value of the estimator
for large p.

## _oas#assign:alpha {lead~2}
Instead of computing trace(S)**2, we can compute the average of the squared
elements of S that is equal to trace(S)**2 / p**2.
See the definition of the Frobenius norm:
https://en.wikipedia.org/wiki/Matrix_norm#Frobenius_norm

## _oas#assign:num {lead}
The factor 1 / p**2 will cancel out since it is in both the numerator and
denominator

## _oas#assign:shrunk_cov {lead}
The shrunk covariance is defined as:
(1 - shrinkage) * S + shrinkage * F (cf. Eq. 4 in [1])
where S is the empirical covariance and F is the shrinkage target defined as
F = trace(S) / n_features * np.identity(n_features) (cf. Eq. 3 in [1])

## shrunk_covariance#decorator:validate_params {lead}
\##############################################################################
Public API
ShrunkCovariance estimator

## shrunk_covariance {doc}
Calculate a covariance matrix shrunk on the diagonal.

    Read more in the :ref:`User Guide <shrunk_covariance>`.

    Parameters
    ----------
    emp_cov : array-like of shape (n_features, n_features)
        Covariance matrix to be shrunk.

    shrinkage : float, default=0.1
        Coefficient in the convex combination used for the computation
        of the shrunk estimate. Range is [0, 1].

    Returns
    -------
    shrunk_cov : ndarray of shape (n_features, n_features)
        Shrunk covariance.

    Notes
    -----
    The regularized (shrunk) covariance is given by::

        (1 - shrinkage) * cov + shrinkage * mu * np.identity(n_features)

    where `mu = trace(cov) / n_features`.
    

## ShrunkCovariance.fit {doc}
Fit the shrunk covariance model to X.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Training data, where `n_samples` is the number of samples
            and `n_features` is the number of features.

        y : Ignored
            Not used, present for API consistency by convention.

        Returns
        -------
        self : object
            Returns the instance itself.
        

## ShrunkCovariance.fit#if:self.assume_centered {lead}
Not calling the parent object to fit, to avoid a potential
matrix inversion when setting the precision

## ledoit_wolf_shrinkage {lead}
Ledoit-Wolf estimator

## ledoit_wolf_shrinkage {doc}
Estimate the shrunk Ledoit-Wolf covariance matrix.

    Read more in the :ref:`User Guide <shrunk_covariance>`.

    Parameters
    ----------
    X : array-like of shape (n_samples, n_features)
        Data from which to compute the Ledoit-Wolf shrunk covariance shrinkage.

    assume_centered : bool, default=False
        If True, data will not be centered before computation.
        Useful to work with data whose mean is significantly equal to
        zero but is not exactly zero.
        If False, data will be centered before computation.

    block_size : int, default=1000
        Size of blocks into which the covariance matrix will be split.

    Returns
    -------
    shrinkage : float
        Coefficient in the convex combination used for the computation
        of the shrunk estimate.

    Notes
    -----
    The regularized (shrunk) covariance is:

    (1 - shrinkage) * cov + shrinkage * mu * np.identity(n_features)

    where mu = trace(cov) / n_features
    

## ledoit_wolf_shrinkage#if:len(X.shape) == 2 and X.shape[1] == 1 {lead}
for only one feature, the result is the same whatever the shrinkage

## ledoit_wolf_shrinkage#if:not assume_centered {lead}
optionally center data

## ledoit_wolf_shrinkage#assign:n_splits {lead~1}
A non-blocked version of the computation is present in the tests
in tests/test_covariance.py

## ledoit_wolf_shrinkage#assign:n_splits {lead~2}
number of blocks to split the covariance matrix into

## ledoit_wolf_shrinkage#assign:beta_~1 {trail}
sum of the coefficients of <X2.T, X2>

## ledoit_wolf_shrinkage#assign:delta_~1 {trail}
sum of the *squared* coefficients of <X.T, X>

## ledoit_wolf_shrinkage#for:i in range(n_splits) {lead}
starting block computation

## ledoit_wolf_shrinkage#assign:beta~1 {lead}
use delta_ to compute beta

## ledoit_wolf_shrinkage#assign:delta~1 {lead}
delta is the sum of the squared coefficients of (<X.T,X> - mu*Id) / p

## ledoit_wolf_shrinkage#assign:beta~2 {lead}
get final beta as the min between beta and delta
We do this to prevent shrinking more than "1", which would invert
the value of covariances

## ledoit_wolf_shrinkage#assign:shrinkage {lead}
finally get shrinkage

## ledoit_wolf {doc}
Estimate the shrunk Ledoit-Wolf covariance matrix.

    Read more in the :ref:`User Guide <shrunk_covariance>`.

    Parameters
    ----------
    X : array-like of shape (n_samples, n_features)
        Data from which to compute the covariance estimate.

    assume_centered : bool, default=False
        If True, data will not be centered before computation.
        Useful to work with data whose mean is significantly equal to
        zero but is not exactly zero.
        If False, data will be centered before computation.

    block_size : int, default=1000
        Size of blocks into which the covariance matrix will be split.
        This is purely a memory optimization and does not affect results.

    Returns
    -------
    shrunk_cov : ndarray of shape (n_features, n_features)
        Shrunk covariance.

    shrinkage : float
        Coefficient in the convex combination used for the computation
        of the shrunk estimate.

    Notes
    -----
    The regularized (shrunk) covariance is:

    (1 - shrinkage) * cov + shrinkage * mu * np.identity(n_features)

    where mu = trace(cov) / n_features
    

## LedoitWolf.fit {doc}
Fit the Ledoit-Wolf shrunk covariance model to X.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Training data, where `n_samples` is the number of samples
            and `n_features` is the number of features.
        y : Ignored
            Not used, present for API consistency by convention.

        Returns
        -------
        self : object
            Returns the instance itself.
        

## LedoitWolf.fit#assign:X {lead}
Not calling the parent object to fit, to avoid computing the
covariance matrix (and potentially the precision)

## oas#decorator:validate_params {lead}
OAS estimator

## oas {doc}
Estimate covariance with the Oracle Approximating Shrinkage as proposed in [1]_.

    Read more in the :ref:`User Guide <shrunk_covariance>`.

    Parameters
    ----------
    X : array-like of shape (n_samples, n_features)
        Data from which to compute the covariance estimate.

    assume_centered : bool, default=False
      If True, data will not be centered before computation.
      Useful to work with data whose mean is significantly equal to
      zero but is not exactly zero.
      If False, data will be centered before computation.

    Returns
    -------
    shrunk_cov : array-like of shape (n_features, n_features)
        Shrunk covariance.

    shrinkage : float
        Coefficient in the convex combination used for the computation
        of the shrunk estimate.

    Notes
    -----
    The regularised covariance is:

    (1 - shrinkage) * cov + shrinkage * mu * np.identity(n_features),

    where mu = trace(cov) / n_features and shrinkage is given by the OAS formula
    (see [1]_).

    The shrinkage formulation implemented here differs from Eq. 23 in [1]_. In
    the original article, formula (23) states that 2/p (p being the number of
    features) is multiplied by Trace(cov*cov) in both the numerator and
    denominator, but this operation is omitted because for a large p, the value
    of 2/p is so small that it doesn't affect the value of the estimator.

    References
    ----------
    .. [1] :arxiv:`"Shrinkage algorithms for MMSE covariance estimation.",
           Chen, Y., Wiesel, A., Eldar, Y. C., & Hero, A. O.
           IEEE Transactions on Signal Processing, 58(10), 5016-5029, 2010.
           <0907.4698>`
    

## OAS.fit {doc}
Fit the Oracle Approximating Shrinkage covariance model to X.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Training data, where `n_samples` is the number of samples
            and `n_features` is the number of features.
        y : Ignored
            Not used, present for API consistency by convention.

        Returns
        -------
        self : object
            Returns the instance itself.
        

## OAS.fit#if:self.assume_centered {lead}
Not calling the parent object to fit, to avoid computing the
covariance matrix (and potentially the precision)
