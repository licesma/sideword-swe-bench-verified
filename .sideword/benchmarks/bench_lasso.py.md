---
style: plain
---

## <module> {doc}

Benchmarks of Lasso vs LassoLars

First, we fix a training set and increase the number of
samples. Then we plot the computation time as function of
the number of samples.

In the second benchmark, we increase the number of dimensions of the
training set. Then we plot the computation time as function of
the number of dimensions.

In both cases, only 10% of the features are informative.


## compute_bench#for:ns in n_samples/for:nf in n_features/assign:X/arg:np.sum(X ** 2, axis=0)/arg:X ** 2 {trail}
Normalize data

## alpha {trail}
regularization parameter
