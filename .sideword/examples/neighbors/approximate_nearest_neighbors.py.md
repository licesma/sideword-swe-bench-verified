---
style: plain
---

## <module> {doc}

=====================================
Approximate nearest neighbors in TSNE
=====================================

This example presents how to chain KNeighborsTransformer and TSNE in a pipeline.
It also shows how to wrap the packages `nmslib` and `pynndescent` to replace
KNeighborsTransformer and perform approximate nearest neighbors. These packages
can be installed with `pip install nmslib pynndescent`.

Note: In KNeighborsTransformer we use the definition which includes each
training point as its own neighbor in the count of `n_neighbors`, and for
compatibility reasons, one extra neighbor is computed when `mode == 'distance'`.
Please note that we do the same in the proposed `nmslib` wrapper.


## <module>#import:sys {lead~1}
Author: Tom Dupre la Tour
License: BSD 3 clause

## <module>#import:sys {lead~2}
First we try to import the packages and warn the user in case they are
missing.

## <module>#import:joblib {lead}
We define a wrapper class for implementing the scikit-learn API to the
`nmslib`, as well as a loading function.

## NMSlibTransformer {doc}
Wrapper for using nmslib as sklearn's KNeighborsTransformer

## NMSlibTransformer.fit#assign:space {lead}
see more metric in the manual
https://github.com/nmslib/nmslib/tree/master/manual

## NMSlibTransformer.transform#assign:n_neighbors {lead}
For compatibility reasons, as each sample is considered as its own
neighbor, one extra neighbor will be computed.

## NMSlibTransformer.transform#if:self.n_jobs < 0/assign:num_threads {lead}
Same handling as done in joblib for negative values of n_jobs:
in particular, `n_jobs == -1` means "as many threads as CPUs".

## load_mnist {doc}
Load MNIST, shuffle the data, and return only n_samples.

## <module>#import:time {lead}
We benchmark the different exact/approximate nearest neighbors transformers.

## n_neighbors {lead}
TSNE requires a certain number of neighbors which depends on the
perplexity parameter.
Add one since we include each sample as its own neighbor.

## tsne_params#arg:init {trail}
pca not supported for sparse matrices

## <module>#import:matplotlib.pyplot {lead}
Sample output::

    Benchmarking on MNIST_10000:
    ----------------------------
    KNeighborsTransformer  0.007 sec (fit)
    KNeighborsTransformer  1.139 sec (transform)
    NMSlibTransformer      0.208 sec (fit)
    NMSlibTransformer      0.315 sec (transform)
    PyNNDescentTransformer 4.823 sec (fit)
    PyNNDescentTransformer 4.884 sec (transform)
    PyNNDescentTransformer 0.744 sec (transform)

    Benchmarking on MNIST_20000:
    ----------------------------
    KNeighborsTransformer  0.011 sec (fit)
    KNeighborsTransformer  5.769 sec (transform)
    NMSlibTransformer      0.733 sec (fit)
    NMSlibTransformer      1.077 sec (transform)
    PyNNDescentTransformer 14.448 sec (fit)
    PyNNDescentTransformer 7.103 sec (transform)
    PyNNDescentTransformer 1.759 sec (transform)

Notice that the `PyNNDescentTransformer` takes more time during the first
`fit` and the first `transform` due to the overhead of the numba just in time
compiler. But after the first call, the compiled Python code is kept in a
cache by numba and subsequent calls do not suffer from this initial overhead.
Both :class:`~sklearn.neighbors.KNeighborsTransformer` and `NMSlibTransformer`
are only run once here as they would show more stable `fit` and `transform`
times (they don't have the cold start problem of PyNNDescentTransformer).

## nrows {lead}
init the plot

## <module>#for:dataset_name, (X, y) in datasets~2/for:transformer_name, transformer in transformers/call:axes[i_ax].set_title {lead}
plot TSNE embedding which should be very similar across methods

## <module> {post}
Sample output::

    Benchmarking on MNIST_10000:
    ----------------------------
    TSNE with internal NearestNeighbors 24.828 sec (fit_transform)
    TSNE with KNeighborsTransformer     20.111 sec (fit_transform)
    TSNE with NMSlibTransformer         21.757 sec (fit_transform)

    Benchmarking on MNIST_20000:
    ----------------------------
    TSNE with internal NearestNeighbors 51.955 sec (fit_transform)
    TSNE with KNeighborsTransformer     50.994 sec (fit_transform)
    TSNE with NMSlibTransformer         43.536 sec (fit_transform)

We can observe that the default :class:`~sklearn.manifold.TSNE` estimator with
its internal :class:`~sklearn.neighbors.NearestNeighbors` implementation is
roughly equivalent to the pipeline with :class:`~sklearn.manifold.TSNE` and
:class:`~sklearn.neighbors.KNeighborsTransformer` in terms of performance.
This is expected because both pipelines rely internally on the same
:class:`~sklearn.neighbors.NearestNeighbors` implementation that performs
exacts neighbors search. The approximate `NMSlibTransformer` is already
slightly faster than the exact search on the smallest dataset but this speed
difference is expected to become more significant on datasets with a larger
number of samples.

Notice however that not all approximate search methods are guaranteed to
improve the speed of the default exact search method: indeed the exact search
implementation significantly improved since scikit-learn 1.1. Furthermore, the
brute-force exact search method does not require building an index at `fit`
time. So, to get an overall performance improvement in the context of the
:class:`~sklearn.manifold.TSNE` pipeline, the gains of the approximate search
at `transform` need to be larger than the extra time spent to build the
approximate search index at `fit` time.

Finally, the TSNE algorithm itself is also computationally intensive,
irrespective of the nearest neighbors search. So speeding-up the nearest
neighbors search step by a factor of 5 would not result in a speed up by a
factor of 5 for the overall pipeline.
