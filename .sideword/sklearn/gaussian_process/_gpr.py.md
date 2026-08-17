---
style: numpy
---

## <module> {doc}
Gaussian processes regression.

## <module>#import:warnings {lead}
Authors: Jan Hendrik Metzen <jhm@informatik.uni-bremen.de>
Modified by: Pete Green <p.l.green@liverpool.ac.uk>
License: BSD 3 clause

## GaussianProcessRegressor.fit {doc}
Fit Gaussian process regression model.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features) or list of object
            Feature vectors or other representations of training data.

        y : array-like of shape (n_samples,) or (n_samples, n_targets)
            Target values.

        Returns
        -------
        self : object
            GaussianProcessRegressor class instance.
        

## GaussianProcessRegressor.fit#if:self.kernel is None {trail}
Use an RBF kernel as default

## GaussianProcessRegressor.fit#if:self.normalize_y {lead}
Normalize target value

## GaussianProcessRegressor.fit#if:self.normalize_y/assign:y {lead}
Remove mean and make unit variance

## GaussianProcessRegressor.fit.obj_func {lead}
Choose hyperparameters based on maximizing the log-marginal
likelihood (potentially starting from several initial values)

## GaussianProcessRegressor.fit#if:self.optimizer is not None and self.kernel_.n_dims > 0/assign:optima {lead}
First optimize starting from theta specified in kernel

## GaussianProcessRegressor.fit#if:self.optimizer is not None and self.kernel_.n_dims > 0/if:self.n_restarts_optimizer > 0 {lead}
Additional runs are performed from log-uniform chosen initial
theta

## GaussianProcessRegressor.fit#if:self.optimizer is not None and self.kernel_.n_dims > 0/assign:lml_values {lead}
Select result from run with minimal (negative) log-marginal
likelihood

## GaussianProcessRegressor.fit#assign:K {lead}
Precompute quantities required for predictions which are independent
of actual query points
Alg. 2.1, page 19, line 2 -> L = cholesky(K + sigma^2 I)

## GaussianProcessRegressor.alpha_ {lead}
Alg 2.1, page 19, line 3 -> alpha = L^T \ (L \ y)

## GaussianProcessRegressor.predict {doc}
Predict using the Gaussian process regression model.

        We can also predict based on an unfitted model by using the GP prior.
        In addition to the mean of the predictive distribution, optionally also
        returns its standard deviation (`return_std=True`) or covariance
        (`return_cov=True`). Note that at most one of the two can be requested.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features) or list of object
            Query points where the GP is evaluated.

        return_std : bool, default=False
            If True, the standard-deviation of the predictive distribution at
            the query points is returned along with the mean.

        return_cov : bool, default=False
            If True, the covariance of the joint predictive distribution at
            the query points is returned along with the mean.

        Returns
        -------
        y_mean : ndarray of shape (n_samples,) or (n_samples, n_targets)
            Mean of predictive distribution a query points.

        y_std : ndarray of shape (n_samples,) or (n_samples, n_targets), optional
            Standard deviation of predictive distribution at query points.
            Only returned when `return_std` is True.

        y_cov : ndarray of shape (n_samples, n_samples) or \
                (n_samples, n_samples, n_targets), optional
            Covariance of joint predictive distribution a query points.
            Only returned when `return_cov` is True.
        

## GaussianProcessRegressor.predict#if:not hasattr(self, "X_train_") {trail}
Unfitted;predict based on GP prior

## GaussianProcessRegressor.predict#if:not hasattr(self, "X_train_")/else {trail}
Predict based on GP posterior

## GaussianProcessRegressor.predict#if:not hasattr(self, "X_train_")/else/assign:K_trans {lead}
Alg 2.1, page 19, line 4 -> f*_bar = K(X_test, X_train) . alpha

## GaussianProcessRegressor.predict#if:not hasattr(self, "X_train_")/else/assign:y_mean~2 {lead}
undo normalisation

## GaussianProcessRegressor.predict#if:not hasattr(self, "X_train_")/else/if:y_mean.ndim > 1 and y_mean.shape[1] == 1 {lead}
if y_mean has shape (n_samples, 1), reshape to (n_samples,)

## GaussianProcessRegressor.predict#if:not hasattr(self, "X_train_")/else/assign:V {lead}
Alg 2.1, page 19, line 5 -> v = L \ K(X_test, X_train)^T

## GaussianProcessRegressor.predict#if:not hasattr(self, "X_train_")/else/if:return_cov/assign:y_cov~1 {lead}
Alg 2.1, page 19, line 6 -> K(X_test, X_test) - v^T. v

## GaussianProcessRegressor.predict#if:not hasattr(self, "X_train_")/else/if:return_cov/assign:y_cov~2 {lead}
undo normalisation

## GaussianProcessRegressor.predict#if:not hasattr(self, "X_train_")/else/if:return_cov/if:y_cov.shape[2] == 1 {lead}
if y_cov has shape (n_samples, n_samples, 1), reshape to
(n_samples, n_samples)

## GaussianProcessRegressor.predict#if:not hasattr(self, "X_train_")/else/if:return_cov/elif:return_std/assign:y_var~1 {lead}
Compute variance of predictive distribution
Use einsum to avoid explicitly forming the large matrix
V^T @ V just to extract its diagonal afterward.

## GaussianProcessRegressor.predict#if:not hasattr(self, "X_train_")/else/if:return_cov/elif:return_std/assign:y_var_negative {lead}
Check if any of the variances is negative because of
numerical issues. If yes: set the variance to 0.

## GaussianProcessRegressor.predict#if:not hasattr(self, "X_train_")/else/if:return_cov/elif:return_std/assign:y_var~3 {lead}
undo normalisation

## GaussianProcessRegressor.predict#if:not hasattr(self, "X_train_")/else/if:return_cov/elif:return_std/if:y_var.shape[1] == 1 {lead}
if y_var has shape (n_samples, 1), reshape to (n_samples,)

## GaussianProcessRegressor.sample_y {doc}
Draw samples from Gaussian process and evaluate at X.

        Parameters
        ----------
        X : array-like of shape (n_samples_X, n_features) or list of object
            Query points where the GP is evaluated.

        n_samples : int, default=1
            Number of samples drawn from the Gaussian process per query point.

        random_state : int, RandomState instance or None, default=0
            Determines random number generation to randomly draw samples.
            Pass an int for reproducible results across multiple function
            calls.
            See :term:`Glossary <random_state>`.

        Returns
        -------
        y_samples : ndarray of shape (n_samples_X, n_samples), or \
            (n_samples_X, n_targets, n_samples)
            Values of n_samples samples drawn from Gaussian process and
            evaluated at query points.
        

## GaussianProcessRegressor.log_marginal_likelihood {doc}
Return log-marginal likelihood of theta for training data.

        Parameters
        ----------
        theta : array-like of shape (n_kernel_params,) default=None
            Kernel hyperparameters for which the log-marginal likelihood is
            evaluated. If None, the precomputed log_marginal_likelihood
            of ``self.kernel_.theta`` is returned.

        eval_gradient : bool, default=False
            If True, the gradient of the log-marginal likelihood with respect
            to the kernel hyperparameters at position theta is returned
            additionally. If True, theta must not be None.

        clone_kernel : bool, default=True
            If True, the kernel attribute is copied. If False, the kernel
            attribute is modified, but may result in a performance improvement.

        Returns
        -------
        log_likelihood : float
            Log-marginal likelihood of theta for training data.

        log_likelihood_gradient : ndarray of shape (n_kernel_params,), optional
            Gradient of the log-marginal likelihood with respect to the kernel
            hyperparameters at position theta.
            Only returned when eval_gradient is True.
        

## GaussianProcessRegressor.log_marginal_likelihood#assign:K[np.diag_indices_from(K)] {lead}
Alg. 2.1, page 19, line 2 -> L = cholesky(K + sigma^2 I)

## GaussianProcessRegressor.log_marginal_likelihood#assign:y_train {lead}
Support multi-dimensional output of self.y_train_

## GaussianProcessRegressor.log_marginal_likelihood#assign:alpha {lead}
Alg 2.1, page 19, line 3 -> alpha = L^T \ (L \ y)

## GaussianProcessRegressor.log_marginal_likelihood#assign:log_likelihood_dims~1 {lead}
Alg 2.1, page 19, line 7
-0.5 . y^T . alpha - sum(log(diag(L))) - n_samples / 2 log(2*pi)
y is originally thought to be a (1, n_samples) row vector. However,
in multioutputs, y is of shape (n_samples, 2) and we need to compute
y^T . alpha for each output, independently using einsum. Thus, it
is equivalent to:
for output_idx in range(n_outputs):
    log_likelihood_dims[output_idx] = (
        y_train[:, [output_idx]] @ alpha[:, [output_idx]]
    )

## GaussianProcessRegressor.log_marginal_likelihood#assign:log_likelihood {lead}
the log likehood is sum-up across the outputs

## GaussianProcessRegressor.log_marginal_likelihood#if:eval_gradient~2/assign:inner_term~1 {lead}
Eq. 5.9, p. 114, and footnote 5 in p. 114
0.5 * trace((alpha . alpha^T - K^-1) . K_gradient)
alpha is supposed to be a vector of (n_samples,) elements. With
multioutputs, alpha is a matrix of size (n_samples, n_outputs).
Therefore, we want to construct a matrix of
(n_samples, n_samples, n_outputs) equivalent to
for output_idx in range(n_outputs):
    output_alpha = alpha[:, [output_idx]]
    inner_term[..., output_idx] = output_alpha @ output_alpha.T

## GaussianProcessRegressor.log_marginal_likelihood#if:eval_gradient~2/assign:K_inv {lead}
compute K^-1 of shape (n_samples, n_samples)

## GaussianProcessRegressor.log_marginal_likelihood#if:eval_gradient~2/assign:inner_term~2 {lead}
create a new axis to use broadcasting between inner_term and
K_inv

## GaussianProcessRegressor.log_marginal_likelihood#if:eval_gradient~2/assign:log_likelihood_gradient_dims {lead}
Since we are interested about the trace of
inner_term @ K_gradient, we don't explicitly compute the
matrix-by-matrix operation and instead use an einsum. Therefore
it is equivalent to:
for param_idx in range(n_kernel_params):
    for output_idx in range(n_output):
        log_likehood_gradient_dims[param_idx, output_idx] = (
            inner_term[..., output_idx] @
            K_gradient[..., param_idx]
        )

## GaussianProcessRegressor.log_marginal_likelihood#if:eval_gradient~2/assign:log_likelihood_gradient {lead}
the log likehood gradient is the sum-up across the outputs
