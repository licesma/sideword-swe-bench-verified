---
style: numpy
---

## <module> {doc}

Gaussian Mixture Models.

This implementation corresponds to frequentist (non-Bayesian) formulation
of Gaussian Mixture Models.


## <module>#import:time {lead~1}
Author: Ron Weiss <ronweiss@gmail.com>
        Fabian Pedregosa <fabian.pedregosa@inria.fr>
        Bertrand Thirion <bertrand.thirion@inria.fr>

## <module>#import:time {lead~2}
Important note for the deprecation cleaning of 0.20 :
All the functions and classes of this file have been deprecated in 0.18.
When you remove this file please also remove the related files
- 'sklearn/mixture/dpgmm.py'
- 'sklearn/mixture/test_dpgmm.py'
- 'sklearn/mixture/test_gmm.py'

## log_multivariate_normal_density {doc}
Compute the log probability under a multivariate Gaussian distribution.

    Parameters
    ----------
    X : array_like, shape (n_samples, n_features)
        List of n_features-dimensional data points. Each row corresponds to a
        single data point.

    means : array_like, shape (n_components, n_features)
        List of n_features-dimensional mean vectors for n_components Gaussians.
        Each row corresponds to a single mean vector.

    covars : array_like
        List of n_components covariance parameters for each Gaussian. The shape
        depends on `covariance_type`:
            (n_components, n_features)      if 'spherical',
            (n_features, n_features)    if 'tied',
            (n_components, n_features)    if 'diag',
            (n_components, n_features, n_features) if 'full'

    covariance_type : string
        Type of the covariance parameters.  Must be one of
        'spherical', 'tied', 'diag', 'full'.  Defaults to 'diag'.

    Returns
    -------
    lpr : array_like, shape (n_samples, n_components)
        Array containing the log probabilities of each data point in
        X under each of the n_components multivariate Gaussian distributions.
    

## sample_gaussian {doc}
Generate random samples from a Gaussian distribution.

    Parameters
    ----------
    mean : array_like, shape (n_features,)
        Mean of the distribution.

    covar : array_like
        Covariance of the distribution. The shape depends on `covariance_type`:
            scalar if 'spherical',
            (n_features) if 'diag',
            (n_features, n_features)  if 'tied', or 'full'

    covariance_type : string, optional
        Type of the covariance parameters. Must be one of
        'spherical', 'tied', 'diag', 'full'. Defaults to 'diag'.

    n_samples : int, optional
        Number of samples to generate. Defaults to 1.

    Returns
    -------
    X : array
        Randomly generated sample. The shape depends on `n_samples`:
        (n_features,) if `1`
        (n_features, n_samples) otherwise
    

## _sample_gaussian#if:covariance_type == 'spherical'/else/call:s.clip/arg:0 {trail}
get rid of tiny negatives

## _GMMBase._get_covars {doc}
Covariance parameters for each mixture component.

        The shape depends on ``cvtype``::

            (n_states, n_features)                if 'spherical',
            (n_features, n_features)              if 'tied',
            (n_states, n_features)                if 'diag',
            (n_states, n_features, n_features)    if 'full'

        

## _GMMBase._set_covars {doc}
Provide values for covariance.

## _GMMBase.score_samples {doc}
Return the per-sample likelihood of the data under the model.

        Compute the log probability of X under the model and
        return the posterior distribution (responsibilities) of each
        mixture component for each element of X.

        Parameters
        ----------
        X : array_like, shape (n_samples, n_features)
            List of n_features-dimensional data points. Each row
            corresponds to a single data point.

        Returns
        -------
        logprob : array_like, shape (n_samples,)
            Log probabilities of each data point in X.

        responsibilities : array_like, shape (n_samples, n_components)
            Posterior probabilities of each mixture component for each
            observation
        

## _GMMBase.score {doc}
Compute the log probability under the model.

        Parameters
        ----------
        X : array_like, shape (n_samples, n_features)
            List of n_features-dimensional data points. Each row
            corresponds to a single data point.

        Returns
        -------
        logprob : array_like, shape (n_samples,)
            Log probabilities of each data point in X
        

## _GMMBase.predict {doc}
Predict label for data.

        Parameters
        ----------
        X : array-like, shape = [n_samples, n_features]

        Returns
        -------
        C : array, shape = (n_samples,) component memberships
        

## _GMMBase.predict_proba {doc}
Predict posterior probability of data under each Gaussian
        in the model.

        Parameters
        ----------
        X : array-like, shape = [n_samples, n_features]

        Returns
        -------
        responsibilities : array-like, shape = (n_samples, n_components)
            Returns the probability of the sample for each Gaussian
            (state) in the model.
        

## _GMMBase.sample {doc}
Generate random samples from the model.

        Parameters
        ----------
        n_samples : int, optional
            Number of samples to generate. Defaults to 1.

        Returns
        -------
        X : array_like, shape (n_samples, n_features)
            List of samples
        

## _GMMBase.sample#assign:comps {lead}
decide which component to use for each sample

## _GMMBase.sample#for:comp in range(self.n_components) {lead}
for each component, generate all needed samples

## _GMMBase.sample#for:comp in range(self.n_components)/assign:comp_in_X {lead}
occurrences of current component in X

## _GMMBase.sample#for:comp in range(self.n_components)/assign:num_comp_in_X {lead}
number of those occurrences

## _GMMBase.fit_predict {doc}
Fit and then predict labels for data.

        Warning: Due to the final maximization step in the EM algorithm,
        with low iterations the prediction may not be 100%  accurate.

        .. versionadded:: 0.17
           *fit_predict* method in Gaussian Mixture Model.

        Parameters
        ----------
        X : array-like, shape = [n_samples, n_features]

        Returns
        -------
        C : array, shape = (n_samples,) component memberships
        

## _GMMBase._fit {doc}
Estimate model parameters with the EM algorithm.

        A initialization step is performed before entering the
        expectation-maximization (EM) algorithm. If you want to avoid
        this step, set the keyword argument init_params to the empty
        string '' when creating the GMM object. Likewise, if you would
        like just to do an initialization, set n_iter=0.

        Parameters
        ----------
        X : array_like, shape (n, n_features)
            List of n_features-dimensional data points. Each row
            corresponds to a single data point.

        Returns
        -------
        responsibilities : array, shape (n_samples, n_components)
            Posterior probabilities of each mixture component for each
            observation.
        

## _GMMBase._fit#assign:X {lead}
initialization step

## _GMMBase._fit#for:init in range(self.n_init)/assign:current_log_likelihood {lead}
EM algorithms

## _GMMBase.converged_ {lead}
reset self.converged_ to False

## _GMMBase._fit#for:init in range(self.n_init)/for:i in range(self.n_iter)/assign:log_likelihoods, responsibilities {lead}
Expectation step

## _GMMBase._fit#for:init in range(self.n_init)/for:i in range(self.n_iter)/if:prev_log_likelihood is not None {lead}
Check for convergence.

## _GMMBase._fit#for:init in range(self.n_init)/for:i in range(self.n_iter)/call:self._do_mstep {lead}
Maximization step

## _GMMBase._fit#for:init in range(self.n_init)/if:self.n_iter {lead}
if the results are better, keep it

## _GMMBase._fit#if:np.isneginf(max_log_prob) and self.n_iter {lead}
check the existence of an init param that was not subject to
likelihood computation issue.

## _GMMBase._fit#if:self.n_iter/else {trail}
self.n_iter == 0 occurs when using GMM within HMM

## _GMMBase._fit#if:self.n_iter/else/assign:responsibilities {lead}
Need to make sure that there are responsibilities to output
Output zeros because it was just a quick initialization

## _GMMBase.fit {doc}
Estimate model parameters with the EM algorithm.

        A initialization step is performed before entering the
        expectation-maximization (EM) algorithm. If you want to avoid
        this step, set the keyword argument init_params to the empty
        string '' when creating the GMM object. Likewise, if you would
        like just to do an initialization, set n_iter=0.

        Parameters
        ----------
        X : array_like, shape (n, n_features)
            List of n_features-dimensional data points.  Each row
            corresponds to a single data point.

        Returns
        -------
        self
        

## _GMMBase._do_mstep {doc}
Perform the Mstep of the EM algorithm and return the cluster weights.
        

## _GMMBase._n_parameters {doc}
Return the number of free parameters in the model.

## _GMMBase.bic {doc}
Bayesian information criterion for the current model fit
        and the proposed data.

        Parameters
        ----------
        X : array of shape(n_samples, n_dimensions)

        Returns
        -------
        bic : float (the lower the better)
        

## _GMMBase.aic {doc}
Akaike information criterion for the current model fit
        and the proposed data.

        Parameters
        ----------
        X : array of shape(n_samples, n_dimensions)

        Returns
        -------
        aic : float (the lower the better)
        

## GMM {doc}

    Legacy Gaussian Mixture Model

    .. deprecated:: 0.18
        This class will be removed in 0.20.
        Use :class:`sklearn.mixture.GaussianMixture` instead.

    

## _log_multivariate_normal_density_diag {lead}
\########################################################################
some helper routines
\########################################################################

## _log_multivariate_normal_density_diag {doc}
Compute Gaussian log-density at X for a diagonal model.

## _log_multivariate_normal_density_spherical {doc}
Compute Gaussian log-density at X for a spherical model.

## _log_multivariate_normal_density_tied {doc}
Compute Gaussian log-density at X for a tied model.

## _log_multivariate_normal_density_full {doc}
Log probability for full covariance matrices.

## _log_multivariate_normal_density_full#for:c, (mu, cv) in enumerate(zip(means, covars))/try/except:linalg.LinAlgError/try {lead}
The model is most probably stuck in a component with too
few observations, we need to reinitialize this components

## _validate_covars {doc}
Do basic checks on matrix covariance sizes and values.

## distribute_covar_matrix_to_match_covariance_type {doc}
Create all the covariance matrices from a given template.

## _covar_mstep_diag {doc}
Perform the covariance M step for diagonal cases.

## _covar_mstep_spherical {doc}
Perform the covariance M step for spherical cases.

## _covar_mstep_full {doc}
Perform the covariance M step for full cases.

## _covar_mstep_full#assign:n_features {lead}
Eq. 12 from K. Murphy, "Fitting a Conditional Linear Gaussian
Distribution"

## _covar_mstep_full#for:c in range(gmm.n_components)/with:np.errstate(under='ignore')/assign:avg_cv {lead}
Underflow Errors in doing post * X.T are  not important

## _covar_mstep_tied {doc}
Perform the covariance M step for tied cases.

## _covar_mstep_tied#assign:avg_X2 {lead}
Eq. 15 from K. Murphy, "Fitting a Conditional Linear Gaussian
Distribution"
