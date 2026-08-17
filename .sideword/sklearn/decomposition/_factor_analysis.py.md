---
style: numpy
---

## <module> {doc}
Factor Analysis.

A latent linear variable model.

FactorAnalysis is similar to probabilistic PCA implemented by PCA.score
While PCA assumes Gaussian noise with the same variance for each
feature, the FactorAnalysis model assumes different variances for
each of them.

This implementation is based on David Barber's Book,
Bayesian Reasoning and Machine Learning,
http://www.cs.ucl.ac.uk/staff/d.barber/brml,
Algorithm 21.1


## <module> {lead}
Author: Christian Osendorfer <osendorf@gmail.com>
        Alexandre Gramfort <alexandre.gramfort@inria.fr>
        Denis A. Engemann <denis-alexander.engemann@inria.fr>

## <module>#import:warnings {lead}
License: BSD3

## FactorAnalysis.fit {doc}
Fit the FactorAnalysis model to X using SVD based approach.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Training data.

        y : Ignored
            Ignored parameter.

        Returns
        -------
        self : object
            FactorAnalysis class instance.
        

## FactorAnalysis.fit#assign:nsqrt {lead}
some constant terms

## FactorAnalysis.fit#if:self.svd_method == "lapack" {lead}
we'll modify svd outputs to return unexplained variance
to allow for unified computation of loglikelihood

## FactorAnalysis.fit#if:self.svd_method == "lapack"/else {trail}
svd_method == "randomized"

## FactorAnalysis.fit#for:i in range(self.max_iter)/assign:sqrt_psi {lead}
SMALL helps numerics

## FactorAnalysis.fit#for:i in range(self.max_iter)/assign:W~1 {lead}
Use 'maximum' here to avoid sqrt problems.

## FactorAnalysis.fit#for:i in range(self.max_iter)/assign:ll~1 {lead}
loglikelihood

## FactorAnalysis.transform {doc}
Apply dimensionality reduction to X using the model.

        Compute the expected mean of the latent variables.
        See Barber, 21.2.33 (or Bishop, 12.66).

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Training data.

        Returns
        -------
        X_new : ndarray of shape (n_samples, n_components)
            The latent variables of X.
        

## FactorAnalysis.get_covariance {doc}
Compute data covariance with the FactorAnalysis model.

        ``cov = components_.T * components_ + diag(noise_variance)``

        Returns
        -------
        cov : ndarray of shape (n_features, n_features)
            Estimated covariance of data.
        

## FactorAnalysis.get_covariance#assign:cov.flat[:: len(cov) + 1] {trail}
modify diag inplace

## FactorAnalysis.get_precision {doc}
Compute data precision matrix with the FactorAnalysis model.

        Returns
        -------
        precision : ndarray of shape (n_features, n_features)
            Estimated precision of data.
        

## FactorAnalysis.get_precision#if:self.n_components == 0 {lead}
handle corner cases first

## FactorAnalysis.get_precision#assign:components_ {lead}
Get precision using matrix inversion lemma

## FactorAnalysis.score_samples {doc}
Compute the log-likelihood of each sample.

        Parameters
        ----------
        X : ndarray of shape (n_samples, n_features)
            The data.

        Returns
        -------
        ll : ndarray of shape (n_samples,)
            Log-likelihood of each sample under the current model.
        

## FactorAnalysis.score {doc}
Compute the average log-likelihood of the samples.

        Parameters
        ----------
        X : ndarray of shape (n_samples, n_features)
            The data.

        y : Ignored
            Ignored parameter.

        Returns
        -------
        ll : float
            Average log-likelihood of the samples under the current model.
        

## FactorAnalysis._rotate {doc}
Rotate the factor analysis solution.

## FactorAnalysis._rotate#return {lead}
note that tol is not exposed

## FactorAnalysis._n_features_out {doc}
Number of transformed output features.

## _ortho_rotation {doc}
Return rotated components.
