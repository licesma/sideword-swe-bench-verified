---
style: numpy
---

## <module> {doc}

A Theil-Sen Estimator for Multiple Linear Regression Model


## <module> {lead}
Author: Florian Wilhelm <florian.wilhelm@gmail.com>

License: BSD 3 clause

## _modified_weiszfeld_step {doc}
Modified Weiszfeld step.

    This function defines one iteration step in order to approximate the
    spatial median (L1 median). It is a form of an iteratively re-weighted
    least squares method.

    Parameters
    ----------
    X : array-like of shape (n_samples, n_features)
        Training vector, where `n_samples` is the number of samples and
        `n_features` is the number of features.

    x_old : ndarray of shape = (n_features,)
        Current start vector.

    Returns
    -------
    x_new : ndarray of shape (n_features,)
        New iteration step.

    References
    ----------
    - On Computation of Spatial Median for Robust Data Mining, 2005
      T. Kärkkäinen and S. Äyrämö
      http://users.jyu.fi/~samiayr/pdf/ayramo_eurogen05.pdf
    

## _modified_weiszfeld_step#assign:is_x_old_in_X {lead}
x_old equals one of our samples

## _modified_weiszfeld_step#if:quotient_norm > _EPSILON {trail}
to avoid division by zero

## _spatial_median {doc}
Spatial median (L1 median).

    The spatial median is member of a class of so-called M-estimators which
    are defined by an optimization problem. Given a number of p points in an
    n-dimensional space, the point x minimizing the sum of all distances to the
    p other points is called spatial median.

    Parameters
    ----------
    X : array-like of shape (n_samples, n_features)
        Training vector, where `n_samples` is the number of samples and
        `n_features` is the number of features.

    max_iter : int, default=300
        Maximum number of iterations.

    tol : float, default=1.e-3
        Stop the algorithm if spatial_median has converged.

    Returns
    -------
    spatial_median : ndarray of shape = (n_features,)
        Spatial median.

    n_iter : int
        Number of iterations needed.

    References
    ----------
    - On Computation of Spatial Median for Robust Data Mining, 2005
      T. Kärkkäinen and S. Äyrämö
      http://users.jyu.fi/~samiayr/pdf/ayramo_eurogen05.pdf
    

## _spatial_median#assign:tol {trail}
We are computing the tol on the squared norm

## _breakdown_point {doc}
Approximation of the breakdown point.

    Parameters
    ----------
    n_samples : int
        Number of samples.

    n_subsamples : int
        Number of subsamples to consider.

    Returns
    -------
    breakdown_point : float
        Approximation of breakdown point.
    

## _lstsq {doc}
Least Squares Estimator for TheilSenRegressor class.

    This function calculates the least squares method on a subset of rows of X
    and y defined by the indices array. Optionally, an intercept column is
    added if intercept is set to true.

    Parameters
    ----------
    X : array-like of shape (n_samples, n_features)
        Design matrix, where `n_samples` is the number of samples and
        `n_features` is the number of features.

    y : ndarray of shape (n_samples,)
        Target vector, where `n_samples` is the number of samples.

    indices : ndarray of shape (n_subpopulation, n_subsamples)
        Indices of all subsamples with respect to the chosen subpopulation.

    fit_intercept : bool
        Fit intercept or not.

    Returns
    -------
    weights : ndarray of shape (n_subpopulation, n_features + intercept)
        Solution matrix of n_subpopulation solved least square problems.
    

## _lstsq#assign:y_subpopulation {lead}
gelss need to pad y_subpopulation to be of the max dim of X_subpopulation

## TheilSenRegressor._parameter_constraints#key:max_subpopulation {lead}
target_type should be Integral but can accept Real for backward compatibility

## TheilSenRegressor._check_subparams#if:n_subsamples is not None/if:n_samples >= n_features/else {trail}
if n_samples < n_features

## TheilSenRegressor.fit {doc}
Fit linear model.

        Parameters
        ----------
        X : ndarray of shape (n_samples, n_features)
            Training data.
        y : ndarray of shape (n_samples,)
            Target values.

        Returns
        -------
        self : returns an instance of self.
            Fitted `TheilSenRegressor` estimator.
        

## TheilSenRegressor.fit#if:np.rint(binom(n_samples, n_subsamples)) <= self.max_subpopulation {lead}
Determine indices of subpopulation
