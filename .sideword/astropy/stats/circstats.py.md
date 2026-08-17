---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This module contains simple functions for dealing with circular statistics, for
instance, mean, variance, standard deviation, correlation coefficient, and so
on. This module also cover tests of uniformity, e.g., the Rayleigh and V tests.
The Maximum Likelihood Estimator for the Von Mises distribution along with the
Cramer-Rao Lower Bounds are also implemented. Almost all of the implementations
are based on reference [1]_, which is also the basis for the R package
'CircStats' [2]_.


## _components#if:weights is None {lead}
Utility function for computing the generalized rectangular components
of the circular data.

## _angle#assign:C, S {lead}
Utility function for computing the generalized sample mean angle

## _angle#assign:theta {lead}
theta will be an angle in the interval [-np.pi, np.pi)
[-180, 180)*u.deg in case data is a Quantity

## _length#assign:C, S {lead}
Utility function for computing the generalized sample length

## rayleightest#assign:tmp {lead}
see [3] and [4] for the formulae below

## vtest#assign:p_value {lead}
see reference [3]

## _A1inv#if:0 <= x < 0.53 {lead}
Approximation for _A1inv(x) according R Package 'CircStats'
See http://www.scienceasia.org/2012.38.n1/scias38_118.pdf, equation (4)
