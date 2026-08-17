---
style: plain
---

## <module> {doc}

===========================
Random projection benchmark
===========================

Benchmarks for random projections.



## compute_time#assign:mu_second {trail}
number of microseconds in a second

## bench_scikit_transformer#assign:t_start~1 {lead}
start time

## bench_scikit_transformer#assign:time_to_fit {lead}
stop time

## bench_scikit_transformer#assign:t_start~2 {lead}
start time

## bench_scikit_transformer#assign:time_to_transform {lead}
stop time

## make_sparse_random_data {lead}
Make some random data with uniformly located non zero entries with
Gaussian distributed values

## op {lead}
\##########################################################################
Option parser
\##########################################################################

## n_nonzeros {lead}
\##########################################################################
Generate dataset
\##########################################################################

## transformers {lead}
\##########################################################################
Set transformer input
\##########################################################################

## gaussian_matrix_params {lead}
\##########################################################################
Set GaussianRandomProjection input

## sparse_matrix_params {lead}
\##########################################################################
Set SparseRandomProjection input

## time_fit {lead}
\##########################################################################
Perform benchmark
\##########################################################################

## <module>#if:__name__ == "__main__"/call:print~14 {lead}
\##########################################################################
Print results
\##########################################################################
