---
style: plain
---

## <module> {doc}

=========================================================
Imputing missing values with variants of IterativeImputer
=========================================================

.. currentmodule:: sklearn

The :class:`~impute.IterativeImputer` class is very flexible - it can be
used with a variety of estimators to do round-robin regression, treating every
variable as an output in turn.

In this example we compare some estimators for the purpose of missing feature
imputation with :class:`~impute.IterativeImputer`:

* :class:`~linear_model.BayesianRidge`: regularized linear regression
* :class:`~tree.RandomForestRegressor`: Forests of randomized trees regression
* :func:`~pipeline.make_pipeline`(:class:`~kernel_approximation.Nystroem`,
  :class:`~linear_model.Ridge`): a pipeline with the expansion of a degree 2
  polynomial kernel and regularized linear regression
* :class:`~neighbors.KNeighborsRegressor`: comparable to other KNN
  imputation approaches

Of particular interest is the ability of
:class:`~impute.IterativeImputer` to mimic the behavior of missForest, a
popular imputation package for R.

Note that :class:`~neighbors.KNeighborsRegressor` is different from KNN
imputation, which learns from samples with missing values by using a distance
metric that accounts for missing values, rather than imputing them.

The goal is to compare different estimators to see which one is best for the
:class:`~impute.IterativeImputer` when using a
:class:`~linear_model.BayesianRidge` estimator on the California housing
dataset with a single value randomly removed from each row.

For this particular pattern of missing values we see that
:class:`~linear_model.BayesianRidge` and
:class:`~ensemble.RandomForestRegressor` give the best results.

It should be noted that some estimators such as
:class:`~ensemble.HistGradientBoostingRegressor` can natively deal with
missing features and are often recommended over building pipelines with
complex and costly missing values imputation strategies.



## <module>#import:sklearn.experimental {lead}
To use this experimental feature, we need to explicitly ask for it:

## X_full {lead}
~2k samples is enough for the purpose of the example.
Remove the following two lines for a slower run with different error bars.

## br_estimator {lead}
Estimate the score on the entire dataset, with no missing values

## X_missing {lead}
Add a single missing value to each row

## score_simple_imputer {lead}
Estimate the score after imputation (mean and median strategies)

## estimators {lead}
Estimate the score after iterative imputation of the missing values
with different estimators

## estimators#item:RandomForestRegressor( n_estimators=4, max_depth=10, bootstrap=True, max_samples=0.5, n_jobs=2, random_state=0, )/arg:n_estimators {lead}
We tuned the hyperparameters of the RandomForestRegressor to get a good
enough predictive performance for a restricted execution time.

## tolerances {lead}
iterative imputer is sensible to the tolerance and
dependent on the estimator used internally.
we tuned the tolerance to keep this example run with limited computational
resources while not changing the results too much compared to keeping the
stricter default value for the tolerance parameter.

## <module>#assign:fig, ax {lead}
plot california housing results
