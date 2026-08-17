---
style: plain
---

## <module> {doc}

=============================================================
Gaussian process regression (GPR) with noise-level estimation
=============================================================

This example shows the ability of the
:class:`~sklearn.gaussian_process.kernels.WhiteKernel` to estimate the noise
level in the data. Moreover, we show the importance of kernel hyperparameters
initialization.


## <module>#import:numpy {lead~1}
Authors: Jan Hendrik Metzen <jhm@informatik.uni-bremen.de>
         Guillaume Lemaitre <guillaume.lemaitre@inria.fr>
License: BSD 3 clause

## <module>#import:numpy {lead~2}
Data generation
---------------

We will work in a setting where `X` will contain a single feature. We create a
function that will generate the target to be predicted. We will add an
option to add some noise to the generated target.

## X {lead}
Let's have a look to the target generator where we will not add any noise to
observe the signal that we would like to predict.

## rng {lead}
The target is transforming the input `X` using a sine function. Now, we will
generate few noisy training samples. To illustrate the noise level, we will
plot the true signal together with the noisy training samples.

## <module>#import:sklearn.gaussian_process {lead}
Optimisation of kernel hyperparameters in GPR
---------------------------------------------

Now, we will create a
:class:`~sklearn.gaussian_process.GaussianProcessRegressor`
using an additive kernel adding a
:class:`~sklearn.gaussian_process.kernels.RBF` and
:class:`~sklearn.gaussian_process.kernels.WhiteKernel` kernels.
The :class:`~sklearn.gaussian_process.kernels.WhiteKernel` is a kernel that
will able to estimate the amount of noise present in the data while the
:class:`~sklearn.gaussian_process.kernels.RBF` will serve at fitting the
non-linearity between the data and the target.

However, we will show that the hyperparameter space contains several local
minima. It will highlights the importance of initial hyperparameter values.

We will create a model using a kernel with a high noise level and a large
length scale, which will explain all variations in the data by noise.

## <module>#assign:kernel~2 {lead}
We see that the optimum kernel found still have a high noise level and
an even larger length scale. Furthermore, we observe that the
model does not provide faithful predictions.

Now, we will initialize the
:class:`~sklearn.gaussian_process.kernels.RBF` with a
larger `length_scale` and the
:class:`~sklearn.gaussian_process.kernels.WhiteKernel`
with a smaller noise level lower bound.

## <module>#import:matplotlib.colors {lead}
First, we see that the model's predictions are more precise than the
previous model's: this new model is able to estimate the noise-free
functional relationship.

Looking at the kernel hyperparameters, we see that the best combination found
has a smaller noise level and shorter length scale than the first model.

We can inspect the Log-Marginal-Likelihood (LML) of
:class:`~sklearn.gaussian_process.GaussianProcessRegressor`
for different hyperparameters to get a sense of the local minima.

## <module> {post}
We see that there are two local minima that correspond to the combination
of hyperparameters previously found. Depending on the initial values for the
hyperparameters, the gradient-based optimization might converge whether or
not to the best model. It is thus important to repeat the optimization
several times for different initializations.
