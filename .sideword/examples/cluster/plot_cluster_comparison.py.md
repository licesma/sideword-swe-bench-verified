---
style: plain
---

## <module> {doc}

=========================================================
Comparing different clustering algorithms on toy datasets
=========================================================

This example shows characteristics of different
clustering algorithms on datasets that are "interesting"
but still in 2D. With the exception of the last dataset,
the parameters of each of these dataset-algorithm pairs
has been tuned to produce good clustering results. Some
algorithms are more sensitive to parameter values than
others.

The last dataset is an example of a 'null' situation for
clustering: the data is homogeneous, and there is no good
clustering. For this example, the null dataset uses the
same parameters as the dataset in the row above it, which
represents a mismatch in the parameter values and the
data structure.

While these examples give some intuition about the
algorithms, this intuition might not apply to very high
dimensional data.



## n_samples {lead}
============
Generate datasets. We choose the size big enough to see the scalability
of the algorithms, but not too big to avoid too long running times
============

## random_state {lead}
Anisotropicly distributed data

## varied {lead}
blobs with varied variances

## <module>#call:plt.figure {lead}
============
Set up cluster parameters
============

## params {lead}
update parameters with dataset-specific values

## X {lead}
normalize dataset for easier parameter selection

## bandwidth {lead}
estimate bandwidth for mean shift

## connectivity {lead}
connectivity matrix for structured Ward

## <module>#for:i_dataset, (dataset, algo_params) in enumerate(datasets)/assign:connectivity~2 {lead}
make connectivity symmetric

## ms {lead}
============
Create cluster objects
============

## <module>#for:i_dataset, (dataset, algo_params) in enumerate(datasets)/for:name, algorithm in clustering_algorithms/with:warnings.catch_warnings() {lead}
catch warnings related to kneighbors_graph

## <module>#for:i_dataset, (dataset, algo_params) in enumerate(datasets)/for:name, algorithm in clustering_algorithms/assign:colors~2 {lead}
add black color for outliers (if any)
