---
style: plain
---

## <module> {doc}

==========================================================
Comparison of kernel ridge and Gaussian process regression
==========================================================

This example illustrates differences between a kernel ridge regression and a
Gaussian process regression.

Both kernel ridge regression and Gaussian process regression are using a
so-called "kernel trick" to make their models expressive enough to fit
the training data. However, the machine learning problems solved by the two
methods are drastically different.

Kernel ridge regression will find the target function that minimizes a loss
function (the mean squared error).

Instead of finding a single target function, the Gaussian process regression
employs a probabilistic approach : a Gaussian posterior distribution over
target functions is defined based on the Bayes' theorem, Thus prior
probabilities on target functions are being combined with a likelihood function
defined by the observed training data to provide estimates of the posterior
distributions.

We will illustrate these differences with an example and we will also focus on
tuning the kernel hyperparameters.


## <module>#import:numpy {lead~1}
Authors: Jan Hendrik Metzen <jhm@informatik.uni-bremen.de>
         Guillaume Lemaitre <g.lemaitre58@gmail.com>
License: BSD 3 clause

## <module>#import:numpy {lead~2}
Generating a dataset
--------------------

We create a synthetic dataset. The true generative process will take a 1-D
vector and compute its sine. Note that the period of this sine is thus
:math:`2 \pi`. We will reuse this information later in this example.

## training_sample_indices {lead}
Now, we can imagine a scenario where we get observations from this true
process. However, we will add some challenges:

- the measurements will be noisy;
- only samples from the beginning of the signal will be available.

## <module>#import:matplotlib.pyplot {lead}
Let's plot the true signal and the noisy measurements available for training.

## <module>#import:sklearn.linear_model {lead}
Limitations of a simple linear model
------------------------------------

First, we would like to highlight the limitations of a linear model given
our dataset. We fit a :class:`~sklearn.linear_model.Ridge` and check the
predictions of this model on our dataset.

## <module>#import:time {lead}
Such a ridge regressor underfits data since it is not expressive enough.

Kernel methods: kernel ridge and Gaussian process
-------------------------------------------------

Kernel ridge
............

We can make the previous linear model more expressive by using a so-called
kernel. A kernel is an embedding from the original feature space to another
one. Simply put, it is used to map our original data into a newer and more
complex feature space. This new space is explicitly defined by the choice of
kernel.

In our case, we know that the true generative process is a periodic function.
We can use a :class:`~sklearn.gaussian_process.kernels.ExpSineSquared` kernel
which allows recovering the periodicity. The class
:class:`~sklearn.kernel_ridge.KernelRidge` will accept such a kernel.

Using this model together with a kernel is equivalent to embed the data
using the mapping function of the kernel and then apply a ridge regression.
In practice, the data are not mapped explicitly; instead the dot product
between samples in the higher dimensional feature space is computed using the
"kernel trick".

Thus, let's use such a :class:`~sklearn.kernel_ridge.KernelRidge`.

## <module>#expr:kernel_ridge.kernel {lead}
This fitted model is not accurate. Indeed, we did not set the parameters of
the kernel and instead used the default ones. We can inspect them.

## <module>#import:sklearn.model_selection {lead}
Our kernel has two parameters: the length-scale and the periodicity. For our
dataset, we use `sin` as the generative process, implying a
:math:`2 \pi`-periodicity for the signal. The default value of the parameter
being :math:`1`, it explains the high frequency observed in the predictions of
our model.
Similar conclusions could be drawn with the length-scale parameter. Thus, it
tell us that the kernel parameters need to be tuned. We will use a randomized
search to tune the different parameters the kernel ridge model: the `alpha`
parameter and the kernel parameters.

## <module>#expr:kernel_ridge_tuned.best_params_ {lead}
Fitting the model is now more computationally expensive since we have to try
several combinations of hyperparameters. We can have a look at the
hyperparameters found to get some intuitions.

## <module>#assign:start_time~3 {lead}
Looking at the best parameters, we see that they are different from the
defaults. We also see that the periodicity is closer to the expected value:
:math:`2 \pi`. We can now inspect the predictions of our tuned kernel ridge.

## <module>#import:sklearn.gaussian_process {lead}
We get a much more accurate model. We still observe some errors mainly due to
the noise added to the dataset.

Gaussian process regression
...........................

Now, we will use a
:class:`~sklearn.gaussian_process.GaussianProcessRegressor` to fit the same
dataset. When training a Gaussian process, the hyperparameters of the kernel
are optimized during the fitting process. There is no need for an external
hyperparameter search. Here, we create a slightly more complex kernel than
for the kernel ridge regressor: we add a
:class:`~sklearn.gaussian_process.kernels.WhiteKernel` that is used to
estimate the noise in the dataset.

## <module>#expr:gaussian_process.kernel_ {lead}
The computation cost of training a Gaussian process is much less than the
kernel ridge that uses a randomized search. We can check the parameters of
the kernels that we computed.

## <module>#assign:start_time~5 {lead}
Indeed, we see that the parameters have been optimized. Looking at the
`periodicity` parameter, we see that we found a period close to the
theoretical value :math:`2 \pi`. We can have a look now at the predictions of
our model.

## <module>#call:plt.plot~9 {lead}
Plot the predictions of the kernel ridge

## <module>#call:plt.plot~10 {lead}
Plot the predictions of the gaussian process regressor

## <module>#import:sklearn.gaussian_process.kernels~3 {lead}
We observe that the results of the kernel ridge and the Gaussian process
regressor are close. However, the Gaussian process regressor also provide
an uncertainty information that is not available with a kernel ridge.
Due to the probabilistic formulation of the target functions, the
Gaussian process can output the standard deviation (or the covariance)
together with the mean predictions of the target functions.

However, it comes at a cost: the time to compute the predictions is higher
with a Gaussian process.

Final conclusion
----------------

We can give a final word regarding the possibility of the two models to
extrapolate. Indeed, we only provided the beginning of the signal as a
training set. Using a periodic kernel forces our model to repeat the pattern
found on the training set. Using this kernel information together with the
capacity of the both models to extrapolate, we observe that the models will
continue to predict the sine pattern.

Gaussian process allows to combine kernels together. Thus, we could associate
the exponential sine squared kernel together with a radial basis function
kernel.

## <module>#call:plt.plot~12 {lead}
Plot the predictions of the kernel ridge

## <module>#call:plt.plot~13 {lead}
Plot the predictions of the gaussian process regressor

## <module> {post}
The effect of using a radial basis function kernel will attenuate the
periodicity effect once that no sample are available in the training.
As testing samples get further away from the training ones, predictions
are converging towards their mean and their standard deviation
also increases.
