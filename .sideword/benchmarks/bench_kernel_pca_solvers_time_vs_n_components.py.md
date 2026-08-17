---
style: plain
---

## <module> {doc}

=============================================================
Kernel PCA Solvers comparison benchmark: time vs n_components
=============================================================

This benchmark shows that the approximate solvers provided in Kernel PCA can
help significantly improve its execution speed when an approximate solution
(small `n_components`) is acceptable. In many real-world datasets a few
hundreds of principal components are indeed sufficient enough to capture the
underlying distribution.

Description:
------------
A fixed number of training (default: 2000) and test (default: 1000) samples
with 2 features is generated using the `make_circles` helper method.

KernelPCA models are trained on the training set with an increasing number of
principal components, between 1 and `max_n_compo` (default: 1999), with
`n_compo_grid_size` positions (default: 10). For each value of `n_components`
to try, KernelPCA models are trained for the various possible `eigen_solver`
values. The execution times are displayed in a plot at the end of the
experiment.

What you can observe:
---------------------
When the number of requested principal components is small, the dense solver
takes more time to complete, while the randomized method returns similar
results with shorter execution times.

Going further:
--------------
You can adjust `max_n_compo` and `n_compo_grid_size` if you wish to explore a
different range of values for `n_components`.

You can also set `arpack_all=True` to activate arpack solver for large number
of components (this takes more time).


## <module> {lead}
Authors: Sylvain MARIE, Schneider Electric

## <module>#assign:n_train, n_test {lead}
1- Design the Experiment
------------------------

## <module>#assign:n_train, n_test/item:2000 {trail}
the sample sizes to use

## max_n_compo {trail}
max n_components to try

## n_compo_grid_size {trail}
nb of positions in the grid to try

## n_compo_range {lead}
generate the grid

## n_iter {trail}
the number of times each experiment will be repeated

## arpack_all {trail}
set to True if you wish to run arpack for all n_compo

## n_features {lead}
2- Generate random data
-----------------------

## ref_time {lead}
3- Benchmark
------------
init

## <module>#for:j, n_components in enumerate(n_compo_range) {lead}
loop

## <module>#for:j, n_components in enumerate(n_compo_range)/call:print~2 {lead}
A- reference (dense)

## <module>#for:j, n_components in enumerate(n_compo_range)/if:arpack_all or n_components < 100 {lead}
B- arpack (for small number of components only, too slow otherwise)

## <module>#for:j, n_components in enumerate(n_compo_range)/if:arpack_all or n_components < 100/for:i in range(n_iter)/call:assert_array_almost_equal {lead}
check that the result is still correct despite the approx

## <module>#for:j, n_components in enumerate(n_compo_range)/call:print~3 {lead}
C- randomized

## <module>#for:j, n_components in enumerate(n_compo_range)/for:i in range(n_iter)~2/call:assert_array_almost_equal {lead}
check that the result is still correct despite the approximation

## avg_ref_time {lead}
Compute statistics for the 3 methods

## <module>#assign:fig, ax {lead}
4- Plots
--------

## <module>#call:ax.errorbar~1 {lead}
Display 1 plot with error bars per method

## <module>#call:ax.set_xscale {lead}
customize axes
