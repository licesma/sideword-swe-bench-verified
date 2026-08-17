---
style: plain
---

## <module> {doc}

==========================================================
Kernel PCA Solvers comparison benchmark: time vs n_samples
==========================================================

This benchmark shows that the approximate solvers provided in Kernel PCA can
help significantly improve its execution speed when an approximate solution
(small `n_components`) is acceptable. In many real-world datasets the number of
samples is very large, but a few hundreds of principal components are
sufficient enough to capture the underlying distribution.

Description:
------------
An increasing number of examples is used to train a KernelPCA, between
`min_n_samples` (default: 101) and `max_n_samples` (default: 4000) with
`n_samples_grid_size` positions (default: 4). Samples have 2 features, and are
generated using `make_circles`. For each training sample size, KernelPCA models
are trained for the various possible `eigen_solver` values. All of them are
trained to obtain `n_components` principal components (default: 100). The
execution times are displayed in a plot at the end of the experiment.

What you can observe:
---------------------
When the number of samples provided gets large, the dense solver takes a lot
of time to complete, while the randomized method returns similar results in
much shorter execution times.

Going further:
--------------
You can increase `max_n_samples` and `nb_n_samples_to_try` if you wish to
explore a wider range of values for `n_samples`.

You can also set `include_arpack=True` to add this other solver in the
experiments (much slower).

Finally you can have a look at the second example of this series, "Kernel PCA
Solvers comparison benchmark: time vs n_components", where this time the number
of examples is fixed, and the desired number of components varies.


## <module> {lead}
Author: Sylvain MARIE, Schneider Electric

## <module>#assign:min_n_samples, max_n_samples {lead}
1- Design the Experiment
------------------------

## <module>#assign:min_n_samples, max_n_samples/item:101 {trail}
min and max n_samples to try

## n_samples_grid_size {trail}
nb of positions in the grid to try

## n_samples_range {lead}
generate the grid

## n_components {trail}
the number of principal components we want to use

## n_iter {trail}
the number of times each experiment will be repeated

## include_arpack {trail}
set this to True to include arpack solver (slower)

## n_features {lead}
2- Generate random data
-----------------------

## ref_time {lead}
3- Benchmark
------------
init

## <module>#for:j, n_samples in enumerate(n_samples_range) {lead}
loop

## <module>#for:j, n_samples in enumerate(n_samples_range)/call:print~2 {lead}
A- reference (dense)

## <module>#for:j, n_samples in enumerate(n_samples_range)/if:include_arpack {lead}
B- arpack

## <module>#for:j, n_samples in enumerate(n_samples_range)/if:include_arpack/for:i in range(n_iter)/call:assert_array_almost_equal {lead}
check that the result is still correct despite the approx

## <module>#for:j, n_samples in enumerate(n_samples_range)/call:print~3 {lead}
C- randomized

## <module>#for:j, n_samples in enumerate(n_samples_range)/for:i in range(n_iter)~2/call:assert_array_almost_equal {lead}
check that the result is still correct despite the approximation

## avg_ref_time {lead}
Compute statistics for the 3 methods

## <module>#assign:fig, ax {lead}
4- Plots
--------

## <module>#call:ax.errorbar~1 {lead}
Display 1 plot with error bars per method

## <module>#call:ax.set_xlim {lead}
customize axes
