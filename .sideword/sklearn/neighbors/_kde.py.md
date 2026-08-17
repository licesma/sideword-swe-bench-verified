---
style: numpy
---

## <module> {doc}

Kernel Density Estimation
-------------------------


## <module>#import:itertools {lead}
Author: Jake Vanderplas <jakevdp@cs.washington.edu>

## KernelDensity {lead}
TODO: implement a brute force version for testing purposes
TODO: create a density estimation base class?

## KernelDensity._choose_algorithm#if:algorithm == "auto" {lead}
given the algorithm string + metric string, choose the optimal
algorithm to compute the result.

## KernelDensity._choose_algorithm#if:algorithm == "auto"/if:metric in KDTree.valid_metrics {lead}
use KD Tree if possible

## KernelDensity._choose_algorithm#if:algorithm == "auto"/else {trail}
kd_tree or ball_tree

## KernelDensity.fit {doc}
Fit the Kernel Density model on the data.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            List of n_features-dimensional data points.  Each row
            corresponds to a single data point.

        y : None
            Ignored. This parameter exists only for compatibility with
            :class:`~sklearn.pipeline.Pipeline`.

        sample_weight : array-like of shape (n_samples,), default=None
            List of sample weights attached to the data X.

            .. versionadded:: 0.20

        Returns
        -------
        self : object
            Returns the instance itself.
        

## KernelDensity.score_samples {doc}
Compute the log-likelihood of each sample under the model.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            An array of points to query.  Last dimension should match dimension
            of training data (n_features).

        Returns
        -------
        density : ndarray of shape (n_samples,)
            Log-likelihood of each sample in `X`. These are normalized to be
            probability densities, so values will be low for high-dimensional
            data.
        

## KernelDensity.score_samples#assign:X {lead}
The returned density is normalized to the number of points.
For it to be a probability, we must scale it.  For this reason
we'll also scale atol.

## KernelDensity.score {doc}
Compute the total log-likelihood under the model.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            List of n_features-dimensional data points.  Each row
            corresponds to a single data point.

        y : None
            Ignored. This parameter exists only for compatibility with
            :class:`~sklearn.pipeline.Pipeline`.

        Returns
        -------
        logprob : float
            Total log-likelihood of the data in X. This is normalized to be a
            probability density, so the value will be low for high-dimensional
            data.
        

## KernelDensity.sample {doc}
Generate random samples from the model.

        Currently, this is implemented only for gaussian and tophat kernels.

        Parameters
        ----------
        n_samples : int, default=1
            Number of samples to generate.

        random_state : int, RandomState instance or None, default=None
            Determines random number generation used to generate
            random samples. Pass an int for reproducible results
            across multiple function calls.
            See :term:`Glossary <random_state>`.

        Returns
        -------
        X : array-like of shape (n_samples, n_features)
            List of samples.
        

## KernelDensity.sample#if:self.kernel not in ["gaussian", "tophat"] {lead}
TODO: implement sampling for other valid kernel shapes

## KernelDensity.sample#if:self.kernel == "gaussian"/elif:self.kernel == "tophat"/assign:dim {lead}
we first draw points from a d-dimensional normal distribution,
then use an incomplete gamma function to map them to a uniform
d-dimensional tophat distribution.
