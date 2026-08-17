---
style: plain
---

## <module> {doc}

===================================
Compare cross decomposition methods
===================================

Simple usage of various cross decomposition algorithms:
- PLSCanonical
- PLSRegression, with multivariate response, a.k.a. PLS2
- PLSRegression, with univariate response, a.k.a. PLS1
- CCA

Given 2 multivariate covarying two-dimensional datasets, X, and Y,
PLS extracts the 'directions of covariance', i.e. the components of each
datasets that explain the most shared variance between both datasets.
This is apparent on the **scatterplot matrix** display: components 1 in
dataset X and dataset Y are maximally correlated (points lie around the
first diagonal). This is also true for components 2 in both dataset,
however, the correlation across datasets for different components is
weak: the point cloud is very spherical.


## n {lead}
\#############################################################################
Dataset based latent variables model

## l1 {lead}
2 latents vars:

## plsca {lead~1}
\#############################################################################
Canonical (symmetric) PLS

## plsca {lead~2}
Transform data
~~~~~~~~~~~~~~

## <module>#call:plt.figure {lead}
Scatter plot of scores
~~~~~~~~~~~~~~~~~~~~~~
1) On diagonal plot X vs Y scores on each components

## <module>#call:plt.subplot~3 {lead}
2) Off diagonal plot components 1 vs 2 for X and Y

## <module>#assign:n~2 {lead}
\#############################################################################
PLS regression, with multivariate response, a.k.a. PLS2

## <module>#assign:Y~2 {lead}
each Yj = 1*X1 + 2*X2 + noize

## <module>#call:print~8 {lead}
compare pls2.coef_ with B

## <module>#assign:n~3 {lead}
PLS regression, with univariate response, a.k.a. PLS1

## <module>#call:print~10 {lead}
note that the number of components exceeds 1 (the dimension of y)

## cca {lead}
\#############################################################################
CCA (PLS mode B with symmetric deflation)
