---
style: plain
---

## <module> {doc}

========================================================================
Illustration of Gaussian process classification (GPC) on the XOR dataset
========================================================================

This example illustrates GPC on XOR data. Compared are a stationary, isotropic
kernel (RBF) and a non-stationary kernel (DotProduct). On this particular
dataset, the DotProduct kernel obtains considerably better results because the
class-boundaries are linear and coincide with the coordinate axes. In general,
stationary kernels often obtain better results.



## <module>#import:numpy {lead}
Authors: Jan Hendrik Metzen <jhm@informatik.uni-bremen.de>

License: BSD 3 clause

## <module>#call:plt.figure {lead}
fit the model

## Z {lead}
plot the decision function for each datapoint on the grid
