---
style: plain
---

## <module> {doc}

=========================================================
Gaussian Processes regression: basic introductory example
=========================================================

A simple one-dimensional regression example computed in two different ways:

1. A noise-free case
2. A noisy case with known noise-level per datapoint

In both cases, the kernel's parameters are estimated using the maximum
likelihood principle.

The figures illustrate the interpolating property of the Gaussian Process model
as well as its probabilistic nature in the form of a pointwise 95% confidence
interval.

Note that `alpha` is a parameter to control the strength of the Tikhonov
regularization on the assumed training points' covariance matrix.


## <module>#import:numpy {lead~1}
Author: Vincent Dubourg <vincent.dubourg@gmail.com>
        Jake Vanderplas <vanderplas@astro.washington.edu>
        Jan Hendrik Metzen <jhm@informatik.uni-bremen.de>
        Guillaume Lemaitre <g.lemaitre58@gmail.com>
License: BSD 3 clause

## <module>#import:numpy {lead~2}
Dataset generation
------------------

We will start by generating a synthetic dataset. The true generative process
is defined as :math:`f(x) = x \sin(x)`.

## rng {lead}
We will use this dataset in the next experiment to illustrate how Gaussian
Process regression is working.

Example with noise-free target
------------------------------

In this first example, we will use the true generative process without
adding any noise. For training the Gaussian Process regression, we will only
select few samples.

## <module>#import:sklearn.gaussian_process {lead}
Now, we fit a Gaussian process on these few training data samples. We will
use a radial basis function (RBF) kernel and a constant parameter to fit the
amplitude.

## <module>#assign:mean_prediction, std_prediction~1 {lead}
After fitting our model, we see that the hyperparameters of the kernel have
been optimized. Now, we will use our kernel to compute the mean prediction
of the full dataset and plot the 95% confidence interval.

## noise_std {lead}
We see that for a prediction made on a data point close to the one from the
training set, the 95% confidence has a small amplitude. Whenever a sample
falls far from training data, our model's prediction is less accurate and the
model prediction is less precise (higher uncertainty).

Example with noisy targets
--------------------------

We can repeat a similar experiment adding an additional noise to the target
this time. It will allow seeing the effect of the noise on the fitted model.

We add some random Gaussian noise to the target with an arbitrary
standard deviation.

## <module>#assign:gaussian_process~2 {lead}
We create a similar Gaussian process model. In addition to the kernel, this
time, we specify the parameter `alpha` which can be interpreted as the
variance of a Gaussian noise.

## <module>#call:plt.plot~4 {lead}
Let's plot the mean prediction and the uncertainty region as before.

## <module> {post}
The noise affects the predictions close to the training samples: the
predictive uncertainty near to the training samples is larger because we
explicitly model a given level target noise independent of the input
variable.
