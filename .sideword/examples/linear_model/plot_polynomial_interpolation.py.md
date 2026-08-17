---
style: plain
---

## <module> {doc}

===================================
Polynomial and Spline interpolation
===================================

This example demonstrates how to approximate a function with polynomials up to
degree ``degree`` by using ridge regression. We show two different ways given
``n_samples`` of 1d points ``x_i``:

- :class:`~sklearn.preprocessing.PolynomialFeatures` generates all monomials
  up to ``degree``. This gives us the so called Vandermonde matrix with
  ``n_samples`` rows and ``degree + 1`` columns::

    [[1, x_0, x_0 ** 2, x_0 ** 3, ..., x_0 ** degree],
     [1, x_1, x_1 ** 2, x_1 ** 3, ..., x_1 ** degree],
     ...]

  Intuitively, this matrix can be interpreted as a matrix of pseudo features
  (the points raised to some power). The matrix is akin to (but different from)
  the matrix induced by a polynomial kernel.

- :class:`~sklearn.preprocessing.SplineTransformer` generates B-spline basis
  functions. A basis function of a B-spline is a piece-wise polynomial function
  of degree ``degree`` that is non-zero only between ``degree+1`` consecutive
  knots. Given ``n_knots`` number of knots, this results in matrix of
  ``n_samples`` rows and ``n_knots + degree - 1`` columns::

    [[basis_1(x_0), basis_2(x_0), ...],
     [basis_1(x_1), basis_2(x_1), ...],
     ...]

This example shows that these two transformers are well suited to model
non-linear effects with a linear model, using a pipeline to add non-linear
features. Kernel methods extend this idea and can induce very high (even
infinite) dimensional feature spaces.



## <module>#import:numpy {lead}
Author: Mathieu Blondel
        Jake Vanderplas
        Christian Lorentzen
        Malte Londschien
License: BSD 3 clause

## f {lead}
We start by defining a function that we intend to approximate and prepare
plotting it.

## f {doc}
Function to be approximated by polynomial interpolation.

## x_plot {lead}
whole range we want to plot

## x_train {lead}
To make it interesting, we only give a small subset of points to train on.

## X_train {lead}
create 2D-array versions of these arrays to feed to transformers

## lw {lead~1}
Now we are ready to create polynomial features and splines, fit on the
training points and show how well they interpolate.

## lw {lead~2}
plot function

## <module>#call:ax.scatter~1 {lead}
plot training points

## <module>#for:degree in [3, 4, 5] {lead}
polynomial features

## <module>#assign:model {lead}
B-spline with 4 + 3 - 1 = 6 basis functions

## <module>#assign:fig, axes {lead}
This shows nicely that higher degree polynomials can fit the data better. But
at the same time, too high powers can show unwanted oscillatory behaviour
and are particularly dangerous for extrapolation beyond the range of fitted
data. This is an advantage of B-splines. They usually fit the data as well as
polynomials and show very nice and smooth behaviour. They have also good
options to control the extrapolation, which defaults to continue with a
constant. Note that most often, you would rather increase the number of knots
but keep ``degree=3``.

In order to give more insights into the generated feature bases, we plot all
columns of both transformers separately.

## knots {lead}
plot knots of spline

## g {lead~1}
In the left plot, we recognize the lines corresponding to simple monomials
from ``x**0`` to ``x**3``. In the right figure, we see the six B-spline
basis functions of ``degree=3`` and also the four knot positions that were
chosen during ``fit``. Note that there are ``degree`` number of additional
knots each to the left and to the right of the fitted interval. These are
there for technical reasons, so we refrain from showing them. Every basis
function has local support and is continued as a constant beyond the fitted
range. This extrapolating behaviour could be changed by the argument
``extrapolation``.

## g {lead~2}
Periodic Splines
----------------
In the previous example we saw the limitations of polynomials and splines for
extrapolation beyond the range of the training observations. In some
settings, e.g. with seasonal effects, we expect a periodic continuation of
the underlying signal. Such effects can be modelled using periodic splines,
which have equal function value and equal derivatives at the first and last
knot. In the following case we show how periodic splines provide a better fit
both within and outside of the range of training data given the additional
information of periodicity. The splines period is the distance between
the first and last knot, which we specify manually.

Periodic splines can also be useful for naturally periodic features (such as
day of the year), as the smoothness at the boundary knots prevents a jump in
the transformed values (e.g. from Dec 31st to Jan 1st). For such naturally
periodic features or more generally features where the period is known, it is
advised to explicitly pass this information to the `SplineTransformer` by
setting the knots manually.

## g {doc}
Function to be approximated by periodic spline interpolation.

## x_plot_ext {lead}
Extend the test data into the future:
