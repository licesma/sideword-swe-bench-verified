---
style: numpy
---

## <module> {doc}

Kernel Density Estimation
-------------------------


## <module> {lead}
Author: Jake Vanderplas <jakevdp@cs.washington.edu>

## KernelDensity {lead}
TODO: implement a brute force version for testing purposes
TODO: bandwidth estimation
TODO: create a density estimation base class?

## KernelDensity {doc}
Kernel Density Estimation

    Read more in the :ref:`User Guide <kernel_density>`.

    Parameters
    ----------
    bandwidth : float
        The bandwidth of the kernel.

    algorithm : string
        The tree algorithm to use.  Valid options are
        ['kd_tree'|'ball_tree'|'auto'].  Default is 'auto'.

    kernel : string
        The kernel to use.  Valid kernels are
        ['gaussian'|'tophat'|'epanechnikov'|'exponential'|'linear'|'cosine']
        Default is 'gaussian'.

    metric : string
        The distance metric to use.  Note that not all metrics are
        valid with all algorithms.  Refer to the documentation of
        :class:`BallTree` and :class:`KDTree` for a description of
        available algorithms.  Note that the normalization of the density
        output is correct only for the Euclidean distance metric. Default
        is 'euclidean'.

    atol : float
        The desired absolute tolerance of the result.  A larger tolerance will
        generally lead to faster execution. Default is 0.

    rtol : float
        The desired relative tolerance of the result.  A larger tolerance will
        generally lead to faster execution.  Default is 1E-8.

    breadth_first : boolean
        If true (default), use a breadth-first approach to the problem.
        Otherwise use a depth-first approach.

    leaf_size : int
        Specify the leaf size of the underlying tree.  See :class:`BallTree`
        or :class:`KDTree` for details.  Default is 40.

    metric_params : dict
        Additional parameters to be passed to the tree for use with the
        metric.  For more information, see the documentation of
        :class:`BallTree` or :class:`KDTree`.
    

## KernelDensity.__init__#call:self._choose_algorithm {lead}
run the choose algorithm code so that exceptions will happen here
we're using clone() in the GenerativeBayes classifier,
so we can't do this kind of logic in __init__

## KernelDensity._choose_algorithm#if:algorithm == 'auto' {lead}
given the algorithm string + metric string, choose the optimal
algorithm to compute the result.

## KernelDensity._choose_algorithm#if:algorithm == 'auto'/if:metric in KDTree.valid_metrics {lead}
use KD Tree if possible

## KernelDensity.fit {doc}
Fit the Kernel Density model on the data.

        Parameters
        ----------
        X : array_like, shape (n_samples, n_features)
            List of n_features-dimensional data points.  Each row
            corresponds to a single data point.
        sample_weight : array_like, shape (n_samples,), optional
            List of sample weights attached to the data X.
        

## KernelDensity.score_samples {doc}
Evaluate the density model on the data.

        Parameters
        ----------
        X : array_like, shape (n_samples, n_features)
            An array of points to query.  Last dimension should match dimension
            of training data (n_features).

        Returns
        -------
        density : ndarray, shape (n_samples,)
            The array of log(density) evaluations. These are normalized to be
            probability densities, so values will be low for high-dimensional
            data.
        

## KernelDensity.score_samples#assign:X {lead}
The returned density is normalized to the number of points.
For it to be a probability, we must scale it.  For this reason
we'll also scale atol.

## KernelDensity.score {doc}
Compute the total log probability density under the model.

        Parameters
        ----------
        X : array_like, shape (n_samples, n_features)
            List of n_features-dimensional data points.  Each row
            corresponds to a single data point.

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
        n_samples : int, optional
            Number of samples to generate. Defaults to 1.

        random_state : int, RandomState instance or None. default to None
            If int, random_state is the seed used by the random number
            generator; If RandomState instance, random_state is the random
            number generator; If None, the random number generator is the
            RandomState instance used by `np.random`.

        Returns
        -------
        X : array_like, shape (n_samples, n_features)
            List of samples.
        

## KernelDensity.sample#if:self.kernel not in ['gaussian', 'tophat'] {lead}
TODO: implement sampling for other valid kernel shapes

## KernelDensity.sample#if:self.kernel == 'gaussian'/elif:self.kernel == 'tophat'/assign:dim {lead}
we first draw points from a d-dimensional normal distribution,
then use an incomplete gamma function to map them to a uniform
d-dimensional tophat distribution.
