---
style: plain
---

## <module> {doc}
Benchmarks of orthogonal matching pursuit (:ref:`OMP`) versus least angle
regression (:ref:`least_angle_regression`)

The input data is mostly low rank but is a fat infinite tail.


## compute_bench#for:i_s, n_samples in enumerate(samples_range)/for:i_f, n_features in enumerate(features_range)/assign:dataset_kwargs {lead}
dataset_kwargs = {
    'n_train_samples': n_samples,
    'n_test_samples': 2,
    'n_features': n_features,
    'n_informative': n_informative,
    'effective_rank': min(n_samples, n_features) / 10,
    #'effective_rank': None,
    'bias': 0.0,
}

## compute_bench#for:i_s, n_samples in enumerate(samples_range)/for:i_f, n_features in enumerate(features_range)/assign:G/arg:X.T {trail}
precomputed Gram matrix
