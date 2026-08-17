---
style: numpy
---

## <module> {lead}
Authors: Nicolas Tresegnie <nicolas.tresegnie@gmail.com>
         Sergey Feldman <sergeyfeldman@gmail.com>
License: BSD 3 clause

## _check_inputs_dtype#if:_is_pandas_na(missing_values)/return {lead}
Allow using `pd.NA` as missing values to impute numerical arrays.

## _most_frequent {doc}
Compute the most frequent value in a 1d array extended with
    [extra_value] * n_repeat, where extra_value is assumed to be not part
    of the array.

## _most_frequent#if:array.size > 0 {lead}
Compute the most frequent value in array only

## _most_frequent#if:array.size > 0/if:array.dtype == object/assign:counter {lead}
scipy.stats.mode is slow with object dtype array.
Python Counter is more efficient

## _most_frequent#if:array.size > 0/if:array.dtype == object/assign:most_frequent_value {lead}
tie breaking similarly to scipy.stats.mode

## _most_frequent#if:most_frequent_count == 0 and n_repeat == 0 {lead}
Compare to array + [extra_value] * n_repeat

## _most_frequent#if:most_frequent_count == 0 and n_repeat == 0/elif:most_frequent_count == n_repeat/return {lead}
tie breaking similarly to scipy.stats.mode

## _BaseImputer {doc}
Base class for all imputers.

    It adds automatically support for `add_indicator`.
    

## _BaseImputer._fit_indicator {doc}
Fit a MissingIndicator.

## _BaseImputer._transform_indicator {doc}
Compute the indicator mask.'

        Note that X must be the original data as passed to the imputer before
        any imputation, since imputation may be done inplace in some cases.
        

## _BaseImputer._concatenate_indicator {doc}
Concatenate indicator mask with the imputed data.

## SimpleImputer._parameter_constraints#key:fill_value {trail}
any object is valid

## SimpleImputer._validate_input#if:self.strategy in ("most_frequent", "constant")/if:isinstance(X, list) and any( isinstance(elem, str) for row in X for elem in row ) {lead}
If input is a list of strings, dtype = object.
Otherwise ValueError is raised in SimpleImputer
with strategy='most_frequent' or 'constant'
because the list is converted to Unicode numpy array

## SimpleImputer._validate_input#if:not in_fit and self._fit_dtype.kind == "O"/assign:dtype {lead}
Use object dtype if fitted on object dtypes

## SimpleImputer._fit_dtype {lead}
Use the dtype seen in `fit` for non-`fit` conversion

## SimpleImputer.fit {doc}
Fit the imputer on `X`.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            Input data, where `n_samples` is the number of samples and
            `n_features` is the number of features.

        y : Ignored
            Not used, present here for API consistency by convention.

        Returns
        -------
        self : object
            Fitted estimator.
        

## SimpleImputer.fit#if:self.fill_value is None {lead}
default fill_value is 0 for numerical input and "missing_value"
otherwise

## SimpleImputer.fit#if:self.strategy == "constant" and X.dtype.kind in ("i", "u", "f") and not isinstance(fill_value, numbers.Real) {lead}
fill_value should be numerical in case of numerical input

## SimpleImputer.fit#if:sp.issparse(X)/if:self.missing_values == 0 {lead}
missing_values = 0 not allowed with sparse data as it would
force densification

## SimpleImputer._sparse_fit {doc}
Fit the transformer on sparse data.

## SimpleImputer._sparse_fit#if:strategy == "constant"/call:statistics.fill {lead}
for constant strategy, self.statistics_ is used to store
fill_value in each column

## SimpleImputer._sparse_fit#if:strategy == "constant"/else/for:i in range(X.shape[1])/assign:mask_zeros {lead}
combine explicit and implicit zeros

## SimpleImputer._sparse_fit#if:strategy == "constant"/else/for:i in range(X.shape[1])/if:len(column) == 0 and self.keep_empty_features/assign:statistics[i] {lead}
in case we want to keep columns with only missing values.

## SimpleImputer._dense_fit {doc}
Fit the transformer on dense data.

## SimpleImputer._dense_fit#if:strategy == "mean" {lead}
Mean

## SimpleImputer._dense_fit#if:strategy == "mean"/assign:mean {lead}
Avoid the warning "Warning: converting a masked element to nan."

## SimpleImputer._dense_fit#if:strategy == "mean"/elif:strategy == "median" {lead}
Median

## SimpleImputer._dense_fit#if:strategy == "mean"/elif:strategy == "median"/assign:median {lead}
Avoid the warning "Warning: converting a masked element to nan."

## SimpleImputer._dense_fit#if:strategy == "mean"/elif:strategy == "most_frequent" {lead}
Most frequent

## SimpleImputer._dense_fit#if:strategy == "mean"/elif:strategy == "most_frequent"/assign:X {lead~1}
Avoid use of scipy.stats.mstats.mode due to the required
additional overhead and slow benchmarking performance.
See Issue 14325 and PR 14399 for full discussion.

## SimpleImputer._dense_fit#if:strategy == "mean"/elif:strategy == "most_frequent"/assign:X {lead~2}
To be able access the elements by columns

## SimpleImputer._dense_fit#if:strategy == "mean"/elif:strategy == "constant" {lead}
Constant

## SimpleImputer._dense_fit#if:strategy == "mean"/elif:strategy == "constant"/return {lead}
for constant strategy, self.statistcs_ is used to store
fill_value in each column

## SimpleImputer.transform {doc}
Impute all missing values in `X`.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            The input data to complete.

        Returns
        -------
        X_imputed : {ndarray, sparse matrix} of shape \
                (n_samples, n_features_out)
            `X` with imputed values.
        

## SimpleImputer.transform#assign:missing_mask {lead}
compute mask before eliminating invalid features

## SimpleImputer.transform#if:self.strategy == "constant" or self.keep_empty_features {lead}
Decide whether to keep missing features

## SimpleImputer.transform#if:self.strategy == "constant" or self.keep_empty_features/else/assign:invalid_mask {lead}
same as np.isnan but also works for object dtypes

## SimpleImputer.transform#if:self.strategy == "constant" or self.keep_empty_features/else/if:invalid_mask.any()/if:self.verbose != "deprecated" and self.verbose/if:hasattr(self, "feature_names_in_") {lead}
use feature names warning if features are provided

## SimpleImputer.transform#if:sp.issparse(X) {lead}
Do actual imputation

## SimpleImputer.transform#if:sp.issparse(X)/if:self.missing_values == 0/else/if:valid_statistics_indexes is None {lead}
if no invalid statistics are found, use the mask computed
before, else recompute mask

## SimpleImputer.transform#if:sp.issparse(X)/else/if:valid_statistics_indexes is None {lead}
use mask computed before eliminating invalid mask

## SimpleImputer.inverse_transform {doc}
Convert the data back to the original representation.

        Inverts the `transform` operation performed on an array.
        This operation can only be performed after :class:`SimpleImputer` is
        instantiated with `add_indicator=True`.

        Note that `inverse_transform` can only invert the transform in
        features that have binary indicators for missing values. If a feature
        has no missing values at `fit` time, the feature won't have a binary
        indicator, and the imputation done at `transform` time won't be
        inverted.

        .. versionadded:: 0.24

        Parameters
        ----------
        X : array-like of shape \
                (n_samples, n_features + n_features_missing_indicator)
            The imputed data to be reverted to original data. It has to be
            an augmented array of imputed data and the missing indicator mask.

        Returns
        -------
        X_original : ndarray of shape (n_samples, n_features)
            The original `X` with missing values as it was prior
            to imputation.
        

## SimpleImputer.get_feature_names_out {doc}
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
        

## MissingIndicator._get_missing_features_info {doc}
Compute the imputer mask and the indices of the features
        containing missing values.

        Parameters
        ----------
        X : {ndarray, sparse matrix} of shape (n_samples, n_features)
            The input data with missing values. Note that `X` has been
            checked in :meth:`fit` and :meth:`transform` before to call this
            function.

        Returns
        -------
        imputer_mask : {ndarray, sparse matrix} of shape \
        (n_samples, n_features)
            The imputer mask of the original data.

        features_with_missing : ndarray of shape (n_features_with_missing)
            The features containing missing values.
        

## MissingIndicator._validate_input#if:sp.issparse(X) and self.missing_values == 0/raise:ValueError {lead}
missing_values = 0 not allowed with sparse data as it would
force densification

## MissingIndicator._fit {doc}
Fit the transformer on `X`.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Input data, where `n_samples` is the number of samples and
            `n_features` is the number of features.
            If `precomputed=True`, then `X` is a mask of the input data.

        precomputed : bool
            Whether the input data is a mask.

        Returns
        -------
        imputer_mask : {ndarray, sparse matrix} of shape (n_samples, \
        n_features)
            The imputer mask of the original data.
        

## MissingIndicator._fit#if:not self._precomputed {lead}
Need not validate X again as it would have already been validated
in the Imputer calling MissingIndicator

## MissingIndicator._fit#if:not self._precomputed/else/call:self._check_n_features {lead}
only create `n_features_in_` in the precomputed case

## MissingIndicator.fit {doc}
Fit the transformer on `X`.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Input data, where `n_samples` is the number of samples and
            `n_features` is the number of features.

        y : Ignored
            Not used, present for API consistency by convention.

        Returns
        -------
        self : object
            Fitted estimator.
        

## MissingIndicator.transform {doc}
Generate missing values indicator for `X`.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input data to complete.

        Returns
        -------
        Xt : {ndarray, sparse matrix} of shape (n_samples, n_features) \
        or (n_samples, n_features_with_missing)
            The missing indicator for input data. The data type of `Xt`
            will be boolean.
        

## MissingIndicator.transform#if:not self._precomputed {lead}
Need not validate X again as it would have already been validated
in the Imputer calling MissingIndicator

## MissingIndicator.fit_transform {doc}
Generate missing values indicator for `X`.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input data to complete.

        y : Ignored
            Not used, present for API consistency by convention.

        Returns
        -------
        Xt : {ndarray, sparse matrix} of shape (n_samples, n_features) \
        or (n_samples, n_features_with_missing)
            The missing indicator for input data. The data type of `Xt`
            will be boolean.
        

## MissingIndicator.get_feature_names_out {doc}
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
        
