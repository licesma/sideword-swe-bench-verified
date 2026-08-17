---
style: numpy
---

## <module> {lead}
Authors: Manoj Kumar mks542@nyu.edu
License: BSD 3 clause

## _huber_loss_and_gradient {doc}
Returns the Huber loss and the gradient.

    Parameters
    ----------
    w : ndarray, shape (n_features + 1,) or (n_features + 2,)
        Feature vector.
        w[:n_features] gives the coefficients
        w[-1] gives the scale factor and if the intercept is fit w[-2]
        gives the intercept factor.

    X : ndarray, shape (n_samples, n_features)
        Input data.

    y : ndarray, shape (n_samples,)
        Target vector.

    epsilon : float
        Robustness of the Huber estimator.

    alpha : float
        Regularization parameter.

    sample_weight : ndarray, shape (n_samples,), optional
        Weight assigned to each sample.

    Returns
    -------
    loss : float
        Huber loss.

    gradient : ndarray, shape (len(w))
        Returns the derivative of the Huber loss with respect to each
        coefficient, intercept and the scale as a vector.
    

## _huber_loss_and_gradient#assign:linear_loss {lead}
Calculate the values where |y - X'w -c / sigma| > epsilon
The values above this threshold are outliers.

## _huber_loss_and_gradient#assign:outliers {lead}
Calculate the linear loss due to the outliers.
This is equal to (2 * M * |y - X'w -c / sigma| - M**2) * sigma

## _huber_loss_and_gradient#assign:outliers_sw {lead}
n_sq_outliers includes the weight give to the outliers while
num_outliers is just the number of outliers.

## _huber_loss_and_gradient#assign:non_outliers {lead}
Calculate the quadratic loss due to the non-outliers.-
This is equal to |(y - X'w - c)**2 / sigma**2| * sigma

## _huber_loss_and_gradient#assign:X_non_outliers {lead}
Gradient due to the squared loss.

## _huber_loss_and_gradient#assign:signed_outliers {lead}
Gradient due to the linear loss.

## _huber_loss_and_gradient#assign:grad[:n_features]~3 {lead}
Gradient due to the penalty.

## _huber_loss_and_gradient#assign:grad[-1]~1 {lead}
Gradient due to sigma.

## _huber_loss_and_gradient#if:fit_intercept~4 {lead}
Gradient due to the intercept.

## HuberRegressor {doc}
Linear regression model that is robust to outliers.

    The Huber Regressor optimizes the squared loss for the samples where
    ``|(y - X'w) / sigma| < epsilon`` and the absolute loss for the samples
    where ``|(y - X'w) / sigma| > epsilon``, where w and sigma are parameters
    to be optimized. The parameter sigma makes sure that if y is scaled up
    or down by a certain factor, one does not need to rescale epsilon to
    achieve the same robustness. Note that this does not take into account
    the fact that the different features of X may be of different scales.

    This makes sure that the loss function is not heavily influenced by the
    outliers while not completely ignoring their effect.

    Read more in the :ref:`User Guide <huber_regression>`

    .. versionadded:: 0.18

    Parameters
    ----------
    epsilon : float, greater than 1.0, default 1.35
        The parameter epsilon controls the number of samples that should be
        classified as outliers. The smaller the epsilon, the more robust it is
        to outliers.

    max_iter : int, default 100
        Maximum number of iterations that scipy.optimize.fmin_l_bfgs_b
        should run for.

    alpha : float, default 0.0001
        Regularization parameter.

    warm_start : bool, default False
        This is useful if the stored attributes of a previously used model
        has to be reused. If set to False, then the coefficients will
        be rewritten for every call to fit.

    fit_intercept : bool, default True
        Whether or not to fit the intercept. This can be set to False
        if the data is already centered around the origin.

    tol : float, default 1e-5
        The iteration will stop when
        ``max{|proj g_i | i = 1, ..., n}`` <= ``tol``
        where pg_i is the i-th component of the projected gradient.

    Attributes
    ----------
    coef_ : array, shape (n_features,)
        Features got by optimizing the Huber loss.

    intercept_ : float
        Bias.

    scale_ : float
        The value by which ``|y - X'w - c|`` is scaled down.

    n_iter_ : int
        Number of iterations that fmin_l_bfgs_b has run for.
        Not available if SciPy version is 0.9 and below.

    outliers_ : array, shape (n_samples,)
        A boolean mask which is set to True where the samples are identified
        as outliers.

    References
    ----------
    .. [1] Peter J. Huber, Elvezio M. Ronchetti, Robust Statistics
           Concomitant scale estimates, pg 172
    .. [2] Art B. Owen (2006), A robust hybrid of lasso and ridge regression.
           http://statweb.stanford.edu/~owen/reports/hhu.pdf
    

## HuberRegressor.fit {doc}
Fit the model according to the given training data.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            Training vector, where n_samples in the number of samples and
            n_features is the number of features.

        y : array-like, shape (n_samples,)
            Target vector relative to X.

        sample_weight : array-like, shape (n_samples,)
            Weight given to each sample.

        Returns
        -------
        self : object
        

## HuberRegressor.fit#if:self.warm_start and hasattr(self, 'coef_')/else/assign:parameters[-1] {lead}
Make sure to initialize the scale parameter to a strictly
positive value:

## HuberRegressor.fit#assign:bounds {lead}
Sigma or the scale factor should be non-negative.
Setting it to be zero might cause undefined bounds hence we set it
to a value close to zero.

## HuberRegressor.fit#try {lead}
Type Error caused in old versions of SciPy because of no
maxiter argument ( <= 0.9).
