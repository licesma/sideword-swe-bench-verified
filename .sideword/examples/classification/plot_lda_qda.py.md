---
style: plain
---

## <module> {doc}

====================================================================
Linear and Quadratic Discriminant Analysis with covariance ellipsoid
====================================================================

This example plots the covariance ellipsoids of each class and
decision boundary learned by LDA and QDA. The ellipsoids display
the double standard deviation for each class. With LDA, the
standard deviation is the same for all the classes, while each
class has its own standard deviation with QDA.



## <module>#import:matplotlib.pyplot {lead}
Colormap
--------

## <module>#import:numpy {lead}
Datasets generation functions
-----------------------------

## dataset_fixed_cov {doc}
Generate 2 Gaussians samples with the same covariance matrix

## dataset_cov {doc}
Generate 2 Gaussians samples with different covariance matrices

## <module>#import:scipy {lead}
Plot functions
--------------

## plot_data#assign:tp {trail}
True Positive

## plot_data#call:plt.scatter~1 {lead}
class 0: dots

## plot_data#call:plt.scatter~2/arg:X0_fp[:, 0]/item:: {trail}
dark red

## plot_data#call:plt.scatter~3 {lead}
class 1: dots

## plot_data#call:plt.scatter~4 {trail}
dark blue

## plot_data#assign:nx, ny {lead}
class 0 and 1 : areas

## plot_data#call:plt.plot~1 {lead}
means

## plot_ellipse#assign:angle~2 {trail}
convert to degrees

## plot_ellipse#assign:ell {lead}
filled Gaussian at 2 standard deviation

## <module>#call:plt.figure {lead}
Plot
----

## lda {lead}
Linear Discriminant Analysis

## qda {lead}
Quadratic Discriminant Analysis
