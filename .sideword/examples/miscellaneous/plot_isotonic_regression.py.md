---
style: plain
---

## <module> {doc}

===================
Isotonic Regression
===================

An illustration of the isotonic regression on generated data (non-linear
monotonic trend with homoscedastic uniform noise).

The isotonic regression algorithm finds a non-decreasing approximation of a
function while minimizing the mean squared error on the training data. The
benefit of such a non-parametric model is that it does not assume any shape for
the target function besides monotonicity. For comparison a linear regression is
also presented.

The plot on the right-hand side shows the model prediction function that
results from the linear interpolation of thresholds points. The thresholds
points are a subset of the training input observations and their matching
target values are computed by the isotonic non-parametric fit.



## <module>#import:numpy {lead}
Author: Nelle Varoquaux <nelle.varoquaux@gmail.com>
        Alexandre Gramfort <alexandre.gramfort@inria.fr>
License: BSD

## ir {lead}
Fit IsotonicRegression and LinearRegression models:

## <module>#call:lr.fit/arg:x[:, np.newaxis]/item:: {trail}
x needs to be 2d for LinearRegression

## segments {lead}
Plot results:

## <module> {post}
Note that we explicitly passed `out_of_bounds="clip"` to the constructor of
`IsotonicRegression` to control the way the model extrapolates outside of the
range of data observed in the training set. This "clipping" extrapolation can
be seen on the plot of the decision function on the right-hand.
