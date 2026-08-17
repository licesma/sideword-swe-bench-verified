---
style: plain
---

## <module> {doc}

================================
Introducing the `set_output` API
================================

.. currentmodule:: sklearn

This example will demonstrate the `set_output` API to configure transformers to
output pandas DataFrames. `set_output` can be configured per estimator by calling
the `set_output` method or globally by setting `set_config(transform_output="pandas")`.
For details, see
`SLEP018 <https://scikit-learn-enhancement-proposals.readthedocs.io/en/latest/slep018/proposal.html>`__.


## <module>#import:sklearn.datasets~1 {lead}
First, we load the iris dataset as a DataFrame to demonstrate the `set_output` API.

## <module>#import:sklearn.preprocessing~1 {lead}
To configure an estimator such as :class:`preprocessing.StandardScaler` to return
DataFrames, call `set_output`. This feature requires pandas to be installed.

## scaler2 {lead}
`set_output` can be called after `fit` to configure `transform` after the fact.

## <module>#import:sklearn.pipeline {lead}
In a :class:`pipeline.Pipeline`, `set_output` configures all steps to output
DataFrames.

## <module>#expr:clf[-1].feature_names_in_ {lead}
Each transformer in the pipeline is configured to return DataFrames. This
means that the final logistic regression step contains the feature names of the input.

## <module>#import:sklearn.datasets~2 {lead}
Next we load the titanic dataset to demonstrate `set_output` with
:class:`compose.ColumnTransformer` and heterogenous data.

## <module>#import:sklearn.compose {lead}
The `set_output` API can be configured globally by using :func:`set_config` and
setting `transform_output` to `"pandas"`.

## <module>#import:pandas {lead}
With the global configuration, all transformers output DataFrames. This allows us to
easily plot the logistic regression coefficients with the corresponding feature names.

## <module>#call:set_config~2 {lead}
This resets `transform_output` to its default value to avoid impacting other
examples when generating the scikit-learn documentation

## <module>#import:sklearn~2 {lead}
When configuring the output type with :func:`config_context` the
configuration at the time when `transform` or `fit_transform` are
called is what counts. Setting these only when you construct or fit
the transformer has no effect.

## <module>#with:config_context(transform_output="pandas")/assign:X_test_scaled {lead}
the output of transform will be a Pandas DataFrame

## <module>#assign:X_test_scaled~2 {lead}
outside of the context manager, the output will be a NumPy array
