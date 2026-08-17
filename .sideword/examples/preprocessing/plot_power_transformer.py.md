---
style: plain
---

## <module> {doc}

==========================================================
Using PowerTransformer to apply the Box-Cox transformation
==========================================================

This example demonstrates the use of the Box-Cox transform through
:class:`preprocessing.PowerTransformer` to map data from various distributions
to a normal distribution.

Box-Cox is useful as a transformation in modeling problems where
homoscedasticity and normality are desired. Below are examples of Box-Cox
applied to six different probability distributions: Lognormal, Chi-squared,
Weibull, Gaussian, Uniform, and Bimodal.

Note that the transformation successfully maps the data to a normal
distribution when applied to certain datasets, but is ineffective with others.
This highlights the importance of visualizing the data before and after
transformation. Also note that while the standardize option is set to False for
the plot examples, by default, :class:`preprocessing.PowerTransformer` also
applies zero-mean, unit-variance standardization to the transformed outputs.


## <module>#import:numpy {lead}
Author: Eric Chang <ericchang2017@u.northwestern.edu>
License: BSD 3 clause

## X_lognormal {lead}
lognormal distribution

## df {lead}
chi-squared distribution

## a {lead}
weibull distribution

## loc {lead}
gaussian distribution

## X_uniform {lead}
uniform distribution

## <module>#assign:loc_a, loc_b {lead}
bimodal distribution

## distributions {lead}
create plots

## X {lead}
scale all distributions to the range [0, 10]

## X_trans {lead}
perform power transform
