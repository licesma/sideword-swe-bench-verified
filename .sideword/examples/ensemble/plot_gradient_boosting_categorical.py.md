---
style: plain
---

## <module> {doc}

================================================
Categorical Feature Support in Gradient Boosting
================================================

.. currentmodule:: sklearn

In this example, we will compare the training times and prediction
performances of :class:`~ensemble.HistGradientBoostingRegressor` with
different encoding strategies for categorical features. In
particular, we will evaluate:

- dropping the categorical features
- using a :class:`~preprocessing.OneHotEncoder`
- using an :class:`~preprocessing.OrdinalEncoder` and treat categories as
  ordered, equidistant quantities
- using an :class:`~preprocessing.OrdinalEncoder` and rely on the :ref:`native
  category support <categorical_support_gbdt>` of the
  :class:`~ensemble.HistGradientBoostingRegressor` estimator.

We will work with the Ames Lowa Housing dataset which consists of numerical
and categorical features, where the houses' sales prices is the target.



## <module>#import:sklearn.datasets {lead}
Load Ames Housing dataset
-------------------------
First, we load the Ames Housing data as a pandas dataframe. The features
are either categorical or numerical:

## categorical_columns_subset {lead}
Select only a subset of features of X to make the example faster to run

## <module>#import:sklearn.ensemble {lead}
Gradient boosting estimator with dropped categorical features
-------------------------------------------------------------
As a baseline, we create an estimator where the categorical features are
dropped:

## <module>#import:sklearn.preprocessing~1 {lead}
Gradient boosting estimator with one-hot encoding
-------------------------------------------------
Next, we create a pipeline that will one-hot encode the categorical features
and let the rest of the numerical data to passthrough:

## <module>#import:sklearn.preprocessing~2 {lead}
Gradient boosting estimator with ordinal encoding
-------------------------------------------------
Next, we create a pipeline that will treat categorical features as if they
were ordered quantities, i.e. the categories will be encoded as 0, 1, 2,
etc., and treated as continuous features.

## ordinal_encoder#arg:verbose_feature_names_out {lead}
Use short feature names to make it easier to specify the categorical
variables in the HistGradientBoostingRegressor in the next step
of the pipeline.

## hist_native {lead~1}
Gradient boosting estimator with native categorical support
-----------------------------------------------------------
We now create a :class:`~ensemble.HistGradientBoostingRegressor` estimator
that will natively handle categorical features. This estimator will not treat
categorical features as ordered quantities.

Since the :class:`~ensemble.HistGradientBoostingRegressor` requires category
values to be encoded in `[0, n_unique_categories - 1]`, we still rely on an
:class:`~preprocessing.OrdinalEncoder` to pre-process the data.

The main difference between this pipeline and the previous one is that in
this one, we let the :class:`~ensemble.HistGradientBoostingRegressor` know
which features are categorical.

## hist_native {lead~2}
The ordinal encoder will first output the categorical features, and then the
continuous (passed-through) features

## <module>#import:sklearn.model_selection {lead}
Model comparison
----------------
Finally, we evaluate the models using cross validation. Here we compare the
models performance in terms of
:func:`~metrics.mean_absolute_percentage_error` and fit times.

## <module>#for:pipe in (hist_dropped, hist_one_hot, hist_ordinal, hist_native) {lead~1}
We see that the model with one-hot-encoded data is by far the slowest. This
is to be expected, since one-hot-encoding creates one additional feature per
category value (for each categorical feature), and thus more split points
need to be considered during fitting. In theory, we expect the native
handling of categorical features to be slightly slower than treating
categories as ordered quantities ('Ordinal'), since native handling requires
:ref:`sorting categories <categorical_support_gbdt>`. Fitting times should
however be close when the number of categories is small, and this may not
always be reflected in practice.

In terms of prediction performance, dropping the categorical features leads
to poorer performance. The three models that use categorical features have
comparable error rates, with a slight edge for the native handling.

## <module>#for:pipe in (hist_dropped, hist_one_hot, hist_ordinal, hist_native) {lead~2}
Limiting the number of splits
-----------------------------
In general, one can expect poorer predictions from one-hot-encoded data,
especially when the tree depths or the number of nodes are limited: with
one-hot-encoded data, one needs more split points, i.e. more depth, in order
to recover an equivalent split that could be obtained in one single split
point with native handling.

This is also true when categories are treated as ordinal quantities: if
categories are `A..F` and the best split is `ACF - BDE` the one-hot-encoder
model will need 3 split points (one per category in the left node), and the
ordinal non-native model will need 4 splits: 1 split to isolate `A`, 1 split
to isolate `F`, and 2 splits to isolate `C` from `BCDE`.

How strongly the models' performances differ in practice will depend on the
dataset and on the flexibility of the trees.

To see this, let us re-run the same analysis with under-fitting models where
we artificially limit the total number of splits by both limiting the number
of trees and the depth of each tree.

## <module> {post}
The results for these under-fitting models confirm our previous intuition:
the native category handling strategy performs the best when the splitting
budget is constrained. The two other strategies (one-hot encoding and
treating categories as ordinal values) lead to error values comparable
to the baseline model that just dropped the categorical features altogether.
