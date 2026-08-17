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

## HuberRegressor.n_iter_ {lead}
In scipy <= 1.0.0, nit may exceed maxiter.
See https://github.com/scipy/scipy/issues/7854.
