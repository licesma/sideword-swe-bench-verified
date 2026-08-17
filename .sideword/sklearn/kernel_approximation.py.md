---
style: numpy
---

## <module> {doc}

The :mod:`sklearn.kernel_approximation` module implements several
approximate kernel feature maps based on Fourier transforms and Count Sketches.


## <module> {lead}
Author: Andreas Mueller <amueller@ais.uni-bonn.de>
        Daniel Lopez-Sanchez (TensorSketch) <lope@usal.es>

## <module>#import:numbers {lead}
License: BSD 3 clause

## <module>#try/except:ImportError {trail}
scipy < 1.4

## PolynomialCountSketch.fit {doc}
Fit the model with X.

        Initializes the internal variables. The method needs no information
        about the distribution of data, so we only care about n_features in X.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training data, where `n_samples` is the number of samples
            and `n_features` is the number of features.

        y : array-like of shape (n_samples,) or (n_samples, n_outputs), \
                default=None
            Target values (None for unsupervised transformations).

        Returns
        -------
        self : object
            Returns the instance itself.
        

## PolynomialCountSketch.transform {doc}
Generate the feature map approximation for X.

        Parameters
        ----------
        X : {array-like}, shape (n_samples, n_features)
            New data, where `n_samples` is the number of samples
            and `n_features` is the number of features.

        Returns
        -------
        X_new : array-like, shape (n_samples, n_components)
            Returns the instance itself.
        

## PolynomialCountSketch.transform#assign:count_sketches_fft {lead}
For each same, compute a count sketch of phi(x) using the polynomial
multiplication (via FFT) of p count sketches of x.

## RBFSampler.fit {doc}
Fit the model with X.

        Samples random projection according to n_features.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            Training data, where `n_samples` is the number of samples
            and `n_features` is the number of features.

        y : array-like, shape (n_samples,) or (n_samples, n_outputs), \
                default=None
            Target values (None for unsupervised transformations).

        Returns
        -------
        self : object
            Returns the instance itself.
        

## RBFSampler.fit#if:self.gamma == "scale"/assign:X_var {lead}
var = E[X^2] - E[X]^2 if sparse

## RBFSampler.fit#if:X.dtype == np.float32/assign:self.random_weights_ {lead}
Setting the data type of the fitted attribute will ensure the
output data type during `transform`.

## RBFSampler.transform {doc}
Apply the approximate feature map to X.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            New data, where `n_samples` is the number of samples
            and `n_features` is the number of features.

        Returns
        -------
        X_new : array-like, shape (n_samples, n_components)
            Returns the instance itself.
        

## SkewedChi2Sampler.fit {doc}
Fit the model with X.

        Samples random projection according to n_features.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            Training data, where `n_samples` is the number of samples
            and `n_features` is the number of features.

        y : array-like, shape (n_samples,) or (n_samples, n_outputs), \
                default=None
            Target values (None for unsupervised transformations).

        Returns
        -------
        self : object
            Returns the instance itself.
        

## SkewedChi2Sampler.random_weights_ {lead}
transform by inverse CDF of sech

## SkewedChi2Sampler.fit#if:X.dtype == np.float32/assign:self.random_weights_ {lead}
Setting the data type of the fitted attribute will ensure the
output data type during `transform`.

## SkewedChi2Sampler.transform {doc}
Apply the approximate feature map to X.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            New data, where `n_samples` is the number of samples
            and `n_features` is the number of features. All values of X must be
            strictly greater than "-skewedness".

        Returns
        -------
        X_new : array-like, shape (n_samples, n_components)
            Returns the instance itself.
        

## AdditiveChi2Sampler.fit {doc}
Only validates estimator's parameters.

        This method allows to: (i) validate the estimator's parameters and
        (ii) be consistent with the scikit-learn transformer API.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            Training data, where `n_samples` is the number of samples
            and `n_features` is the number of features.

        y : array-like, shape (n_samples,) or (n_samples, n_outputs), \
                default=None
            Target values (None for unsupervised transformations).

        Returns
        -------
        self : object
            Returns the transformer.
        

## AdditiveChi2Sampler.fit#if:self.sample_interval is None {lead}
TODO(1.5): remove the setting of _sample_interval from fit

## AdditiveChi2Sampler.fit#if:self.sample_interval is None/if:self.sample_steps == 1 {lead}
See figure 2 c) of "Efficient additive kernels via explicit feature maps"
<http://www.robots.ox.ac.uk/~vedaldi/assets/pubs/vedaldi11efficient.pdf>
A. Vedaldi and A. Zisserman, Pattern Analysis and Machine Intelligence,
2011

## AdditiveChi2Sampler.sample_interval_#decorator:deprecated {lead}
TODO(1.5): remove

## AdditiveChi2Sampler.transform {doc}
Apply approximate feature map to X.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            Training data, where `n_samples` is the number of samples
            and `n_features` is the number of features.

        Returns
        -------
        X_new : {ndarray, sparse matrix}, \
               shape = (n_samples, n_features * (2*sample_steps - 1))
            Whether the return value is an array or sparse matrix depends on
            the type of the input X.
        

## AdditiveChi2Sampler.transform#if:hasattr(self, "_sample_interval")/assign:sample_interval {lead}
TODO(1.5): remove this branch

## AdditiveChi2Sampler.transform#if:hasattr(self, "_sample_interval")/else/if:self.sample_interval is None/if:self.sample_steps == 1 {lead~1}
<http://www.robots.ox.ac.uk/~vedaldi/assets/pubs/vedaldi11efficient.pdf>

## AdditiveChi2Sampler.transform#if:hasattr(self, "_sample_interval")/else/if:self.sample_interval is None/if:self.sample_steps == 1 {lead~2}
2011

## AdditiveChi2Sampler.transform#assign:transf {lead}
zeroth component
1/cosh = sech
cosh(0) = 1.0

## AdditiveChi2Sampler.get_feature_names_out {doc}
Get output feature names for transformation.

        Parameters
        ----------
        input_features : array-like of str or None, default=None
            Only used to validate feature names with the names seen in :meth:`fit`.

        Returns
        -------
        feature_names_out : ndarray of str objects
            Transformed feature names.
        

## Nystroem.fit {doc}
Fit estimator to data.

        Samples a subset of training points, computes kernel
        on these and computes normalization matrix.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            Training data, where `n_samples` is the number of samples
            and `n_features` is the number of features.

        y : array-like, shape (n_samples,) or (n_samples, n_outputs), \
                default=None
            Target values (None for unsupervised transformations).

        Returns
        -------
        self : object
            Returns the instance itself.
        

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
        X : array-like of shape (n_samples, n_features)
            Data to transform.

        Returns
        -------
        X_transformed : ndarray of shape (n_samples, n_components)
            Transformed data.
        
