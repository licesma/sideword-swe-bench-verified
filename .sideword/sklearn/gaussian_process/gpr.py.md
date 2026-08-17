---
style: numpy
---

## <module> {doc}
Gaussian processes regression. 

## <module>#import:warnings {lead}
Authors: Jan Hendrik Metzen <jhm@informatik.uni-bremen.de>

License: BSD 3 clause

## GaussianProcessRegressor {doc}
Gaussian process regression (GPR).

    The implementation is based on Algorithm 2.1 of Gaussian Processes
    for Machine Learning (GPML) by Rasmussen and Williams.

    In addition to standard scikit-learn estimator API,
    GaussianProcessRegressor:

       * allows prediction without prior fitting (based on the GP prior)
       * provides an additional method sample_y(X), which evaluates samples
         drawn from the GPR (prior or posterior) at given inputs
       * exposes a method log_marginal_likelihood(theta), which can be used
         externally for other ways of selecting hyperparameters, e.g., via
         Markov chain Monte Carlo.

    Read more in the :ref:`User Guide <gaussian_process>`.

    .. versionadded:: 0.18

    Parameters
    ----------
    kernel : kernel object
        The kernel specifying the covariance function of the GP. If None is
        passed, the kernel "1.0 * RBF(1.0)" is used as default. Note that
        the kernel's hyperparameters are optimized during fitting.

    alpha : float or array-like, optional (default: 1e-10)
        Value added to the diagonal of the kernel matrix during fitting.
        Larger values correspond to increased noise level in the observations.
        This can also prevent a potential numerical issue during fitting, by
        ensuring that the calculated values form a positive definite matrix.
        If an array is passed, it must have the same number of entries as the
        data used for fitting and is used as datapoint-dependent noise level.
        Note that this is equivalent to adding a WhiteKernel with c=alpha.
        Allowing to specify the noise level directly as a parameter is mainly
        for convenience and for consistency with Ridge.

    optimizer : string or callable, optional (default: "fmin_l_bfgs_b")
        Can either be one of the internally supported optimizers for optimizing
        the kernel's parameters, specified by a string, or an externally
        defined optimizer passed as a callable. If a callable is passed, it
        must have the signature::

            def optimizer(obj_func, initial_theta, bounds):
                # * 'obj_func' is the objective function to be minimized, which
                #   takes the hyperparameters theta as parameter and an
                #   optional flag eval_gradient, which determines if the
                #   gradient is returned additionally to the function value
                # * 'initial_theta': the initial value for theta, which can be
                #   used by local optimizers
                # * 'bounds': the bounds on the values of theta
                ....
                # Returned are the best found hyperparameters theta and
                # the corresponding value of the target function.
                return theta_opt, func_min

        Per default, the 'fmin_l_bfgs_b' algorithm from scipy.optimize
        is used. If None is passed, the kernel's parameters are kept fixed.
        Available internal optimizers are::

            'fmin_l_bfgs_b'

    n_restarts_optimizer : int, optional (default: 0)
        The number of restarts of the optimizer for finding the kernel's
        parameters which maximize the log-marginal likelihood. The first run
        of the optimizer is performed from the kernel's initial parameters,
        the remaining ones (if any) from thetas sampled log-uniform randomly
        from the space of allowed theta-values. If greater than 0, all bounds
        must be finite. Note that n_restarts_optimizer == 0 implies that one
        run is performed.

    normalize_y : boolean, optional (default: False)
        Whether the target values y are normalized, i.e., the mean of the
        observed target values become zero. This parameter should be set to
        True if the target values' mean is expected to differ considerable from
        zero. When enabled, the normalization effectively modifies the GP's
        prior based on the data, which contradicts the likelihood principle;
        normalization is thus disabled per default.

    copy_X_train : bool, optional (default: True)
        If True, a persistent copy of the training data is stored in the
        object. Otherwise, just a reference to the training data is stored,
        which might cause predictions to change if the data is modified
        externally.

    random_state : int, RandomState instance or None, optional (default: None)
        The generator used to initialize the centers. If int, random_state is
        the seed used by the random number generator; If RandomState instance,
        random_state is the random number generator; If None, the random number
        generator is the RandomState instance used by `np.random`.

    Attributes
    ----------
    X_train_ : array-like, shape = (n_samples, n_features)
        Feature values in training data (also required for prediction)

    y_train_ : array-like, shape = (n_samples, [n_output_dims])
        Target values in training data (also required for prediction)

    kernel_ : kernel object
        The kernel used for prediction. The structure of the kernel is the
        same as the one passed as parameter but with optimized hyperparameters

    L_ : array-like, shape = (n_samples, n_samples)
        Lower-triangular Cholesky decomposition of the kernel in ``X_train_``

    alpha_ : array-like, shape = (n_samples,)
        Dual coefficients of training data points in kernel space

    log_marginal_likelihood_value_ : float
        The log-marginal-likelihood of ``self.kernel_.theta``

    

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
