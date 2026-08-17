---
style: numpy
---

## <module> {doc}
Gaussian processes regression. 

## <module>#import:warnings {lead}
Authors: Jan Hendrik Metzen <jhm@informatik.uni-bremen.de>

License: BSD 3 clause

## GaussianProcessRegressor.fit {doc}
Fit Gaussian process regression model.

        Parameters
        ----------
        X : array-like, shape = (n_samples, n_features)
            Training data

        y : array-like, shape = (n_samples, [n_output_dims])
            Target values

        Returns
        -------
        self : returns an instance of self.
        

## GaussianProcessRegressor.fit#if:self.kernel is None {trail}
Use an RBF kernel as default

## GaussianProcessRegressor.fit#if:self.normalize_y {lead}
Normalize target value

## GaussianProcessRegressor.fit#if:self.normalize_y/assign:y {lead}
demean y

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

## GaussianProcessRegressor.L_#arg:K {trail}
Line 2

## GaussianProcessRegressor._K_inv {lead}
self.L_ changed, self._K_inv needs to be recomputed

## GaussianProcessRegressor.alpha_#arg:(self.L_, True)/item:self.L_ {trail}
Line 3

## GaussianProcessRegressor.predict {doc}
Predict using the Gaussian process regression model

        We can also predict based on an unfitted model by using the GP prior.
        In addition to the mean of the predictive distribution, also its
        standard deviation (return_std=True) or covariance (return_cov=True).
        Note that at most one of the two can be requested.

        Parameters
        ----------
        X : array-like, shape = (n_samples, n_features)
            Query points where the GP is evaluated

        return_std : bool, default: False
            If True, the standard-deviation of the predictive distribution at
            the query points is returned along with the mean.

        return_cov : bool, default: False
            If True, the covariance of the joint predictive distribution at
            the query points is returned along with the mean

        Returns
        -------
        y_mean : array, shape = (n_samples, [n_output_dims])
            Mean of predictive distribution a query points

        y_std : array, shape = (n_samples,), optional
            Standard deviation of predictive distribution at query points.
            Only returned when return_std is True.

        y_cov : array, shape = (n_samples, n_samples), optional
            Covariance of joint predictive distribution a query points.
            Only returned when return_cov is True.
        

## GaussianProcessRegressor.predict#if:not hasattr(self, "X_train_") {trail}
Unfitted;predict based on GP prior

## GaussianProcessRegressor.predict#if:not hasattr(self, "X_train_")/else {trail}
Predict based on GP posterior

## GaussianProcessRegressor.predict#if:not hasattr(self, "X_train_")/else/assign:y_mean~1/arg:self.alpha_ {trail}
Line 4 (y_mean = f_star)

## GaussianProcessRegressor.predict#if:not hasattr(self, "X_train_")/else/assign:y_mean~2 {trail}
undo normal.

## GaussianProcessRegressor.predict#if:not hasattr(self, "X_train_")/else/if:return_cov/assign:v/arg:(self.L_, True)/item:self.L_ {trail}
Line 5

## GaussianProcessRegressor.predict#if:not hasattr(self, "X_train_")/else/if:return_cov/assign:y_cov {trail}
Line 6

## GaussianProcessRegressor.predict#if:not hasattr(self, "X_train_")/else/if:return_cov/elif:return_std/if:self._K_inv is None {lead}
cache result of K_inv computation

## GaussianProcessRegressor.predict#if:not hasattr(self, "X_train_")/else/if:return_cov/elif:return_std/if:self._K_inv is None/assign:L_inv {lead}
compute inverse K_inv of K based on its Cholesky
decomposition L and its inverse L_inv

## GaussianProcessRegressor.predict#if:not hasattr(self, "X_train_")/else/if:return_cov/elif:return_std/assign:y_var~1 {lead}
Compute variance of predictive distribution

## GaussianProcessRegressor.predict#if:not hasattr(self, "X_train_")/else/if:return_cov/elif:return_std/assign:y_var_negative {lead}
Check if any of the variances is negative because of
numerical issues. If yes: set the variance to 0.

## GaussianProcessRegressor.sample_y {doc}
Draw samples from Gaussian process and evaluate at X.

        Parameters
        ----------
        X : array-like, shape = (n_samples_X, n_features)
            Query points where the GP samples are evaluated

        n_samples : int, default: 1
            The number of samples drawn from the Gaussian process

        random_state : int, RandomState instance or None, optional (default=0)
            If int, random_state is the seed used by the random number
            generator; If RandomState instance, random_state is the
            random number generator; If None, the random number
            generator is the RandomState instance used by `np.random`.

        Returns
        -------
        y_samples : array, shape = (n_samples_X, [n_output_dims], n_samples)
            Values of n_samples samples drawn from Gaussian process and
            evaluated at query points.
        

## GaussianProcessRegressor.log_marginal_likelihood {doc}
Returns log-marginal likelihood of theta for training data.

        Parameters
        ----------
        theta : array-like, shape = (n_kernel_params,) or None
            Kernel hyperparameters for which the log-marginal likelihood is
            evaluated. If None, the precomputed log_marginal_likelihood
            of ``self.kernel_.theta`` is returned.

        eval_gradient : bool, default: False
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

        log_likelihood_gradient : array, shape = (n_kernel_params,), optional
            Gradient of the log-marginal likelihood with respect to the kernel
            hyperparameters at position theta.
            Only returned when eval_gradient is True.
        

## GaussianProcessRegressor.log_marginal_likelihood#try/assign:L/arg:K {trail}
Line 2

## GaussianProcessRegressor.log_marginal_likelihood#assign:y_train {lead}
Support multi-dimensional output of self.y_train_

## GaussianProcessRegressor.log_marginal_likelihood#assign:alpha/arg:(L, True)/item:L {trail}
Line 3

## GaussianProcessRegressor.log_marginal_likelihood#assign:log_likelihood_dims~1 {lead}
Compute log-likelihood (compare line 7)

## GaussianProcessRegressor.log_marginal_likelihood#assign:log_likelihood/arg:-1 {trail}
sum over dimensions

## GaussianProcessRegressor.log_marginal_likelihood#if:eval_gradient~2 {trail}
compare Equation 5.9 from GPML

## GaussianProcessRegressor.log_marginal_likelihood#if:eval_gradient~2/assign:tmp~1/arg:"ik,jk->ijk" {trail}
k: output-dimension

## GaussianProcessRegressor.log_marginal_likelihood#if:eval_gradient~2/assign:log_likelihood_gradient_dims {lead}
Compute "0.5 * trace(tmp.dot(K_gradient))" without
constructing the full matrix tmp.dot(K_gradient) since only
its diagonal is required
