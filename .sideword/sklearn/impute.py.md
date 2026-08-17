---
style: numpy
---

## <module> {doc}
Transformers for missing value imputation

## <module> {lead}
Authors: Nicolas Tresegnie <nicolas.tresegnie@gmail.com>
         Sergey Feldman <sergeyfeldman@gmail.com>
License: BSD 3 clause

## _get_mask {doc}
Compute the boolean mask X == missing_values.

## _get_mask#if:is_scalar_nan(value_to_mask)/if:X.dtype.kind == "f"/elif:X.dtype.kind in ("i", "u")/return {lead}
can't have NaNs in integer array.

## _get_mask#if:is_scalar_nan(value_to_mask)/if:X.dtype.kind == "f"/else/return {lead}
np.isnan does not work on object dtypes.

## _get_mask#if:is_scalar_nan(value_to_mask)/else/return {lead}
X == value_to_mask with object dytpes does not always perform
element-wise for old versions of numpy

## _most_frequent {doc}
Compute the most frequent value in a 1d array extended with
       [extra_value] * n_repeat, where extra_value is assumed to be not part
       of the array.

## _most_frequent#if:array.size > 0 {lead}
Compute the most frequent value in array only

## _most_frequent#if:array.size > 0/with:warnings.catch_warnings()/call:warnings.simplefilter {lead}
stats.mode raises a warning when input array contains objects due
to incapacity to detect NaNs. Irrelevant here since input array
has already been NaN-masked.

## _most_frequent#if:most_frequent_count == 0 and n_repeat == 0 {lead}
Compare to array + [extra_value] * n_repeat

## _most_frequent#if:most_frequent_count == 0 and n_repeat == 0/elif:most_frequent_count == n_repeat/if:most_frequent_value < extra_value {lead}
Ties the breaks. Copy the behaviour of scipy.stats.mode

## SimpleImputer.fit {doc}
Fit the imputer on X.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            Input data, where ``n_samples`` is the number of samples and
            ``n_features`` is the number of features.

        Returns
        -------
        self : SimpleImputer
        

## SimpleImputer.fit#if:self.fill_value is None {lead}
default fill_value is 0 for numerical input and "missing_value"
otherwise

## SimpleImputer.fit#if:self.strategy == "constant" and X.dtype.kind in ("i", "u", "f") and not isinstance(fill_value, numbers.Real) {lead}
fill_value should be numerical in case of numerical input

## SimpleImputer.fit#if:sparse.issparse(X)/if:self.missing_values == 0 {lead}
missing_values = 0 not allowed with sparse data as it would
force densification

## SimpleImputer._sparse_fit {doc}
Fit the transformer on sparse data.

## SimpleImputer._sparse_fit#if:strategy == "constant"/call:statistics.fill {lead}
for constant strategy, self.statistcs_ is used to store
fill_value in each column

## SimpleImputer._sparse_fit#if:strategy == "constant"/else/for:i in range(X.shape[1])/assign:mask_zeros {lead}
combine explicit and implicit zeros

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
scipy.stats.mstats.mode cannot be used because it will no work
properly if the first element is masked and if its frequency
is equal to the frequency of the most frequent valid element
See https://github.com/scipy/scipy/issues/2636

## SimpleImputer._dense_fit#if:strategy == "mean"/elif:strategy == "most_frequent"/assign:X {lead~2}
To be able access the elements by columns

## SimpleImputer._dense_fit#if:strategy == "mean"/elif:strategy == "constant" {lead}
Constant

## SimpleImputer._dense_fit#if:strategy == "mean"/elif:strategy == "constant"/return {lead}
for constant strategy, self.statistcs_ is used to store
fill_value in each column

## SimpleImputer.transform {doc}
Impute all missing values in X.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            The input data to complete.
        

## SimpleImputer.transform#if:self.strategy == "constant" {lead}
Delete the invalid columns if strategy is not constant

## SimpleImputer.transform#if:self.strategy == "constant"/else/assign:invalid_mask {lead}
same as np.isnan but also works for object dtypes

## SimpleImputer.transform#if:sparse.issparse(X) {lead}
Do actual imputation

## MissingIndicator._get_missing_features_info {doc}
Compute the imputer mask and the indices of the features
        containing missing values.

        Parameters
        ----------
        X : {ndarray or sparse matrix}, shape (n_samples, n_features)
            The input data with missing values. Note that ``X`` has been
            checked in ``fit`` and ``transform`` before to call this function.

        Returns
        -------
        imputer_mask : {ndarray or sparse matrix}, shape \
(n_samples, n_features) or (n_samples, n_features_with_missing)
            The imputer mask of the original data.

        features_with_missing : ndarray, shape (n_features_with_missing)
            The features containing missing values.

        

## MissingIndicator._get_missing_features_info#if:sparse.issparse(X) and self.missing_values != 0/assign:sparse_constructor {lead}
The imputer mask will be constructed with the same sparse format
as X.

## MissingIndicator._get_missing_features_info#if:sparse.issparse(X) and self.missing_values != 0/else/if:sparse.issparse(X)/assign:X {lead}
case of sparse matrix with 0 as missing values. Implicit and
explicit zeros are considered as missing values.

## MissingIndicator.fit {doc}
Fit the transformer on X.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            Input data, where ``n_samples`` is the number of samples and
            ``n_features`` is the number of features.

        Returns
        -------
        self : object
            Returns self.
        

## MissingIndicator.transform {doc}
Generate missing values indicator for X.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            The input data to complete.

        Returns
        -------
        Xt : {ndarray or sparse matrix}, shape (n_samples, n_features)
            The missing indicator for input data. The data type of ``Xt``
            will be boolean.

        

## MissingIndicator.fit_transform {doc}
Generate missing values indicator for X.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            The input data to complete.

        Returns
        -------
        Xt : {ndarray or sparse matrix}, shape (n_samples, n_features)
            The missing indicator for input data. The data type of ``Xt``
            will be boolean.

        
