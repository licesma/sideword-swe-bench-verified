---
style: plain
---

## <module> {doc}

============================================================
Empirical evaluation of the impact of k-means initialization
============================================================

Evaluate the ability of k-means initializations strategies to make
the algorithm convergence robust, as measured by the relative standard
deviation of the inertia of the clustering (i.e. the sum of squared
distances to the nearest cluster center).

The first plot shows the best inertia reached for each combination
of the model (``KMeans`` or ``MiniBatchKMeans``), and the init method
(``init="random"`` or ``init="kmeans++"``) for increasing values of the
``n_init`` parameter that controls the number of initializations.

The second plot demonstrates one single run of the ``MiniBatchKMeans``
estimator using a ``init="random"`` and ``n_init=1``. This run leads to
a bad convergence (local optimum), with estimated centers stuck
between ground truth clusters.

The dataset used for evaluation is a 2D grid of isotropic Gaussian
clusters widely spaced.



## <module>#import:numpy {lead}
Author: Olivier Grisel <olivier.grisel@ensta.org>
License: BSD 3 clause

## n_runs {lead}
Number of run (with randomly generated dataset) for each strategy so as
to be able to compute an estimate of the standard deviation

## n_init_range {lead}
k-means models can do several random inits so as to be able to trade
CPU time for convergence robustness

## n_samples_per_center {lead}
Datasets generation parameters

## <module>#call:plt.figure~1 {lead}
Part 1: Quantitative evaluation of various init methods

## <module>#assign:X, y {lead}
Part 2: Qualitative visual inspection of the convergence
