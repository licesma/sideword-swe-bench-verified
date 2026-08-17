---
style: numpy
---

## <module> {doc}
Bayesian Gaussian Mixture Model.

## <module> {lead}
Author: Wei Xue <xuewei4d@gmail.com>
        Thierry Guillemot <thierry.guillemot.work@gmail.com>
License: BSD 3 clause

## _log_dirichlet_norm {doc}
Compute the log of the Dirichlet distribution normalization term.

    Parameters
    ----------
    dirichlet_concentration : array-like of shape (n_samples,)
        The parameters values of the Dirichlet distribution.

    Returns
    -------
    log_dirichlet_norm : float
        The log normalization of the Dirichlet distribution.
    

## _log_wishart_norm {doc}
Compute the log of the Wishart distribution normalization term.

    Parameters
    ----------
    degrees_of_freedom : array-like of shape (n_components,)
        The number of degrees of freedom on the covariance Wishart
        distributions.

    log_det_precision_chol : array-like of shape (n_components,)
         The determinant of the precision matrix for each component.

    n_features : int
        The number of features.

    Return
    ------
    log_wishart_norm : array-like of shape (n_components,)
        The log normalization of the Wishart distribution.
    

## _log_wishart_norm#return {lead}
To simplify the computation we have removed the np.log(np.pi) term

## BayesianGaussianMixture._check_parameters {doc}
Check that the parameters are well defined.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
        

## BayesianGaussianMixture._check_weights_parameters {doc}
Check the parameter of the Dirichlet distribution.

## BayesianGaussianMixture._check_means_parameters {doc}
Check the parameters of the Gaussian distribution.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
        

## BayesianGaussianMixture._check_precision_parameters {doc}
Check the prior parameters of the precision distribution.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
        

## BayesianGaussianMixture._checkcovariance_prior_parameter {doc}
Check the `covariance_prior_`.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
        

## BayesianGaussianMixture._checkcovariance_prior_parameter#if:self.covariance_prior is None/else {lead}
spherical case

## BayesianGaussianMixture._initialize {doc}
Initialization of the mixture parameters.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)

        resp : array-like of shape (n_samples, n_components)
        

## BayesianGaussianMixture._estimate_weights {doc}
Estimate the parameters of the Dirichlet distribution.

        Parameters
        ----------
        nk : array-like of shape (n_components,)
        

## BayesianGaussianMixture.weight_concentration_ {lead}
For dirichlet process weight_concentration will be a tuple
containing the two parameters of the beta distribution

## BayesianGaussianMixture._estimate_weights#if:self.weight_concentration_prior_type == "dirichlet_process"/else/assign:self.weight_concentration_ {lead}
case Variationnal Gaussian mixture with dirichlet distribution

## BayesianGaussianMixture._estimate_means {doc}
Estimate the parameters of the Gaussian distribution.

        Parameters
        ----------
        nk : array-like of shape (n_components,)

        xk : array-like of shape (n_components, n_features)
        

## BayesianGaussianMixture._estimate_precisions {doc}
Estimate the precisions parameters of the precision distribution.

        Parameters
        ----------
        nk : array-like of shape (n_components,)

        xk : array-like of shape (n_components, n_features)

        sk : array-like
            The shape depends of `covariance_type`:
            'full' : (n_components, n_features, n_features)
            'tied' : (n_features, n_features)
            'diag' : (n_components, n_features)
            'spherical' : (n_components,)
        

## BayesianGaussianMixture._estimate_wishart_full {doc}
Estimate the full Wishart distribution parameters.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)

        nk : array-like of shape (n_components,)

        xk : array-like of shape (n_components, n_features)

        sk : array-like of shape (n_components, n_features, n_features)
        

## BayesianGaussianMixture.degrees_of_freedom_ {lead}
Warning : in some Bishop book, there is a typo on the formula 10.63
`degrees_of_freedom_k = degrees_of_freedom_0 + Nk` is
the correct formula

## BayesianGaussianMixture._estimate_wishart_full#assign:self.covariances_~2 {lead}
Contrary to the original bishop book, we normalize the covariances

## BayesianGaussianMixture._estimate_wishart_tied {doc}
Estimate the tied Wishart distribution parameters.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)

        nk : array-like of shape (n_components,)

        xk : array-like of shape (n_components, n_features)

        sk : array-like of shape (n_features, n_features)
        

## BayesianGaussianMixture._estimate_wishart_tied#assign:self.degrees_of_freedom_ {lead}
Warning : in some Bishop book, there is a typo on the formula 10.63
`degrees_of_freedom_k = degrees_of_freedom_0 + Nk`
is the correct formula

## BayesianGaussianMixture._estimate_wishart_tied#assign:self.covariances_~2 {lead}
Contrary to the original bishop book, we normalize the covariances

## BayesianGaussianMixture._estimate_wishart_diag {doc}
Estimate the diag Wishart distribution parameters.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)

        nk : array-like of shape (n_components,)

        xk : array-like of shape (n_components, n_features)

        sk : array-like of shape (n_components, n_features)
        

## BayesianGaussianMixture._estimate_wishart_diag#assign:self.degrees_of_freedom_ {lead}
Warning : in some Bishop book, there is a typo on the formula 10.63
`degrees_of_freedom_k = degrees_of_freedom_0 + Nk`
is the correct formula

## BayesianGaussianMixture._estimate_wishart_diag#assign:self.covariances_~2 {lead}
Contrary to the original bishop book, we normalize the covariances

## BayesianGaussianMixture._estimate_wishart_spherical {doc}
Estimate the spherical Wishart distribution parameters.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)

        nk : array-like of shape (n_components,)

        xk : array-like of shape (n_components, n_features)

        sk : array-like of shape (n_components,)
        

## BayesianGaussianMixture._estimate_wishart_spherical#assign:self.degrees_of_freedom_ {lead}
Warning : in some Bishop book, there is a typo on the formula 10.63
`degrees_of_freedom_k = degrees_of_freedom_0 + Nk`
is the correct formula

## BayesianGaussianMixture._estimate_wishart_spherical#assign:self.covariances_~2 {lead}
Contrary to the original bishop book, we normalize the covariances

## BayesianGaussianMixture._m_step {doc}
M step.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)

        log_resp : array-like of shape (n_samples, n_components)
            Logarithm of the posterior probabilities (or responsibilities) of
            the point of each sample in X.
        

## BayesianGaussianMixture._estimate_log_weights#if:self.weight_concentration_prior_type == "dirichlet_process"/else/return {lead}
case Variationnal Gaussian mixture with dirichlet distribution

## BayesianGaussianMixture._estimate_log_prob#assign:log_gauss {lead}
We remove `n_features * np.log(self.degrees_of_freedom_)` because
the precision matrix is normalized

## BayesianGaussianMixture._compute_lower_bound {doc}
Estimate the lower bound of the model.

        The lower bound on the likelihood (of the training data with respect to
        the model) is used to detect the convergence and has to increase at
        each iteration.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)

        log_resp : array, shape (n_samples, n_components)
            Logarithm of the posterior probabilities (or responsibilities) of
            the point of each sample in X.

        log_prob_norm : float
            Logarithm of the probability of each sample in X.

        Returns
        -------
        lower_bound : float
        

## BayesianGaussianMixture._compute_lower_bound#assign:(n_features,) {lead}
Contrary to the original formula, we have done some simplification
and removed all the constant terms.

## BayesianGaussianMixture._compute_lower_bound#assign:log_det_precisions_chol {lead}
We removed `.5 * n_features * np.log(self.degrees_of_freedom_)`
because the precision matrix is normalized.

## BayesianGaussianMixture._set_parameters#if:self.weight_concentration_prior_type == "dirichlet_process" {lead}
Weights computation

## BayesianGaussianMixture._set_parameters#if:self.covariance_type == "full" {lead}
Precisions matrices computation
