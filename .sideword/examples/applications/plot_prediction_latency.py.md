---
style: numpy
---

## <module> {doc}

==================
Prediction Latency
==================

This is an example showing the prediction latency of various scikit-learn
estimators.

The goal is to measure the latency one can expect when doing predictions
either in bulk or atomic (i.e. one by one) mode.

The plots represent the distribution of the prediction latency as a boxplot.



## <module>#import:collections {lead}
Authors: Eustache Diemert <eustache@diemert.fr>
License: BSD 3 clause

## _not_in_sphinx#return {lead}
Hack to detect whether we are running by the sphinx builder

## atomic_benchmark_estimator {lead}
Benchmark and plot helper functions
-----------------------------------

## atomic_benchmark_estimator {doc}
Measure runtime prediction of each instance.

## bulk_benchmark_estimator {doc}
Measure runtime prediction of the whole input.

## benchmark_estimator {doc}

    Measure runtimes of prediction in both atomic and bulk mode.

    Parameters
    ----------
    estimator : already trained estimator supporting `predict()`
    X_test : test input
    n_bulk_repeats : how many times to repeat when evaluating bulk mode

    Returns
    -------
    atomic_runtimes, bulk_runtimes : a pair of `np.array` which contain the
    runtimes in seconds.

    

## generate_dataset {doc}
Generate a regression dataset with the given parameters.

## boxplot_runtimes {doc}

    Plot a new `Figure` with boxplots of prediction runtimes.

    Parameters
    ----------
    runtimes : list of `np.array` of latencies in micro-seconds
    cls_names : list of estimator class names that generated the runtimes
    pred_type : 'bulk' or 'atomic'

    

## benchmark {doc}
Run the whole benchmark.

## n_feature_influence {doc}

    Estimate influence of the number of features on prediction time.

    Parameters
    ----------

    estimators : dict of (name (str), estimator) to benchmark
    n_train : nber of training instances (int)
    n_test : nber of testing instances (int)
    n_features : list of feature-space dimensionality to test (int)
    percentile : percentile at which to measure the speed (int [0-100])

    Returns:
    --------

    percentiles : dict(estimator_name,
                       dict(n_features, percentile_perf_in_us))

    

## benchmark_throughputs {doc}
benchmark throughput for different estimators.

## configuration {lead}
Benchmark bulk/atomic prediction speed for various regressors
-------------------------------------------------------------

## percentile {lead}
Benchmark n_features influence on prediction speed
--------------------------------------------------

## throughputs {lead}
Benchmark throughput
--------------------
