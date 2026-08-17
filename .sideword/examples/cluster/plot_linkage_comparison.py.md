---
style: plain
---

## <module> {doc}

================================================================
Comparing different hierarchical linkage methods on toy datasets
================================================================

This example shows characteristics of different linkage
methods for hierarchical clustering on datasets that are
"interesting" but still in 2D.

The main observations to make are:

- single linkage is fast, and can perform well on
  non-globular data, but it performs poorly in the
  presence of noise.
- average and complete linkage perform well on
  cleanly separated globular clusters, but have mixed
  results otherwise.
- Ward is the most effective method for noisy data.

While these examples give some intuition about the
algorithms, this intuition might not apply to very high
dimensional data.


## n_samples {lead}
\#####################################################################
Generate datasets. We choose the size big enough to see the scalability
of the algorithms, but not too big to avoid too long running times

## random_state {lead}
Anisotropicly distributed data

## varied {lead}
blobs with varied variances

## <module>#call:plt.figure {lead~1}
\#####################################################################
Run the clustering and plot

## <module>#call:plt.figure {lead~2}
Set up cluster parameters

## params {lead}
update parameters with dataset-specific values

## X {lead}
normalize dataset for easier parameter selection

## ward {lead}
============
Create cluster objects
============

## <module>#for:i_dataset, (dataset, algo_params) in enumerate(datasets)/for:name, algorithm in clustering_algorithms/with:warnings.catch_warnings() {lead}
catch warnings related to kneighbors_graph
