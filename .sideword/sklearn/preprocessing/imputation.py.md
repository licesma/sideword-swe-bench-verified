---
style: numpy
---

## <module> {lead}
Authors: Nicolas Tresegnie <nicolas.tresegnie@gmail.com>
License: BSD 3 clause

## _get_mask {doc}
Compute the boolean mask X == missing_values.

## _most_frequent {doc}
Compute the most frequent value in a 1d array extended with
       [extra_value] * n_repeat, where extra_value is assumed to be not part
       of the array.

## _most_frequent#if:array.size > 0 {lead}
Compute the most frequent value in array only

## _most_frequent#if:most_frequent_count == 0 and n_repeat == 0 {lead}
Compare to array + [extra_value] * n_repeat

## _most_frequent#if:most_frequent_count == 0 and n_repeat == 0/elif:most_frequent_count == n_repeat/if:most_frequent_value < extra_value {lead}
Ties the breaks. Copy the behaviour of scipy.stats.mode

## Imputer {doc}
Imputation transformer for completing missing values.

    Read more in the :ref:`User Guide <imputation>`.

    Parameters
    ----------
    missing_values : integer or "NaN", optional (default="NaN")
        The placeholder for the missing values. All occurrences of
        `missing_values` will be imputed. For missing values encoded as np.nan,
        use the string value "NaN".

    strategy : string, optional (default="mean")
        The imputation strategy.

        - If "mean", then replace missing values using the mean along
          the axis.
        - If "median", then replace missing values using the median along
          the axis.
        - If "most_frequent", then replace missing using the most frequent
          value along the axis.

    axis : integer, optional (default=None)
        The axis along which to impute.

        - If `axis=0`, then impute along columns.
        - If `axis=1`, then impute along rows.

        .. deprecated:: 0.20
           Parameter ``axis`` has been deprecated in 0.20 and will be removed
           in 0.22. Future (and default) behavior is equivalent to ``axis=0``
           (impute along columns). Row-wise imputation can be performed with
           FunctionTransformer (e.g.,
           ``FunctionTransformer(lambda X: Imputer().fit_transform(X.T).T)``).

    verbose : integer, optional (default=0)
        Controls the verbosity of the imputer.

    copy : boolean, optional (default=True)
        If True, a copy of X will be created. If False, imputation will
        be done in-place whenever possible. Note that, in the following cases,
        a new copy will always be made, even if `copy=False`:

        - If X is not an array of floating values;
        - If X is sparse and `missing_values=0`;
        - If `axis=0` and X is encoded as a CSR matrix;
        - If `axis=1` and X is encoded as a CSC matrix.

    Attributes
    ----------
    statistics_ : array of shape (n_features,)
        The imputation fill value for each feature if axis == 0.

    Notes
    -----
    - When ``axis=0``, columns which only contained missing values at `fit`
      are discarded upon `transform`.
    - When ``axis=1``, an exception is raised if there are rows for which it is
      not possible to fill in the missing values (e.g., because they only
      contain missing values).
    

## Imputer.fit {doc}
Fit the imputer on X.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            Input data, where ``n_samples`` is the number of samples and
            ``n_features`` is the number of features.

        Returns
        -------
        self : Imputer
        

## Imputer.fit#assign:allowed_strategies {lead}
Check parameters

## Imputer.fit#if:self._axis == 0 {lead}
Since two different arrays can be provided in fit(X) and
transform(X), the imputation data will be computed in transform()
when the imputation is done per sample (i.e., when axis=1).

## Imputer._sparse_fit {doc}
Fit the transformer on sparse data.

## Imputer._sparse_fit#if:axis == 1 {lead}
Imputation is done "by column", so if we want to do it
by row we only need to convert the matrix to csr format.

## Imputer._sparse_fit#if:missing_values == 0 {lead}
Count the zeros

## Imputer._sparse_fit#if:strategy == "mean" {lead}
Mean

## Imputer._sparse_fit#if:strategy == "mean"/if:missing_values != 0/assign:mask_missing_values {lead}
Mask the missing elements

## Imputer._sparse_fit#if:strategy == "mean"/if:missing_values != 0/assign:new_data {lead}
Sum only the valid elements

## Imputer._sparse_fit#if:strategy == "mean"/if:missing_values != 0/assign:mask_non_zeros {lead}
Count the elements != 0

## Imputer._sparse_fit#if:strategy == "mean"/with:np.errstate(all="ignore") {lead}
Ignore the error, columns with a np.nan statistics_
are not an error at this point. These columns will
be removed in transform

## Imputer._sparse_fit#if:strategy == "mean"/else {lead}
Median + Most frequent

## Imputer._sparse_fit#if:strategy == "mean"/else/assign:columns_all {lead}
Remove the missing values, for each column

## Imputer._sparse_fit#if:strategy == "mean"/else/assign:columns {lead}
astype necessary for bug in numpy.hsplit before v1.9

## Imputer._sparse_fit#if:strategy == "mean"/else/if:strategy == "median" {lead}
Median

## Imputer._sparse_fit#if:strategy == "mean"/else/if:strategy == "median"/elif:strategy == "most_frequent" {lead}
Most frequent

## Imputer._dense_fit {doc}
Fit the transformer on dense data.

## Imputer._dense_fit#if:strategy == "mean" {lead}
Mean

## Imputer._dense_fit#if:strategy == "mean"/assign:mean {lead}
Avoid the warning "Warning: converting a masked element to nan."

## Imputer._dense_fit#if:strategy == "mean"/elif:strategy == "median" {lead}
Median

## Imputer._dense_fit#if:strategy == "mean"/elif:strategy == "median"/if:tuple(int(v) for v in np.__version__.split('.')[:2]) < (1, 5)/assign:masked_X.mask {lead}
In old versions of numpy, calling a median on an array
containing nans returns nan. This is different is
recent versions of numpy, which we want to mimic

## Imputer._dense_fit#if:strategy == "mean"/elif:strategy == "median"/assign:median {lead}
Avoid the warning "Warning: converting a masked element to nan."

## Imputer._dense_fit#if:strategy == "mean"/elif:strategy == "most_frequent" {lead}
Most frequent

## Imputer._dense_fit#if:strategy == "mean"/elif:strategy == "most_frequent"/if:axis == 0 {lead~1}
scipy.stats.mstats.mode cannot be used because it will no work
properly if the first element is masked and if its frequency
is equal to the frequency of the most frequent valid element
See https://github.com/scipy/scipy/issues/2636

## Imputer._dense_fit#if:strategy == "mean"/elif:strategy == "most_frequent"/if:axis == 0 {lead~2}
To be able access the elements by columns

## Imputer.transform {doc}
Impute all missing values in X.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape = [n_samples, n_features]
            The input data to complete.
        

## Imputer.transform#if:self._axis == 0/else {lead}
Since two different arrays can be provided in fit(X) and
transform(X), the imputation data need to be recomputed
when the imputation is done per sample

## Imputer.transform#assign:invalid_mask {lead}
Delete the invalid rows/columns

## Imputer.transform#if:sparse.issparse(X) and self.missing_values != 0 {lead}
Do actual imputation
