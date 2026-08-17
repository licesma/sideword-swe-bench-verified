---
style: plain
---

## <module> {doc}

===================================
Simple 1D Kernel Density Estimation
===================================
This example uses the :class:`sklearn.neighbors.KernelDensity` class to
demonstrate the principles of Kernel Density Estimation in one dimension.

The first plot shows one of the problems with using histograms to visualize
the density of points in 1D. Intuitively, a histogram can be thought of as a
scheme in which a unit "block" is stacked above each point on a regular grid.
As the top two panels show, however, the choice of gridding for these blocks
can lead to wildly divergent ideas about the underlying shape of the density
distribution.  If we instead center each block on the point it represents, we
get the estimate shown in the bottom left panel.  This is a kernel density
estimation with a "top hat" kernel.  This idea can be generalized to other
kernel shapes: the bottom-right panel of the first figure shows a Gaussian
kernel density estimate over the same distribution.

Scikit-learn implements efficient kernel density estimation using either
a Ball Tree or KD Tree structure, through the
:class:`sklearn.neighbors.KernelDensity` estimator.  The available kernels
are shown in the second figure of this example.

The third figure compares kernel density estimates for a distribution of 100
samples in 1 dimension.  Though this example uses 1D distributions, kernel
density estimation is easily and efficiently extensible to higher dimensions
as well.


## <module>#import:numpy {lead}
Author: Jake Vanderplas <jakevdp@cs.washington.edu>


## <module>#if:LooseVersion(matplotlib.__version__) >= '2.1' {lead}
`normed` is being deprecated in favor of `density` in histograms

## <module>#call:np.random.seed~1 {lead}
----------------------------------------------------------------------
Plot the progression of histograms to kernels

## <module>#call:ax[0, 0].hist {lead}
histogram 1

## <module>#call:ax[0, 1].hist {lead}
histogram 2

## kde {lead}
tophat KDE

## <module>#assign:kde~2 {lead}
Gaussian KDE

## <module>#assign:X_plot~2 {lead}
----------------------------------------------------------------------
Plot all available kernels

## <module>#assign:N~2 {lead}
----------------------------------------------------------------------
Plot a 1D density example
