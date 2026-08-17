---
style: numpy
---

## <module>#import:__future__ {lead}
Author: Vincent Dubourg <vincent.dubourg@gmail.com>
        (mostly translation, see implementation details)
License: BSD 3 clause

## l1_cross_distances {doc}

    Computes the nonzero componentwise L1 cross-distances between the vectors
    in X.

    Parameters
    ----------

    X : array_like
        An array with shape (n_samples, n_features)

    Returns
    -------

    D : array with shape (n_samples * (n_samples - 1) / 2, n_features)
        The array of componentwise L1 cross-distances.

    ij : arrays with shape (n_samples * (n_samples - 1) / 2, 2)
        The indices i and j of the vectors in X associated to the cross-
        distances in D: D[k] = np.abs(X[ij[k, 0]] - Y[ij[k, 1]]).
    

## GaussianProcess.fit {doc}

        The Gaussian Process model fitting method.

        Parameters
        ----------
        X : double array_like
            An array with shape (n_samples, n_features) with the input at which
            observations were made.

        y : double array_like
            An array with shape (n_samples, ) or shape (n_samples, n_targets)
            with the observations of the output to be predicted.

        Returns
        -------
        gp : self
            A fitted Gaussian Process model object awaiting data to perform
            predictions.
        

## GaussianProcess.fit#call:self._check_params~1 {lead}
Run input checks

## GaussianProcess.fit#assign:X, y {lead}
Force data to 2D numpy.array

## GaussianProcess.fit#assign:n_samples, n_features {lead}
Check shapes of DOE & observations

## GaussianProcess.fit#call:self._check_params~2 {lead}
Run input checks

## GaussianProcess.fit#if:self.normalize {lead}
Normalize data or don't

## GaussianProcess.fit#if:self.normalize/assign:X {lead}
center and scale X if necessary

## GaussianProcess.fit#assign:D, ij {lead}
Calculate matrix of distances D between samples

## GaussianProcess.fit#assign:F {lead}
Regression matrix and parameters

## GaussianProcess.X {lead}
Set attributes

## GaussianProcess.fit#if:self.thetaL is not None and self.thetaU is not None {lead}
Determine Gaussian Process model parameters

## GaussianProcess.fit#if:self.thetaL is not None and self.thetaU is not None/if:self.verbose {lead}
Maximum Likelihood Estimation of the parameters

## GaussianProcess.fit#if:self.thetaL is not None and self.thetaU is not None/else/if:self.verbose {lead}
Given parameters

## GaussianProcess.fit#if:self.storage_mode == 'light'/if:self.verbose {lead}
Delete heavy data (it will be computed again if required)
(it is required only when MSE is wanted in self.predict)

## GaussianProcess.predict {doc}

        This function evaluates the Gaussian Process model at x.

        Parameters
        ----------
        X : array_like
            An array with shape (n_eval, n_features) giving the point(s) at
            which the prediction(s) should be made.

        eval_MSE : boolean, optional
            A boolean specifying whether the Mean Squared Error should be
            evaluated or not.
            Default assumes evalMSE = False and evaluates only the BLUP (mean
            prediction).

        batch_size : integer, optional
            An integer giving the maximum number of points that can be
            evaluated simultaneously (depending on the available memory).
            Default is None so that all given points are evaluated at the same
            time.

        Returns
        -------
        y : array_like, shape (n_samples, ) or (n_samples, n_targets)
            An array with shape (n_eval, ) if the Gaussian Process was trained
            on an array of shape (n_samples, ) or an array with shape
            (n_eval, n_targets) if the Gaussian Process was trained on an array
            of shape (n_samples, n_targets) with the Best Linear Unbiased
            Prediction at x.

        MSE : array_like, optional (if eval_MSE == True)
            An array with shape (n_eval, ) or (n_eval, n_targets) as with y,
            with the Mean Squared Error at x.
        

## GaussianProcess.predict#assign:X {lead}
Check input shapes

## GaussianProcess.predict#call:self._check_params {lead}
Run input checks

## GaussianProcess.predict#if:batch_size is None/assign:X {lead~1}
No memory management
(evaluates all given points in a single batch run)

## GaussianProcess.predict#if:batch_size is None/assign:X {lead~2}
Normalize input

## GaussianProcess.predict#if:batch_size is None/assign:dx {lead}
Get pairwise componentwise L1-distances to the input training set

## GaussianProcess.predict#if:batch_size is None/assign:f {lead}
Get regression function and correlation

## GaussianProcess.predict#if:batch_size is None/assign:y_ {lead}
Scaled predictor

## GaussianProcess.predict#if:batch_size is None/assign:y {lead}
Predictor

## GaussianProcess.predict#if:batch_size is None/if:eval_MSE {lead}
Mean Squared Error

## GaussianProcess.predict#if:batch_size is None/if:eval_MSE/if:C is None/if:self.verbose {lead}
Light storage mode (need to recompute C, F, Ft and G)

## GaussianProcess.predict#if:batch_size is None/if:eval_MSE/if:self.beta0 is None/assign:u {lead}
Universal Kriging

## GaussianProcess.predict#if:batch_size is None/if:eval_MSE/if:self.beta0 is None/else/assign:u {lead}
Ordinary Kriging

## GaussianProcess.predict#if:batch_size is None/if:eval_MSE/assign:MSE[MSE < 0.] {lead}
Mean Squared Error might be slightly negative depending on
machine precision: force to zero!

## GaussianProcess.predict#if:batch_size is None/else/if:type(batch_size) is not int or batch_size <= 0 {lead}
Memory management

## GaussianProcess.reduced_likelihood_function {doc}

        This function determines the BLUP parameters and evaluates the reduced
        likelihood function for the given autocorrelation parameters theta.

        Maximizing this function wrt the autocorrelation parameters theta is
        equivalent to maximizing the likelihood of the assumed joint Gaussian
        distribution of the observations y evaluated onto the design of
        experiments X.

        Parameters
        ----------
        theta : array_like, optional
            An array containing the autocorrelation parameters at which the
            Gaussian Process model parameters should be determined.
            Default uses the built-in autocorrelation parameters
            (ie ``theta = self.theta_``).

        Returns
        -------
        reduced_likelihood_function_value : double
            The value of the reduced likelihood function associated to the
            given autocorrelation parameters theta.

        par : dict
            A dictionary containing the requested Gaussian Process model
            parameters:

            - ``sigma2`` is the Gaussian Process variance.
            - ``beta`` is the generalized least-squares regression weights for
              Universal Kriging or given beta0 for Ordinary Kriging.
            - ``gamma`` is the Gaussian Process weights.
            - ``C`` is the Cholesky decomposition of the correlation
              matrix [R].
            - ``Ft`` is the solution of the linear equation system
              [R] x Ft = F
            - ``G`` is the QR decomposition of the matrix Ft.
        

## GaussianProcess.reduced_likelihood_function#if:theta is None/assign:theta {lead}
Use built-in autocorrelation parameters

## GaussianProcess.reduced_likelihood_function#assign:reduced_likelihood_function_value~1 {lead}
Initialize output

## GaussianProcess.reduced_likelihood_function#assign:n_samples {lead}
Retrieve data

## GaussianProcess.reduced_likelihood_function#if:D is None/assign:D, ij {lead}
Light storage mode (need to recompute D, ij and F)

## GaussianProcess.reduced_likelihood_function#assign:r {lead}
Set up R

## GaussianProcess.reduced_likelihood_function#try {lead}
Cholesky decomposition of R

## GaussianProcess.reduced_likelihood_function#assign:Ft {lead}
Get generalized least squares solution

## GaussianProcess.reduced_likelihood_function#if:rcondG < 1e-10/assign:sv {lead}
Check F

## GaussianProcess.reduced_likelihood_function#if:rcondG < 1e-10/if:condF > 1e15/else/return {lead}
Ft is too ill conditioned, get out (try different theta)

## GaussianProcess.reduced_likelihood_function#if:self.beta0 is None/assign:beta {lead}
Universal Kriging

## GaussianProcess.reduced_likelihood_function#if:self.beta0 is None/else/assign:beta {lead}
Ordinary Kriging

## GaussianProcess.reduced_likelihood_function#assign:detR {lead}
The determinant of R is equal to the squared product of the diagonal
elements of its Cholesky decomposition C

## GaussianProcess.reduced_likelihood_function#assign:reduced_likelihood_function_value~2 {lead}
Compute/Organize output

## GaussianProcess._arg_max_reduced_likelihood_function {doc}

        This function estimates the autocorrelation parameters theta as the
        maximizer of the reduced likelihood function.
        (Minimization of the opposite reduced likelihood function is used for
        convenience)

        Parameters
        ----------
        self : All parameters are stored in the Gaussian Process model object.

        Returns
        -------
        optimal_theta : array_like
            The best set of autocorrelation parameters (the sought maximizer of
            the reduced likelihood function).

        optimal_reduced_likelihood_function_value : double
            The optimal reduced likelihood function value.

        optimal_par : dict
            The BLUP parameters associated to thetaOpt.
        

## GaussianProcess._arg_max_reduced_likelihood_function#assign:best_optimal_theta {lead}
Initialize output

## GaussianProcess._arg_max_reduced_likelihood_function#if:self.optimizer == 'Welch' and self.theta0.size == 1 {lead}
Force optimizer to fmin_cobyla if the model is meant to be isotropic

## GaussianProcess._arg_max_reduced_likelihood_function#if:self.optimizer == 'fmin_cobyla'/for:k in range(self.random_start)/if:k == 0/assign:theta0 {lead}
Use specified starting point as first guess

## GaussianProcess._arg_max_reduced_likelihood_function#if:self.optimizer == 'fmin_cobyla'/for:k in range(self.random_start)/if:k == 0/else/assign:log10theta0 {lead}
Generate a random starting point log10-uniformly
distributed between bounds

## GaussianProcess._arg_max_reduced_likelihood_function#if:self.optimizer == 'fmin_cobyla'/for:k in range(self.random_start)/try {lead}
Run Cobyla

## GaussianProcess._arg_max_reduced_likelihood_function#if:self.optimizer == 'fmin_cobyla'/for:k in range(self.random_start)/if:k > 0 {lead}
Compare the new optimizer to the best previous one

## GaussianProcess._arg_max_reduced_likelihood_function#if:self.optimizer == 'fmin_cobyla'/elif:self.optimizer == 'Welch'/assign:theta0, thetaL, thetaU {lead}
Backup of the given attributes

## GaussianProcess._arg_max_reduced_likelihood_function#if:self.optimizer == 'fmin_cobyla'/elif:self.optimizer == 'Welch'/assign:self.optimizer~1 {lead}
This will iterate over fmin_cobyla optimizer

## GaussianProcess._arg_max_reduced_likelihood_function#if:self.optimizer == 'fmin_cobyla'/elif:self.optimizer == 'Welch'/if:verbose~1 {lead}
Initialize under isotropy assumption

## GaussianProcess._arg_max_reduced_likelihood_function#if:self.optimizer == 'fmin_cobyla'/elif:self.optimizer == 'Welch'/if:verbose~2 {lead}
Iterate over all dimensions of theta allowing for anisotropy

## GaussianProcess._arg_max_reduced_likelihood_function#if:self.optimizer == 'fmin_cobyla'/elif:self.optimizer == 'Welch'/assign:self.theta0, self.thetaL, self.thetaU {lead}
Restore the given attributes

## GaussianProcess._check_params#if:not callable(self.regr) {lead}
Check regression model

## GaussianProcess._check_params#if:self.beta0 is not None {lead}
Check regression weights if given (Ordinary Kriging)

## GaussianProcess._check_params#if:self.beta0 is not None/if:self.beta0.shape[1] != 1/assign:self.beta0 {lead}
Force to column vector

## GaussianProcess._check_params#if:not callable(self.corr) {lead}
Check correlation model

## GaussianProcess._check_params#if:self.storage_mode != 'full' and self.storage_mode != 'light' {lead}
Check storage mode

## GaussianProcess._check_params#assign:self.theta0 {lead}
Check correlation parameters

## GaussianProcess._check_params#assign:self.verbose {lead}
Force verbose type to bool

## GaussianProcess._check_params#assign:self.normalize {lead}
Force normalize type to bool

## GaussianProcess._check_params#assign:self.nugget {lead}
Check nugget value

## GaussianProcess._check_params#if:self.optimizer not in self._optimizer_types {lead}
Check optimizer

## GaussianProcess._check_params#assign:self.random_start {lead}
Force random_start type to int
