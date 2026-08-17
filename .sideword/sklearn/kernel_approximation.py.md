---
style: numpy
---

## <module> {doc}

The :mod:`sklearn.kernel_approximation` module implements several
approximate kernel feature maps base on Fourier transforms.


## <module>#import:warnings {lead}
Author: Andreas Mueller <amueller@ais.uni-bonn.de>

License: BSD 3 clause

## RBFSampler.fit {doc}
Fit the model with X.

        Samples random projection according to n_features.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            Training data, where n_samples in the number of samples
            and n_features is the number of features.

        Returns
        -------
        self : object
            Returns the transformer.
        

## RBFSampler.transform {doc}
Apply the approximate feature map to X.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            New data, where n_samples in the number of samples
            and n_features is the number of features.

        Returns
        -------
        X_new : array-like, shape (n_samples, n_components)
        

## SkewedChi2Sampler.fit {doc}
Fit the model with X.

        Samples random projection according to n_features.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            Training data, where n_samples in the number of samples
            and n_features is the number of features.

        Returns
        -------
        self : object
            Returns the transformer.
        

## SkewedChi2Sampler.random_weights_ {lead}
transform by inverse CDF of sech

## SkewedChi2Sampler.transform {doc}
Apply the approximate feature map to X.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            New data, where n_samples in the number of samples
            and n_features is the number of features. All values of X must be
            strictly greater than "-skewedness".

        Returns
        -------
        X_new : array-like, shape (n_samples, n_components)
        

## AdditiveChi2Sampler.fit {doc}
Set the parameters

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            Training data, where n_samples in the number of samples
            and n_features is the number of features.

        Returns
        -------
        self : object
            Returns the transformer.
        

## AdditiveChi2Sampler.fit#if:self.sample_interval is None/if:self.sample_steps == 1 {lead}
See reference, figure 2 c)

## AdditiveChi2Sampler.transform {doc}
Apply approximate feature map to X.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape = (n_samples, n_features)

        Returns
        -------
        X_new : {array, sparse matrix}, \
               shape = (n_samples, n_features * (2*sample_steps + 1))
            Whether the return value is an array of sparse matrix depends on
            the type of the input X.
        

## AdditiveChi2Sampler.transform#if:((X.data if sparse else X) < 0).any() {lead}
check if X has negative values. Doesn't play well with np.log.

## AdditiveChi2Sampler.transform#if:((X.data if sparse else X) < 0).any() {post}
zeroth component
1/cosh = sech
cosh(0) = 1.0

## Nystroem.fit {doc}
Fit estimator to data.

        Samples a subset of training points, computes kernel
        on these and computes normalization matrix.

        Parameters
        ----------
        X : array-like, shape=(n_samples, n_feature)
            Training data.
        

## Nystroem.fit#if:self.n_components > n_samples {lead}
get basis vectors

## Nystroem.fit#if:self.n_components > n_samples/assign:n_components {lead}
XXX should we just bail?

## Nystroem.fit#assign:U, S, V {lead}
sqrt of kernel matrix on basis vectors

## Nystroem.transform {doc}
Apply feature map to X.

        Computes an approximate feature map using the kernel
        between some training points and X.

        Parameters
        ----------
        X : array-like, shape=(n_samples, n_features)
            Data to transform.

        Returns
        -------
        X_transformed : array, shape=(n_samples, n_components)
            Transformed data.
        
