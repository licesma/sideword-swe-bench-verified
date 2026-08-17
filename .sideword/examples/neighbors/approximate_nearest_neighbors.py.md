---
style: plain
---

## <module> {doc}

=====================================
Approximate nearest neighbors in TSNE
=====================================

This example presents how to chain KNeighborsTransformer and TSNE in a
pipeline. It also shows how to wrap the packages `annoy` and `nmslib` to
replace KNeighborsTransformer and perform approximate nearest neighbors.
These packages can be installed with `pip install annoy nmslib`.

Note: Currently `TSNE(metric='precomputed')` does not modify the precomputed
distances, and thus assumes that precomputed euclidean distances are squared.
In future versions, a parameter in TSNE will control the optional squaring of
precomputed distances (see #12401).

Note: In KNeighborsTransformer we use the definition which includes each
training point as its own neighbor in the count of `n_neighbors`, and for
compatibility reasons, one extra neighbor is computed when
`mode == 'distance'`. Please note that we do the same in the proposed wrappers.

Sample output:

```
Benchmarking on MNIST_2000:
---------------------------
AnnoyTransformer:                    0.583 sec
NMSlibTransformer:                   0.321 sec
KNeighborsTransformer:               1.225 sec
TSNE with AnnoyTransformer:          4.903 sec
TSNE with NMSlibTransformer:         5.009 sec
TSNE with KNeighborsTransformer:     6.210 sec
TSNE with internal NearestNeighbors: 6.365 sec

Benchmarking on MNIST_10000:
----------------------------
AnnoyTransformer:                    4.457 sec
NMSlibTransformer:                   2.080 sec
KNeighborsTransformer:               30.680 sec
TSNE with AnnoyTransformer:          30.225 sec
TSNE with NMSlibTransformer:         43.295 sec
TSNE with KNeighborsTransformer:     64.845 sec
TSNE with internal NearestNeighbors: 64.984 sec
```


## <module>#import:time {lead}
Author: Tom Dupre la Tour

License: BSD 3 clause

## NMSlibTransformer {doc}
Wrapper for using nmslib as sklearn's KNeighborsTransformer

## NMSlibTransformer.fit#assign:space {lead}
see more metric in the manual
https://github.com/nmslib/nmslib/tree/master/manual

## NMSlibTransformer.transform#assign:n_neighbors {lead}
For compatibility reasons, as each sample is considered as its own
neighbor, one extra neighbor will be computed.

## AnnoyTransformer {doc}
Wrapper for using annoy.AnnoyIndex as sklearn's KNeighborsTransformer

## AnnoyTransformer._transform {doc}
As `transform`, but handles X is None for faster `fit_transform`.

## AnnoyTransformer._transform#assign:n_neighbors {lead}
For compatibility reasons, as each sample is considered as its own
neighbor, one extra neighbor will be computed.

## test_transformers {doc}
Test that AnnoyTransformer and KNeighborsTransformer give same results
    

## load_mnist {doc}
Load MNIST, shuffle the data, and return only n_samples.

## run_benchmark#assign:n_neighbors {lead}
TSNE requires a certain number of neighbors which depends on the
perplexity parameter.
Add one since we include each sample as its own neighbor.

## run_benchmark#assign:nrows {lead}
init the plot

## run_benchmark#for:dataset_name, (X, y) in datasets/for:transformer_name, transformer in transformers/assign:longest {lead}
print the duration report

## run_benchmark#for:dataset_name, (X, y) in datasets/for:transformer_name, transformer in transformers/if:'TSNE' in transformer_name {lead}
plot TSNE embedding which should be very similar across methods
