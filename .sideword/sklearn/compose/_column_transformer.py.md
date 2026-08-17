---
style: numpy
---

## <module> {doc}

The :mod:`sklearn.compose._column_transformer` module implements utilities
to work with heterogeneous data and to apply different transformers to
different columns.


## <module>#import:numbers {lead}
Author: Andreas Mueller
        Joris Van den Bossche
License: BSD

## ColumnTransformer._transformers~1 {doc}

        Internal list of transformer only containing the name and
        transformers, dropping the columns. This is for the implementation
        of get_params via BaseComposition._get_params which expects lists
        of tuples of len 2.
        

## ColumnTransformer.set_output {doc}
Set the output container when `"transform"` and `"fit_transform"` are called.

        Calling `set_output` will set the output of all estimators in `transformers`
        and `transformers_`.

        Parameters
        ----------
        transform : {"default", "pandas"}, default=None
            Configure output of `transform` and `fit_transform`.

            - `"default"`: Default output format of a transformer
            - `"pandas"`: DataFrame output
            - `None`: Transform configuration is unchanged

        Returns
        -------
        self : estimator instance
            Estimator instance.
        

## ColumnTransformer.get_params {doc}
Get parameters for this estimator.

        Returns the parameters given in the constructor as well as the
        estimators contained within the `transformers` of the
        `ColumnTransformer`.

        Parameters
        ----------
        deep : bool, default=True
            If True, will return the parameters for this estimator and
            contained subobjects that are estimators.

        Returns
        -------
        params : dict
            Parameter names mapped to their values.
        

## ColumnTransformer.set_params {doc}
Set the parameters of this estimator.

        Valid parameter keys can be listed with ``get_params()``. Note that you
        can directly set the parameters of the estimators contained in
        `transformers` of `ColumnTransformer`.

        Parameters
        ----------
        **kwargs : dict
            Estimator parameters.

        Returns
        -------
        self : ColumnTransformer
            This estimator.
        

## ColumnTransformer._iter {doc}

        Generate (name, trans, column, weight) tuples.

        If fitted=True, use the fitted transformers, else use the
        user specified transformers updated with converted column names
        and potentially appended with transformer for remainder.

        

## ColumnTransformer._iter.replace_passthrough {lead}
Replace "passthrough" with the fitted version in
_name_to_fitted_passthrough

## ColumnTransformer._iter#if:fitted/else/assign:transformers {lead}
interleave the validated column specifiers

## ColumnTransformer._iter#if:fitted/else/if:self._remainder[2] {lead}
add transformer tuple for remainder

## ColumnTransformer._iter#for:name, trans, columns in transformers/if:replace_strings/if:trans == "passthrough" {lead}
replace 'passthrough' with identity transformer and
skip in case of 'drop'

## ColumnTransformer._iter#for:name, trans, columns in transformers/if:column_as_strings/assign:columns_is_scalar {lead}
Convert all columns to using their string labels

## ColumnTransformer._iter#for:name, trans, columns in transformers/if:column_as_strings/if:columns_is_scalar/assign:columns {lead}
selection is done with one dimension

## ColumnTransformer._validate_transformers#call:self._validate_names {lead}
validate names

## ColumnTransformer._validate_transformers#for:t in transformers {lead}
validate estimators

## ColumnTransformer._validate_transformers#for:t in transformers/if:not (hasattr(t, "fit") or hasattr(t, "fit_transform")) or not hasattr( t, "transform" )/raise:TypeError {lead}
Used to validate the transformers in the `transformers` list

## ColumnTransformer._validate_column_callables {doc}

        Converts callable column specifications.
        

## ColumnTransformer._validate_remainder {doc}

        Validates ``remainder`` and defines ``_remainder`` targeting
        the remaining columns.
        

## ColumnTransformer.named_transformers_ {doc}
Access the fitted transformer by name.

        Read-only attribute to access any transformer by given name.
        Keys are transformer names and values are the fitted transformer
        objects.
        

## ColumnTransformer.named_transformers_#return {lead}
Use Bunch object to improve autocomplete

## ColumnTransformer._get_feature_name_out_for_transformer {doc}
Gets feature names of transformer.

        Used in conjunction with self._iter(fitted=True) in get_feature_names_out.
        

## ColumnTransformer._get_feature_name_out_for_transformer#if:not hasattr(trans, "get_feature_names_out") {lead}
An actual transformer

## ColumnTransformer.get_feature_names_out {doc}
Get output feature names for transformation.

        Parameters
        ----------
        input_features : array-like of str or None, default=None
            Input features.

            - If `input_features` is `None`, then `feature_names_in_` is
              used as feature names in. If `feature_names_in_` is not defined,
              then the following input feature names are generated:
              `["x0", "x1", ..., "x(n_features_in_ - 1)"]`.
            - If `input_features` is an array-like, then `input_features` must
              match `feature_names_in_` if `feature_names_in_` is defined.

        Returns
        -------
        feature_names_out : ndarray of str objects
            Transformed feature names.
        

## ColumnTransformer.get_feature_names_out#assign:transformer_with_feature_names_out {lead}
List of tuples (name, feature_names_out)

## ColumnTransformer.get_feature_names_out#if:not transformer_with_feature_names_out/return {lead}
No feature names

## ColumnTransformer._add_prefix_for_feature_names_out {doc}
Add prefix for feature names out that includes the transformer names.

        Parameters
        ----------
        transformer_with_feature_names_out : list of tuples of (str, array-like of str)
            The tuple consistent of the transformer's name and its feature names out.

        Returns
        -------
        feature_names_out : ndarray of shape (n_features,), dtype=str
            Transformed feature names.
        

## ColumnTransformer._add_prefix_for_feature_names_out#if:self.verbose_feature_names_out/assign:names {lead}
Prefix the feature names out with the transformers name

## ColumnTransformer._add_prefix_for_feature_names_out#assign:feature_names_count {lead}
verbose_feature_names_out is False
Check that names are all unique without a prefix

## ColumnTransformer._add_prefix_for_feature_names_out#if:top_6_overlap/if:len(top_6_overlap) == 6/assign:names_repr {lead}
There are more than 5 overlapping names, we only show the 5
of the feature names

## ColumnTransformer._update_fitted_transformers#assign:fitted_transformers {lead}
transformers are fitted; excludes 'drop' cases

## ColumnTransformer._update_fitted_transformers#for:name, old, column, _ in self._iter()/if:old == "drop"/elif:old == "passthrough"/assign:func_transformer {lead}
FunctionTransformer is present in list of transformers,
so get next transformer, but save original string

## ColumnTransformer._update_fitted_transformers#for:name, old, column, _ in self._iter()/if:old == "drop"/elif:old == "passthrough"/assign:self._name_to_fitted_passthrough[name] {lead}
The fitted FunctionTransformer is saved in another attribute,
so it can be used during transform for set_output.

## ColumnTransformer._update_fitted_transformers#assert:not list(fitted_transformers) {lead}
sanity check that transformers is exhausted

## ColumnTransformer._validate_output {doc}

        Ensure that the output of each transformer is 2D. Otherwise
        hstack can raise an error or produce incorrect results.
        

## ColumnTransformer._record_output_indices {doc}

        Record which transformer produced which column.
        

## ColumnTransformer._record_output_indices#assign:all_names {lead}
`_iter` only generates transformers that have a non empty
selection. Here we set empty slices for transformers that
generate no output, which are safe for indexing

## ColumnTransformer._fit_transform {doc}

        Private function to fit and/or transform on demand.

        Return value (transformers and/or transformed X data) depends
        on the passed function.
        ``fitted=True`` ensures the fitted transformers are used.
        

## ColumnTransformer.fit {doc}
Fit all transformers using X.

        Parameters
        ----------
        X : {array-like, dataframe} of shape (n_samples, n_features)
            Input data, of which specified subsets are used to fit the
            transformers.

        y : array-like of shape (n_samples,...), default=None
            Targets for supervised learning.

        Returns
        -------
        self : ColumnTransformer
            This estimator.
        

## ColumnTransformer.fit#call:self.fit_transform {lead}
we use fit_transform to make sure to set sparse_output_ (for which we
need the transformed data) to have consistent output type in predict

## ColumnTransformer.fit_transform {doc}
Fit all transformers, transform the data and concatenate results.

        Parameters
        ----------
        X : {array-like, dataframe} of shape (n_samples, n_features)
            Input data, of which specified subsets are used to fit the
            transformers.

        y : array-like of shape (n_samples,), default=None
            Targets for supervised learning.

        Returns
        -------
        X_t : {array-like, sparse matrix} of \
                shape (n_samples, sum_n_components)
            Horizontally stacked results of transformers. sum_n_components is the
            sum of n_components (output dimension) over transformers. If
            any result is a sparse matrix, everything will be converted to
            sparse matrices.
        

## ColumnTransformer.fit_transform#call:self._check_n_features {lead}
set n_features_in_ attribute

## ColumnTransformer.fit_transform#if:not result/return {lead}
All transformers are None

## ColumnTransformer.fit_transform#if:any(sparse.issparse(X) for X in Xs) {lead}
determine if concatenated output will be sparse or not

## ColumnTransformer.transform {doc}
Transform X separately by each transformer, concatenate results.

        Parameters
        ----------
        X : {array-like, dataframe} of shape (n_samples, n_features)
            The data to be transformed by subset.

        Returns
        -------
        X_t : {array-like, sparse matrix} of \
                shape (n_samples, sum_n_components)
            Horizontally stacked results of transformers. sum_n_components is the
            sum of n_components (output dimension) over transformers. If
            any result is a sparse matrix, everything will be converted to
            sparse matrices.
        

## ColumnTransformer.transform#if:fit_dataframe_and_transform_dataframe/assign:non_dropped_indices {lead}
check that all names seen in fit are in transform, unless
they were dropped

## ColumnTransformer.transform#if:fit_dataframe_and_transform_dataframe/else/call:self._check_n_features {lead}
ndarray was used for fitting or transforming, thus we only
check that n_features_in_ is consistent

## ColumnTransformer.transform#if:not Xs/return {lead}
All transformers are None

## ColumnTransformer._hstack {doc}
Stacks Xs horizontally.

        This allows subclasses to control the stacking behavior, while reusing
        everything else from ColumnTransformer.

        Parameters
        ----------
        Xs : list of {array-like, sparse matrix, dataframe}
        

## ColumnTransformer._hstack#if:self.sparse_output_/try/assign:converted_Xs {lead}
since all columns should be numeric before stacking them
in a sparse matrix, `check_array` is used for the
dtype conversion if necessary.

## ColumnTransformer._hstack#if:self.sparse_output_/else/if:config["dense"] == "pandas" and all(hasattr(X, "iloc") for X in Xs)/if:not self.verbose_feature_names_out {lead}
If all transformers define `get_feature_names_out`, then transform
will adjust the column names to be consistent with
verbose_feature_names_out. Here we prefix the feature names if
verbose_feature_names_out=True.

## ColumnTransformer._hstack#if:self.sparse_output_/else/if:config["dense"] == "pandas" and all(hasattr(X, "iloc") for X in Xs)/assign:feature_names_outs {lead}
Selection of columns might be empty.
Hence feature names are filtered for non-emptiness.

## _check_X {doc}
Use check_array only on lists and other non-array-likes / sparse

## _is_empty_column_selection {doc}

    Return True if the column selection is empty (empty list or all-False
    boolean array).

    

## _get_transformer_list {doc}

    Construct (name, trans, column) tuples from list

    

## make_column_transformer#assign:transformer_list {lead}
transformer_weights keyword is not passed through because the user
would need to know the automatically generated names of the transformers

## make_column_selector.__call__ {doc}
Callable for column selection to be used by a
        :class:`ColumnTransformer`.

        Parameters
        ----------
        df : dataframe of shape (n_features, n_samples)
            DataFrame to select columns from.
        
