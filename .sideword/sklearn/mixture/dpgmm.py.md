---
style: numpy
---

## <module> {doc}
Bayesian Gaussian Mixture Models and
Dirichlet Process Gaussian Mixture Models

## <module>#import:numpy {lead~1}
Author: Alexandre Passos (alexandre.tp@gmail.com)
        Bertrand Thirion <bertrand.thirion@inria.fr>

Based on mixture.py by:
        Ron Weiss <ronweiss@gmail.com>
        Fabian Pedregosa <fabian.pedregosa@inria.fr>


## <module>#import:numpy {lead~2}
Important note for the deprecation cleaning of 0.20 :
All the function and classes of this file have been deprecated in 0.18.
When you remove this file please also remove the related files
- 'sklearn/mixture/gmm.py'
- 'sklearn/mixture/test_dpgmm.py'
- 'sklearn/mixture/test_gmm.py'

## log_normalize {doc}
Normalized probabilities from unnormalized log-probabilities

## wishart_log_det {doc}
Expected value of the log of the determinant of a Wishart

    The expected value of the logarithm of the determinant of a
    wishart-distributed random variable with the specified parameters.

## wishart_logz {doc}
The logarithm of the normalization constant for the wishart distribution

## _bound_wishart {doc}
Returns a function of the dof, scale matrix and its determinant
    used as an upper bound in variational approximation of the evidence

## _sym_quad_form {lead}
\#############################################################################
Variational bound on the log likelihood of each class
\#############################################################################

## _sym_quad_form {doc}
helper function to calculate symmetric quadratic form x.T * A * x

## _bound_state_log_lik {doc}
Update the bound with likelihood terms, for standard covariance types

## _DPGMMBase {doc}
Variational Inference for the Infinite Gaussian Mixture Model.

    DPGMM stands for Dirichlet Process Gaussian Mixture Model, and it
    is an infinite mixture model with the Dirichlet Process as a prior
    distribution on the number of clusters. In practice the
    approximate inference algorithm uses a truncated distribution with
    a fixed maximum number of components, but almost always the number
    of components actually used depends on the data.

    Stick-breaking Representation of a Gaussian mixture model
    probability distribution. This class allows for easy and efficient
    inference of an approximate posterior distribution over the
    parameters of a Gaussian mixture model with a variable number of
    components (smaller than the truncation parameter n_components).

    Initialization is with normally-distributed means and identity
    covariance, for proper convergence.

    Read more in the :ref:`User Guide <dpgmm>`.

    Parameters
    ----------
    n_components : int, default 1
        Number of mixture components.

    covariance_type : string, default 'diag'
        String describing the type of covariance parameters to
        use.  Must be one of 'spherical', 'tied', 'diag', 'full'.

    alpha : float, default 1
        Real number representing the concentration parameter of
        the dirichlet process. Intuitively, the Dirichlet Process
        is as likely to start a new cluster for a point as it is
        to add that point to a cluster with alpha elements. A
        higher alpha means more clusters, as the expected number
        of clusters is ``alpha*log(N)``.

    tol : float, default 1e-3
        Convergence threshold.

    n_iter : int, default 10
        Maximum number of iterations to perform before convergence.

    params : string, default 'wmc'
        Controls which parameters are updated in the training
        process.  Can contain any combination of 'w' for weights,
        'm' for means, and 'c' for covars.

    init_params : string, default 'wmc'
        Controls which parameters are updated in the initialization
        process.  Can contain any combination of 'w' for weights,
        'm' for means, and 'c' for covars.  Defaults to 'wmc'.

    verbose : int, default 0
        Controls output verbosity.

    Attributes
    ----------
    covariance_type : string
        String describing the type of covariance parameters used by
        the DP-GMM.  Must be one of 'spherical', 'tied', 'diag', 'full'.

    n_components : int
        Number of mixture components.

    weights_ : array, shape (`n_components`,)
        Mixing weights for each mixture component.

    means_ : array, shape (`n_components`, `n_features`)
        Mean parameters for each mixture component.

    precs_ : array
        Precision (inverse covariance) parameters for each mixture
        component.  The shape depends on `covariance_type`::

            (`n_components`, 'n_features')                if 'spherical',
            (`n_features`, `n_features`)                  if 'tied',
            (`n_components`, `n_features`)                if 'diag',
            (`n_components`, `n_features`, `n_features`)  if 'full'

    converged_ : bool
        True when convergence was reached in fit(), False otherwise.

    See Also
    --------
    GMM : Finite Gaussian mixture model fit with EM

    VBGMM : Finite Gaussian mixture model fit with a variational
        algorithm, better for situations where there might be too little
        data to get a good estimate of the covariance matrix.
    

## _DPGMMBase._get_precisions {doc}
Return precisions as a full matrix.

## _DPGMMBase.score_samples {doc}
Return the likelihood of the data under the model.

        Compute the bound on log probability of X under the model
        and return the posterior distribution (responsibilities) of
        each mixture component for each element of X.

        This is done by computing the parameters for the mean-field of
        z for each observation.

        Parameters
        ----------
        X : array_like, shape (n_samples, n_features)
            List of n_features-dimensional data points.  Each row
            corresponds to a single data point.

        Returns
        -------
        logprob : array_like, shape (n_samples,)
            Log probabilities of each data point in X
        responsibilities : array_like, shape (n_samples, n_components)
            Posterior probabilities of each mixture component for each
            observation
        

## _DPGMMBase.score_samples#del:dgamma1, dgamma2, sd {lead}
Free memory and developers cognitive load:

## _DPGMMBase._update_concentration {doc}
Update the concentration parameters for each cluster

## _DPGMMBase._update_means {doc}
Update the variational distributions for the means

## _DPGMMBase._update_precisions {doc}
Update the variational distributions for the precisions

## _DPGMMBase._update_precisions#if:self.covariance_type == 'spherical'/for:k in range(self.n_components)/assign:sq_diff {lead}
could be more memory efficient ?

## _DPGMMBase._update_precisions#if:self.covariance_type == 'spherical'/elif:self.covariance_type == 'diag'/for:k in range(self.n_components)/assign:sq_diff {trail}
see comment above

## _DPGMMBase._monitor {doc}
Monitor the lower bound during iteration

        Debug method to help see exactly when it is failing to converge as
        expected.

        Note: this is very expensive and should not be used by default.

## _DPGMMBase._do_mstep {doc}
Maximize the variational lower bound

        Update each of the parameters to maximize the lower bound.

## _DPGMMBase._initialize_gamma {doc}
Initializes the concentration parameters

## _DPGMMBase._bound_concentration {doc}
The variational lower bound for the concentration parameter.

## _DPGMMBase._bound_means {doc}
The variational lower bound for the mean parameters

## _DPGMMBase._bound_precisions {doc}
Returns the bound term related to precisions

## _DPGMMBase._bound_proportions {doc}
Returns the bound term related to proportions

## _DPGMMBase._bound_proportions#del:cz {trail}
Save memory

## _DPGMMBase.lower_bound {doc}
returns a lower bound on model evidence based on X and membership

## _DPGMMBase._fit {doc}
Estimate model parameters with the variational
        algorithm.

        For a full derivation and description of the algorithm see
        doc/modules/dp-derivation.rst
        or
        http://scikit-learn.org/stable/modules/dp-derivation.html

        A initialization step is performed before entering the em
        algorithm. If you want to avoid this step, set the keyword
        argument init_params to the empty string '' when creating
        the object. Likewise, if you would like just to do an
        initialization, set n_iter=0.

        Parameters
        ----------
        X : array_like, shape (n, n_features)
            List of n_features-dimensional data points.  Each row
            corresponds to a single data point.

        Returns
        -------
        responsibilities : array, shape (n_samples, n_components)
            Posterior probabilities of each mixture component for each
            observation.
        

## _DPGMMBase._fit#assign:X {lead}
initialization step

## _DPGMMBase._fit#assign:current_log_likelihood {lead}
EM algorithms

## _DPGMMBase.converged_ {lead}
reset self.converged_ to False

## _DPGMMBase._fit#for:i in range(self.n_iter)/assign:curr_logprob, z {lead}
Expectation step

## _DPGMMBase._fit#for:i in range(self.n_iter)/if:prev_log_likelihood is not None {lead}
Check for convergence.

## _DPGMMBase._fit#for:i in range(self.n_iter)/call:self._do_mstep {lead}
Maximization step

## _DPGMMBase._fit#if:self.n_iter == 0/assign:z {lead}
Need to make sure that there is a z value to output
Output zeros because it was just a quick initialization

## DPGMM {doc}
Dirichlet Process Gaussian Mixture Models

    .. deprecated:: 0.18
        This class will be removed in 0.20.
        Use :class:`sklearn.mixture.BayesianGaussianMixture` with
        parameter ``weight_concentration_prior_type='dirichlet_process'``
        instead.

    

## VBGMM {doc}
Variational Inference for the Gaussian Mixture Model

    .. deprecated:: 0.18
        This class will be removed in 0.20.
        Use :class:`sklearn.mixture.BayesianGaussianMixture` with parameter
        ``weight_concentration_prior_type='dirichlet_distribution'`` instead.

    Variational inference for a Gaussian mixture model probability
    distribution. This class allows for easy and efficient inference
    of an approximate posterior distribution over the parameters of a
    Gaussian mixture model with a fixed number of components.

    Initialization is with normally-distributed means and identity
    covariance, for proper convergence.

    Read more in the :ref:`User Guide <bgmm>`.

    Parameters
    ----------
    n_components : int, default 1
        Number of mixture components.

    covariance_type : string, default 'diag'
        String describing the type of covariance parameters to
        use.  Must be one of 'spherical', 'tied', 'diag', 'full'.

    alpha : float, default 1
        Real number representing the concentration parameter of
        the dirichlet distribution. Intuitively, the higher the
        value of alpha the more likely the variational mixture of
        Gaussians model will use all components it can.

    tol : float, default 1e-3
        Convergence threshold.

    n_iter : int, default 10
        Maximum number of iterations to perform before convergence.

    params : string, default 'wmc'
        Controls which parameters are updated in the training
        process.  Can contain any combination of 'w' for weights,
        'm' for means, and 'c' for covars.

    init_params : string, default 'wmc'
        Controls which parameters are updated in the initialization
        process.  Can contain any combination of 'w' for weights,
        'm' for means, and 'c' for covars.  Defaults to 'wmc'.

    verbose : int, default 0
        Controls output verbosity.

    Attributes
    ----------
    covariance_type : string
        String describing the type of covariance parameters used by
        the DP-GMM.  Must be one of 'spherical', 'tied', 'diag', 'full'.

    n_features : int
        Dimensionality of the Gaussians.

    n_components : int (read-only)
        Number of mixture components.

    weights_ : array, shape (`n_components`,)
        Mixing weights for each mixture component.

    means_ : array, shape (`n_components`, `n_features`)
        Mean parameters for each mixture component.

    precs_ : array
        Precision (inverse covariance) parameters for each mixture
        component.  The shape depends on `covariance_type`::

            (`n_components`, 'n_features')                if 'spherical',
            (`n_features`, `n_features`)                  if 'tied',
            (`n_components`, `n_features`)                if 'diag',
            (`n_components`, `n_features`, `n_features`)  if 'full'

    converged_ : bool
        True when convergence was reached in fit(), False
        otherwise.

    See Also
    --------
    GMM : Finite Gaussian mixture model fit with EM
    DPGMM : Infinite Gaussian mixture model, using the dirichlet
        process, fit with a variational algorithm
    

## VBGMM._fit {doc}
Estimate model parameters with the variational algorithm.

        For a full derivation and description of the algorithm see
        doc/modules/dp-derivation.rst
        or
        http://scikit-learn.org/stable/modules/dp-derivation.html

        A initialization step is performed before entering the EM
        algorithm. If you want to avoid this step, set the keyword
        argument init_params to the empty string '' when creating
        the object. Likewise, if you just would like to do an
        initialization, set n_iter=0.

        Parameters
        ----------
        X : array_like, shape (n, n_features)
            List of n_features-dimensional data points.  Each row
            corresponds to a single data point.

        Returns
        -------
        responsibilities : array, shape (n_samples, n_components)
            Posterior probabilities of each mixture component for each
            observation.
        

## VBGMM.score_samples {doc}
Return the likelihood of the data under the model.

        Compute the bound on log probability of X under the model
        and return the posterior distribution (responsibilities) of
        each mixture component for each element of X.

        This is done by computing the parameters for the mean-field of
        z for each observation.

        Parameters
        ----------
        X : array_like, shape (n_samples, n_features)
            List of n_features-dimensional data points.  Each row
            corresponds to a single data point.

        Returns
        -------
        logprob : array_like, shape (n_samples,)
            Log probabilities of each data point in X
        responsibilities : array_like, shape (n_samples, n_components)
            Posterior probabilities of each mixture component for each
            observation
        

## VBGMM._monitor {doc}
Monitor the lower bound during iteration

        Debug method to help see exactly when it is failing to converge as
        expected.

        Note: this is very expensive and should not be used by default.
