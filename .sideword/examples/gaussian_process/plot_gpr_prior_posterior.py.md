---
style: numpy
---

## <module> {doc}

==========================================================================
Illustration of prior and posterior Gaussian process for different kernels
==========================================================================

This example illustrates the prior and posterior of a
:class:`~sklearn.gaussian_process.GaussianProcessRegressor` with different
kernels. Mean, standard deviation, and 5 samples are shown for both prior
and posterior distributions.

Here, we only give some illustration. To know more about kernels' formulation,
refer to the :ref:`User Guide <gp_kernels>`.



## <module>#import:matplotlib.pyplot {lead~1}
Authors: Jan Hendrik Metzen <jhm@informatik.uni-bremen.de>
         Guillaume Lemaitre <g.lemaitre58@gmail.com>
License: BSD 3 clause

## <module>#import:matplotlib.pyplot {lead~2}
Helper function
---------------

Before presenting each individual kernel available for Gaussian processes,
we will define an helper function allowing us plotting samples drawn from
the Gaussian process.

This function will take a
:class:`~sklearn.gaussian_process.GaussianProcessRegressor` model and will
drawn sample from the Gaussian process. If the model was not fit, the samples
are drawn from the prior distribution while after model fitting, the samples are
drawn from the posterior distribution.

## plot_gpr_samples {doc}
Plot samples drawn from the Gaussian process model.

    If the Gaussian process model is not trained then the drawn samples are
    drawn from the prior distribution. Otherwise, the samples are drawn from
    the posterior distribution. Be aware that a sample here corresponds to a
    function.

    Parameters
    ----------
    gpr_model : `GaussianProcessRegressor`
        A :class:`~sklearn.gaussian_process.GaussianProcessRegressor` model.
    n_samples : int
        The number of samples to draw from the Gaussian process distribution.
    ax : matplotlib axis
        The matplotlib axis where to plot the samples.
    

## rng {lead}
Dataset and Gaussian process generation
---------------------------------------
We will create a training dataset that we will use in the different sections.

## <module>#import:sklearn.gaussian_process {lead}
Kernel cookbook
---------------

In this section, we illustrate some samples drawn from the prior and posterior
distributions of the Gaussian process with different kernels.

Radial Basis Function kernel
............................

## <module>#call:plot_gpr_samples~1 {lead}
plot prior

## <module>#call:gpr.fit~1 {lead}
plot posterior

## <module>#import:sklearn.gaussian_process.kernels~2 {lead}
Rational Quadradtic kernel
..........................

## <module>#call:plot_gpr_samples~3 {lead}
plot prior

## <module>#call:gpr.fit~2 {lead}
plot posterior

## <module>#import:sklearn.gaussian_process.kernels~3 {lead}
Exp-Sine-Squared kernel
.......................

## <module>#call:plot_gpr_samples~5 {lead}
plot prior

## <module>#call:gpr.fit~3 {lead}
plot posterior

## <module>#import:sklearn.gaussian_process.kernels~4 {lead}
Dot-product kernel
..................

## <module>#call:plot_gpr_samples~7 {lead}
plot prior

## <module>#call:gpr.fit~4 {lead}
plot posterior

## <module>#import:sklearn.gaussian_process.kernels~5 {lead}
Matérn kernel
..............

## <module>#call:plot_gpr_samples~9 {lead}
plot prior

## <module>#call:gpr.fit~5 {lead}
plot posterior
