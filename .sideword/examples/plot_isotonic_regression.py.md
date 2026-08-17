---
style: plain
---

## <module> {doc}

===================
Isotonic Regression
===================

An illustration of the isotonic regression on generated data. The
isotonic regression finds a non-decreasing approximation of a function
while minimizing the mean squared error on the training data. The benefit
of such a model is that it does not assume any form for the target
function such as linearity. For comparison a linear regression is also
presented.



## <module>#import:numpy {lead}
Author: Nelle Varoquaux <nelle.varoquaux@gmail.com>
        Alexandre Gramfort <alexandre.gramfort@inria.fr>
License: BSD

## ir {lead}
\#############################################################################
Fit IsotonicRegression and LinearRegression models

## <module>#call:lr.fit/arg:x[:, np.newaxis]/item:: {trail}
x needs to be 2d for LinearRegression

## segments {lead}
\#############################################################################
Plot result
