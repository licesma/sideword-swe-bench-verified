---
style: plain
---

## get_from_config {doc}
Get benchmarks configuration from the config.json file

## get_estimator_path {doc}
Get path of pickled fitted estimator

## clear_tmp {doc}
Clean the tmp directory

## Benchmark {doc}
Abstract base class for all the benchmarks

## Benchmark.timer {trail}
wall time

## Estimator {doc}
Abstract base class for all benchmarks of estimators

## Estimator.make_data {doc}
Return the dataset for a combination of parameters

## Estimator.make_data#pass {lead}
The datasets are cached using joblib.Memory so it's fast and can be
called for each repeat

## Estimator.make_estimator {doc}
Return an instance of the estimator for a combination of parameters

## Estimator.skip {doc}
Return True if the benchmark should be skipped for these params

## Estimator.setup_cache {doc}
Pickle a fitted estimator for all combinations of parameters

## Estimator.setup_cache#param:self {post}
This is run once per benchmark class.

## Estimator.setup {doc}
Generate dataset and load the fitted estimator

## Estimator.setup#param:self {post}
This is run once per combination of parameters and per repeat so we
need to avoid doing expensive operations there.

## Predictor {doc}
Abstract base class for benchmarks of estimators implementing predict

## Transformer {doc}
Abstract base class for benchmarks of estimators implementing transform
