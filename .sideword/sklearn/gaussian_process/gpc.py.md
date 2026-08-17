---
style: numpy
---

## <module> {doc}
Gaussian processes classification.

## <module>#import:warnings {lead}
Authors: Jan Hendrik Metzen <jhm@informatik.uni-bremen.de>

License: BSD 3 clause

## LAMBDAS {lead}
Values required for approximating the logistic sigmoid by
error functions. coefs are obtained via:
x = np.array([0, 0.6, 2, 3.5, 4.5, np.inf])
b = logistic(x)
A = (erf(np.dot(x, self.lambdas)) + 1) / 2
coefs = lstsq(A, b)[0]

## _BinaryGaussianProcessClassifierLaplace {doc}
Binary Gaussian process classification based on Laplace approximation.

    The implementation is based on Algorithm 3.1, 3.2, and 5.1 of
    ``Gaussian Processes for Machine Learning'' (GPML) by Rasmussen and
    Williams.

    Internally, the Laplace approximation is used for approximating the
    non-Gaussian posterior by a Gaussian.

    Currently, the implementation is restricted to using the logistic link
    function.

    .. versionadded:: 0.18

    Parameters
    ----------
    kernel : kernel object
        The kernel specifying the covariance function of the GP. If None is
        passed, the kernel "1.0 * RBF(1.0)" is used as default. Note that
        the kernel's hyperparameters are optimized during fitting.

    optimizer : string or callable, optional (default: "fmin_l_bfgs_b")
        Can either be one of the internally supported optimizers for optimizing
        the kernel's parameters, specified by a string, or an externally
        defined optimizer passed as a callable. If a callable is passed, it
        must have the  signature::

            def optimizer(obj_func, initial_theta, bounds):
                # * 'obj_func' is the objective function to be maximized, which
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

    n_restarts_optimizer: int, optional (default: 0)
        The number of restarts of the optimizer for finding the kernel's
        parameters which maximize the log-marginal likelihood. The first run
        of the optimizer is performed from the kernel's initial parameters,
        the remaining ones (if any) from thetas sampled log-uniform randomly
        from the space of allowed theta-values. If greater than 0, all bounds
        must be finite. Note that n_restarts_optimizer=0 implies that one
        run is performed.

    max_iter_predict: int, optional (default: 100)
        The maximum number of iterations in Newton's method for approximating
        the posterior during predict. Smaller values will reduce computation
        time at the cost of worse results.

    warm_start : bool, optional (default: False)
        If warm-starts are enabled, the solution of the last Newton iteration
        on the Laplace approximation of the posterior mode is used as
        initialization for the next call of _posterior_mode(). This can speed
        up convergence when _posterior_mode is called several times on similar
        problems as in hyperparameter optimization.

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

    y_train_ : array-like, shape = (n_samples,)
        Target values in training data (also required for prediction)

    classes_ : array-like, shape = (n_classes,)
        Unique class labels.

    kernel_ : kernel object
        The kernel used for prediction. The structure of the kernel is the
        same as the one passed as parameter but with optimized hyperparameters

    L_ : array-like, shape = (n_samples, n_samples)
        Lower-triangular Cholesky decomposition of the kernel in X_train_

    pi_ : array-like, shape = (n_samples,)
        The probabilities of the positive class for the training points
        X_train_

    W_sr_ : array-like, shape = (n_samples,)
        Square root of W, the Hessian of log-likelihood of the latent function
        values for the observed labels. Since W is diagonal, only the diagonal
        of sqrt(W) is stored.

    log_marginal_likelihood_value_ : float
        The log-marginal-likelihood of ``self.kernel_.theta``

    

## _BinaryGaussianProcessClassifierLaplace.fit {doc}
Fit Gaussian process classification model

        Parameters
        ----------
        X : array-like, shape = (n_samples, n_features)
            Training data

        y : array-like, shape = (n_samples,)
            Target values, must be binary

        Returns
        -------
        self : returns an instance of self.
        

## _BinaryGaussianProcessClassifierLaplace.fit#if:self.kernel is None {trail}
Use an RBF kernel as default

## _BinaryGaussianProcessClassifierLaplace.fit#assign:label_encoder {lead}
Encode class labels and check that it is a binary classification
problem

## _BinaryGaussianProcessClassifierLaplace.fit.obj_func {lead}
Choose hyperparameters based on maximizing the log-marginal
likelihood (potentially starting from several initial values)

## _BinaryGaussianProcessClassifierLaplace.fit#if:self.optimizer is not None and self.kernel_.n_dims > 0/assign:optima {lead}
First optimize starting from theta specified in kernel

## _BinaryGaussianProcessClassifierLaplace.fit#if:self.optimizer is not None and self.kernel_.n_dims > 0/if:self.n_restarts_optimizer > 0 {lead}
Additional runs are performed from log-uniform chosen initial
theta

## _BinaryGaussianProcessClassifierLaplace.fit#if:self.optimizer is not None and self.kernel_.n_dims > 0/assign:lml_values {lead}
Select result from run with minimal (negative) log-marginal
likelihood

## _BinaryGaussianProcessClassifierLaplace.fit#assign:K {lead}
Precompute quantities required for predictions which are independent
of actual query points

## _BinaryGaussianProcessClassifierLaplace.predict {doc}
Perform classification on an array of test vectors X.

        Parameters
        ----------
        X : array-like, shape = (n_samples, n_features)

        Returns
        -------
        C : array, shape = (n_samples,)
            Predicted target values for X, values are from ``classes_``
        

## _BinaryGaussianProcessClassifierLaplace.predict#assign:K_star {lead}
As discussed on Section 3.4.2 of GPML, for making hard binary
decisions, it is enough to compute the MAP of the posterior and
pass it through the link function

## _BinaryGaussianProcessClassifierLaplace.predict#assign:K_star/arg:self.X_train_ {trail}
K_star =k(x_star)

## _BinaryGaussianProcessClassifierLaplace.predict#assign:f_star/arg:self.y_train_ - self.pi_ {trail}
Algorithm 3.2,Line 4

## _BinaryGaussianProcessClassifierLaplace.predict_proba {doc}
Return probability estimates for the test vector X.

        Parameters
        ----------
        X : array-like, shape = (n_samples, n_features)

        Returns
        -------
        C : array-like, shape = (n_samples, n_classes)
            Returns the probability of the samples for each class in
            the model. The columns correspond to the classes in sorted
            order, as they appear in the attribute ``classes_``.
        

## _BinaryGaussianProcessClassifierLaplace.predict_proba#assign:K_star {lead}
Based on Algorithm 3.2 of GPML

## _BinaryGaussianProcessClassifierLaplace.predict_proba#assign:K_star/arg:self.X_train_ {trail}
K_star =k(x_star)

## _BinaryGaussianProcessClassifierLaplace.predict_proba#assign:f_star/arg:self.y_train_ - self.pi_ {trail}
Line 4

## _BinaryGaussianProcessClassifierLaplace.predict_proba#assign:v/arg:self.L_ {trail}
Line 5

## _BinaryGaussianProcessClassifierLaplace.predict_proba#assign:var_f_star {lead}
Line 6 (compute np.diag(v.T.dot(v)) via einsum)

## _BinaryGaussianProcessClassifierLaplace.predict_proba#assign:alpha {lead}
Line 7:
Approximate \int log(z) * N(z | f_star, var_f_star)
Approximation is due to Williams & Barber, "Bayesian Classification
with Gaussian Processes", Appendix A: Approximate the logistic
sigmoid by a linear combination of 5 error functions.
For information on how this integral can be computed see
blitiri.blogspot.de/2012/11/gaussian-integral-of-error-function.html

## _BinaryGaussianProcessClassifierLaplace.log_marginal_likelihood {doc}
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
        

## _BinaryGaussianProcessClassifierLaplace.log_marginal_likelihood#assign:Z, (pi, W_sr, L, b, a) {lead}
Compute log-marginal-likelihood Z and also store some temporaries
which can be reused for computing Z's gradient

## _BinaryGaussianProcessClassifierLaplace.log_marginal_likelihood#assign:d_Z {lead}
Compute gradient based on Algorithm 5.1 of GPML

## _BinaryGaussianProcessClassifierLaplace.log_marginal_likelihood#assign:R {lead}
XXX: Get rid of the np.diag() in the next line

## _BinaryGaussianProcessClassifierLaplace.log_marginal_likelihood#assign:R {trail}
Line 7

## _BinaryGaussianProcessClassifierLaplace.log_marginal_likelihood#assign:C/arg:L {trail}
Line 8

## _BinaryGaussianProcessClassifierLaplace.log_marginal_likelihood#assign:s_2 {lead}
Line 9: (use einsum to compute np.diag(C.T.dot(C))))

## _BinaryGaussianProcessClassifierLaplace.log_marginal_likelihood#assign:s_2 {trail}
third derivative

## _BinaryGaussianProcessClassifierLaplace.log_marginal_likelihood#for:j in range(d_Z.shape[0])/assign:C/item::~1 {trail}
Line 11

## _BinaryGaussianProcessClassifierLaplace.log_marginal_likelihood#for:j in range(d_Z.shape[0])/assign:s_1 {lead}
Line 12: (R.T.ravel().dot(C.ravel()) = np.trace(R.dot(C)))

## _BinaryGaussianProcessClassifierLaplace.log_marginal_likelihood#for:j in range(d_Z.shape[0])/assign:b/arg:self.y_train_ - pi {trail}
Line 13

## _BinaryGaussianProcessClassifierLaplace.log_marginal_likelihood#for:j in range(d_Z.shape[0])/assign:s_3 {trail}
Line 14

## _BinaryGaussianProcessClassifierLaplace.log_marginal_likelihood#for:j in range(d_Z.shape[0])/assign:d_Z[j] {trail}
Line 15

## _BinaryGaussianProcessClassifierLaplace._posterior_mode {doc}
Mode-finding for binary Laplace GPC and fixed kernel.

        This approximates the posterior of the latent function values for given
        inputs and target observations with a Gaussian approximation and uses
        Newton's iteration to find the mode of this approximation.
        

## _BinaryGaussianProcessClassifierLaplace._posterior_mode#param:self {post}
Based on Algorithm 3.1 of GPML

## _BinaryGaussianProcessClassifierLaplace._posterior_mode#if:self.warm_start and hasattr(self, "f_cached") and self.f_cached.shape == self.y_train_.shape {lead}
If warm_start are enabled, we reuse the last solution for the
posterior mode as initialization; otherwise, we initialize with 0

## _BinaryGaussianProcessClassifierLaplace._posterior_mode#assign:log_marginal_likelihood {lead}
Use Newton's iteration method to find mode of Laplace approximation

## _BinaryGaussianProcessClassifierLaplace._posterior_mode#for:_ in range(self.max_iter_predict)/assign:pi {lead}
Line 4

## _BinaryGaussianProcessClassifierLaplace._posterior_mode#for:_ in range(self.max_iter_predict)/assign:W_sr {lead}
Line 5

## _BinaryGaussianProcessClassifierLaplace._posterior_mode#for:_ in range(self.max_iter_predict)/assign:b {lead}
Line 6

## _BinaryGaussianProcessClassifierLaplace._posterior_mode#for:_ in range(self.max_iter_predict)/assign:a {lead}
Line 7

## _BinaryGaussianProcessClassifierLaplace._posterior_mode#for:_ in range(self.max_iter_predict)/assign:f {lead}
Line 8

## _BinaryGaussianProcessClassifierLaplace._posterior_mode#for:_ in range(self.max_iter_predict)/assign:lml {lead}
Line 10: Compute log marginal likelihood in loop and use as
         convergence criterion

## _BinaryGaussianProcessClassifierLaplace._posterior_mode#for:_ in range(self.max_iter_predict)/if:lml - log_marginal_likelihood < 1e-10 {lead}
Check if we have converged (log marginal likelihood does
not decrease)
XXX: more complex convergence criterion

## _BinaryGaussianProcessClassifierLaplace.f_cached {trail}
Remember solution for later warm-starts

## GaussianProcessClassifier {doc}
Gaussian process classification (GPC) based on Laplace approximation.

    The implementation is based on Algorithm 3.1, 3.2, and 5.1 of
    Gaussian Processes for Machine Learning (GPML) by Rasmussen and
    Williams.

    Internally, the Laplace approximation is used for approximating the
    non-Gaussian posterior by a Gaussian.

    Currently, the implementation is restricted to using the logistic link
    function. For multi-class classification, several binary one-versus rest
    classifiers are fitted. Note that this class thus does not implement
    a true multi-class Laplace approximation.

    Parameters
    ----------
    kernel : kernel object
        The kernel specifying the covariance function of the GP. If None is
        passed, the kernel "1.0 * RBF(1.0)" is used as default. Note that
        the kernel's hyperparameters are optimized during fitting.

    optimizer : string or callable, optional (default: "fmin_l_bfgs_b")
        Can either be one of the internally supported optimizers for optimizing
        the kernel's parameters, specified by a string, or an externally
        defined optimizer passed as a callable. If a callable is passed, it
        must have the  signature::

            def optimizer(obj_func, initial_theta, bounds):
                # * 'obj_func' is the objective function to be maximized, which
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
        must be finite. Note that n_restarts_optimizer=0 implies that one
        run is performed.

    max_iter_predict : int, optional (default: 100)
        The maximum number of iterations in Newton's method for approximating
        the posterior during predict. Smaller values will reduce computation
        time at the cost of worse results.

    warm_start : bool, optional (default: False)
        If warm-starts are enabled, the solution of the last Newton iteration
        on the Laplace approximation of the posterior mode is used as
        initialization for the next call of _posterior_mode(). This can speed
        up convergence when _posterior_mode is called several times on similar
        problems as in hyperparameter optimization.

    copy_X_train : bool, optional (default: True)
        If True, a persistent copy of the training data is stored in the
        object. Otherwise, just a reference to the training data is stored,
        which might cause predictions to change if the data is modified
        externally.

    random_state : int, RandomState instance or None, optional (default: None)
        The generator used to initialize the centers.
        If int, random_state is the seed used by the random number generator;
        If RandomState instance, random_state is the random number generator;
        If None, the random number generator is the RandomState instance used
        by `np.random`.

    multi_class : string, default : "one_vs_rest"
        Specifies how multi-class classification problems are handled.
        Supported are "one_vs_rest" and "one_vs_one". In "one_vs_rest",
        one binary Gaussian process classifier is fitted for each class, which
        is trained to separate this class from the rest. In "one_vs_one", one
        binary Gaussian process classifier is fitted for each pair of classes,
        which is trained to separate these two classes. The predictions of
        these binary predictors are combined into multi-class predictions.
        Note that "one_vs_one" does not support predicting probability
        estimates.

    n_jobs : int, optional, default: 1
        The number of jobs to use for the computation. If -1 all CPUs are used.
        If 1 is given, no parallel computing code is used at all, which is
        useful for debugging. For n_jobs below -1, (n_cpus + 1 + n_jobs) are
        used. Thus for n_jobs = -2, all CPUs but one are used.

    Attributes
    ----------
    kernel_ : kernel object
        The kernel used for prediction. In case of binary classification,
        the structure of the kernel is the same as the one passed as parameter
        but with optimized hyperparameters. In case of multi-class
        classification, a CompoundKernel is returned which consists of the
        different kernels used in the one-versus-rest classifiers.

    log_marginal_likelihood_value_ : float
        The log-marginal-likelihood of ``self.kernel_.theta``

    classes_ : array-like, shape = (n_classes,)
        Unique class labels.

    n_classes_ : int
        The number of classes in the training data

    .. versionadded:: 0.18
    

## GaussianProcessClassifier.fit {doc}
Fit Gaussian process classification model

        Parameters
        ----------
        X : array-like, shape = (n_samples, n_features)
            Training data

        y : array-like, shape = (n_samples,)
            Target values, must be binary

        Returns
        -------
        self : returns an instance of self.
        

## GaussianProcessClassifier.predict {doc}
Perform classification on an array of test vectors X.

        Parameters
        ----------
        X : array-like, shape = (n_samples, n_features)

        Returns
        -------
        C : array, shape = (n_samples,)
            Predicted target values for X, values are from ``classes_``
        

## GaussianProcessClassifier.predict_proba {doc}
Return probability estimates for the test vector X.

        Parameters
        ----------
        X : array-like, shape = (n_samples, n_features)

        Returns
        -------
        C : array-like, shape = (n_samples, n_classes)
            Returns the probability of the samples for each class in
            the model. The columns correspond to the classes in sorted
            order, as they appear in the attribute `classes_`.
        

## GaussianProcessClassifier.log_marginal_likelihood {doc}
Returns log-marginal likelihood of theta for training data.

        In the case of multi-class classification, the mean log-marginal
        likelihood of the one-versus-rest classifiers are returned.

        Parameters
        ----------
        theta : array-like, shape = (n_kernel_params,) or none
            Kernel hyperparameters for which the log-marginal likelihood is
            evaluated. In the case of multi-class classification, theta may
            be the  hyperparameters of the compound kernel or of an individual
            kernel. In the latter case, all individual kernel get assigned the
            same theta values. If None, the precomputed log_marginal_likelihood
            of ``self.kernel_.theta`` is returned.

        eval_gradient : bool, default: False
            If True, the gradient of the log-marginal likelihood with respect
            to the kernel hyperparameters at position theta is returned
            additionally. Note that gradient computation is not supported
            for non-binary classification. If True, theta must not be None.

        Returns
        -------
        log_likelihood : float
            Log-marginal likelihood of theta for training data.

        log_likelihood_gradient : array, shape = (n_kernel_params,), optional
            Gradient of the log-marginal likelihood with respect to the kernel
            hyperparameters at position theta.
            Only returned when eval_gradient is True.
        

## GaussianProcessClassifier.log_marginal_likelihood#if:self.n_classes_ == 2/else/if:theta.shape[0] == n_dims {trail}
use same theta for all sub-kernels

## GaussianProcessClassifier.log_marginal_likelihood#if:self.n_classes_ == 2/else/if:theta.shape[0] == n_dims/elif:theta.shape[0] == n_dims * self.classes_.shape[0]/return {lead}
theta for compound kernel
