---
style: numpy
---

## <module> {doc}

The :mod:`sklearn.compose._column_transformer` module implements utilities
to work with heterogeneous data and to apply different transformers to
different columns.


## <module>#import:warnings {lead}
Author: Andreas Mueller
        Joris Van den Bossche
License: BSD

## ColumnTransformer._transformers~1 {doc}

        Internal list of transformer only containing the name and
        transformers, dropping the columns. This is for the implementation
        of get_params via BaseComposition._get_params which expects lists
        of tuples of len 2.
        

## ColumnTransformer.get_params {doc}
Get parameters for this estimator.

        Parameters
        ----------
        deep : boolean, optional
            If True, will return the parameters for this estimator and
            contained subobjects that are estimators.

        Returns
        -------
        params : mapping of string to any
            Parameter names mapped to their values.
        

## ColumnTransformer.set_params {doc}
Set the parameters of this estimator.

        Valid parameter keys can be listed with ``get_params()``.

        Returns
        -------
        self
        

## ColumnTransformer._iter {doc}

        Generate (name, trans, column, weight) tuples.

        If fitted=True, use the fitted transformers, else use the
        user specified transformers updated with converted column names
        and potentially appended with transformer for remainder.

        

## ColumnTransformer._iter#if:fitted/else/assign:transformers {lead}
interleave the validated column specifiers

## ColumnTransformer._iter#if:fitted/else/if:self._remainder[2] is not None {lead}
add transformer tuple for remainder

## ColumnTransformer._iter#for:name, trans, column in transformers/if:replace_strings/if:trans == 'passthrough' {lead}
replace 'passthrough' with identity transformer and
skip in case of 'drop'

## ColumnTransformer._validate_transformers#call:self._validate_names {lead}
validate names

## ColumnTransformer._validate_transformers#for:t in transformers {lead}
validate estimators

## ColumnTransformer._validate_column_callables {doc}

        Converts callable column specifications.
        

## ColumnTransformer._validate_remainder {doc}

        Validates ``remainder`` and defines ``_remainder`` targeting
        the remaining columns.
        

## ColumnTransformer._validate_remainder#if:hasattr(X, 'columns') and any(_determine_key_type(cols) == 'str' for cols in self._columns) {lead}
Make it possible to check for reordered named columns on transform

## ColumnTransformer.named_transformers_ {doc}
Access the fitted transformer by name.

        Read-only attribute to access any transformer by given name.
        Keys are transformer names and values are the fitted transformer
        objects.

        

## ColumnTransformer.named_transformers_#return {lead}
Use Bunch object to improve autocomplete

## ColumnTransformer.get_feature_names {doc}
Get feature names from all transformers.

        Returns
        -------
        feature_names : list of strings
            Names of the features produced by transform.
        

## ColumnTransformer._update_fitted_transformers#assign:fitted_transformers {lead}
transformers are fitted; excludes 'drop' cases

## ColumnTransformer._update_fitted_transformers#for:name, old, column, _ in self._iter()/if:old == 'drop'/elif:old == 'passthrough'/call:next {lead}
FunctionTransformer is present in list of transformers,
so get next transformer, but save original string

## ColumnTransformer._update_fitted_transformers#assert:not list(fitted_transformers) {lead}
sanity check that transformers is exhausted

## ColumnTransformer._validate_output {doc}

        Ensure that the output of each transformer is 2D. Otherwise
        hstack can raise an error or produce incorrect results.
        

## ColumnTransformer._validate_features {doc}
Ensures feature counts and names are the same during fit and
        transform.

        TODO: It should raise an error from v0.24
        

## ColumnTransformer._fit_transform {doc}

        Private function to fit and/or transform on demand.

        Return value (transformers and/or transformed X data) depends
        on the passed function.
        ``fitted=True`` ensures the fitted transformers are used.
        

## ColumnTransformer.fit {doc}
Fit all transformers using X.

        Parameters
        ----------
        X : array-like or DataFrame of shape [n_samples, n_features]
            Input data, of which specified subsets are used to fit the
            transformers.

        y : array-like, shape (n_samples, ...), optional
            Targets for supervised learning.

        Returns
        -------
        self : ColumnTransformer
            This estimator

        

## ColumnTransformer.fit#call:self.fit_transform {lead}
we use fit_transform to make sure to set sparse_output_ (for which we
need the transformed data) to have consistent output type in predict

## ColumnTransformer.fit_transform {doc}
Fit all transformers, transform the data and concatenate results.

        Parameters
        ----------
        X : array-like or DataFrame of shape [n_samples, n_features]
            Input data, of which specified subsets are used to fit the
            transformers.

        y : array-like, shape (n_samples, ...), optional
            Targets for supervised learning.

        Returns
        -------
        X_t : array-like or sparse matrix, shape (n_samples, sum_n_components)
            hstack of results of transformers. sum_n_components is the
            sum of n_components (output dimension) over transformers. If
            any result is a sparse matrix, everything will be converted to
            sparse matrices.

        

## ColumnTransformer.fit_transform#if:hasattr(X, "columns") {lead}
TODO: this should be `feature_names_in_` when we start having it

## ColumnTransformer.fit_transform#if:not result/return {lead}
All transformers are None

## ColumnTransformer.fit_transform#if:any(sparse.issparse(X) for X in Xs) {lead}
determine if concatenated output will be sparse or not

## ColumnTransformer.transform {doc}
Transform X separately by each transformer, concatenate results.

        Parameters
        ----------
        X : array-like or DataFrame of shape [n_samples, n_features]
            The data to be transformed by subset.

        Returns
        -------
        X_t : array-like or sparse matrix, shape (n_samples, sum_n_components)
            hstack of results of transformers. sum_n_components is the
            sum of n_components (output dimension) over transformers. If
            any result is a sparse matrix, everything will be converted to
            sparse matrices.

        

## ColumnTransformer.transform#if:self._remainder[2] is not None and hasattr(self, '_df_columns') and hasattr(X, 'columns') {lead}
No column reordering allowed for named cols combined with remainder
TODO: remove this mechanism in 0.24, once we enforce strict column
name order and count. See #14237 for details.

## ColumnTransformer.transform#if:not Xs/return {lead}
All transformers are None

## ColumnTransformer._hstack {doc}
Stacks Xs horizontally.

        This allows subclasses to control the stacking behavior, while reusing
        everything else from ColumnTransformer.

        Parameters
        ----------
        Xs : List of numpy arrays, sparse arrays, or DataFrames
        

## ColumnTransformer._hstack#if:self.sparse_output_/try/assign:converted_Xs {lead}
since all columns should be numeric before stacking them
in a sparse matrix, `check_array` is used for the
dtype conversion if necessary.

## _check_X {doc}
Use check_array only on lists and other non-array-likes / sparse

## _is_empty_column_selection {doc}

    Return True if the column selection is empty (empty list or all-False
    boolean array).

    

## _get_transformer_list {doc}

    Construct (name, trans, column) tuples from list

    

## make_column_transformer#assign:n_jobs {lead}
transformer_weights keyword is not passed through because the user
would need to know the automatically generated names of the transformers

## _is_negative_indexing.is_neg {lead}
TODO: remove in v0.24
