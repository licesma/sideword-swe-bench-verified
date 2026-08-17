---
style: numpy
---

## QUANTILE_METHODS {lead}
Weighted quantile methods are a subset of the numpy supported quantile methods.

## Weighted {doc}
An object that implements weighted operations.

    You should create a Weighted object by using the ``DataArray.weighted`` or
    ``Dataset.weighted`` methods.

    See Also
    --------
    Dataset.weighted
    DataArray.weighted
    

## Weighted.__init__ {doc}

        Create a Weighted object

        Parameters
        ----------
        obj : DataArray or Dataset
            Object over which the weighted reduction operation is applied.
        weights : DataArray
            An array of weights associated with the values in the obj.
            Each value in the obj contributes to the reduction operation
            according to its associated weight.

        Notes
        -----
        ``weights`` must be a ``DataArray`` and cannot contain missing values.
        Missing values can be replaced by ``weights.fillna(0)``.
        

## Weighted.__init__._weight_check#if:duck_array_ops.isnull(w).any() {lead}
Ref https://github.com/pydata/xarray/pull/4559/files#r515968670

## Weighted.__init__#if:is_duck_dask_array(weights.data)/assign:weights {lead}
assign to copy - else the check is not triggered

## Weighted._check_dim {doc}
raise an error if any dimension is missing

## Weighted._reduce {doc}
reduce using dot; equivalent to (da * weights).sum(dim, skipna)

        for internal use only
        

## Weighted._reduce#if:dim is None {lead}
need to infer dims as we use `dot`

## Weighted._reduce#if:skipna or (skipna is None and da.dtype.kind in "cfO") {lead}
need to mask invalid values in da, as `dot` does not implement skipna

## Weighted._reduce#return {lead}
`dot` does not broadcast arrays, so this avoids creating a large
DataArray (if `weights` has additional dimensions)

## Weighted._sum_of_weights {doc}
Calculate the sum of weights, accounting for missing values

## Weighted._sum_of_weights#assign:mask {lead}
we need to mask data values that are nan; else the weights are wrong

## Weighted._sum_of_weights#if:self.weights.dtype == bool {lead}
bool -> int, because ``xr.dot([True, True], [True, True])`` -> True
(and not 2); GH4074

## Weighted._sum_of_weights#assign:valid_weights {lead}
0-weights are not valid

## Weighted._sum_of_squares {doc}
Reduce a DataArray by a weighted ``sum_of_squares`` along some dimension(s).

## Weighted._weighted_sum {doc}
Reduce a DataArray by a weighted ``sum`` along some dimension(s).

## Weighted._weighted_mean {doc}
Reduce a DataArray by a weighted ``mean`` along some dimension(s).

## Weighted._weighted_var {doc}
Reduce a DataArray by a weighted ``var`` along some dimension(s).

## Weighted._weighted_std {doc}
Reduce a DataArray by a weighted ``std`` along some dimension(s).

## Weighted._weighted_quantile {doc}
Apply a weighted ``quantile`` to a DataArray along some dimension(s).

## Weighted._weighted_quantile._get_h {doc}
Return the interpolation parameter.

## Weighted._weighted_quantile._get_h#if:method == "linear" {lead}
Note that options are not yet exposed in the public API.

## Weighted._weighted_quantile._weighted_quantile_1d#assign:is_nan {lead}
This algorithm has been adapted from:
  https://aakinshin.net/posts/weighted-quantiles/#reference-implementation

## Weighted._weighted_quantile._weighted_quantile_1d#if:skipna/assign:not_nan {lead}
Remove nans from data and weights

## Weighted._weighted_quantile._weighted_quantile_1d#if:skipna/elif:is_nan.any()/return {lead}
Return nan if data contains any nan

## Weighted._weighted_quantile._weighted_quantile_1d#assign:nonzero_weights {lead}
Filter out data (and weights) associated with zero weights, which also flattens them

## Weighted._weighted_quantile._weighted_quantile_1d#if:n == 0/return {lead}
Possibly empty after nan or zero weight filtering above

## Weighted._weighted_quantile._weighted_quantile_1d#assign:nw {lead}
Kish's effective sample size

## Weighted._weighted_quantile._weighted_quantile_1d#assign:sorter {lead}
Sort data and weights

## Weighted._weighted_quantile._weighted_quantile_1d#assign:weights~3 {lead}
Normalize and sum the weights

## Weighted._weighted_quantile._weighted_quantile_1d#assign:q {lead}
Vectorize the computation by transposing q with respect to weights

## Weighted._weighted_quantile._weighted_quantile_1d#assign:h {lead}
Get the interpolation parameter for each q

## Weighted._weighted_quantile._weighted_quantile_1d#assign:u {lead}
Find the samples contributing to the quantile computation (at *positions* between (h-1)/nw and h/nw)

## Weighted._weighted_quantile._weighted_quantile_1d#assign:v {lead}
Compute their relative weight

## Weighted._weighted_quantile._weighted_quantile_1d#return {lead}
Apply the weights

## Weighted._weighted_quantile#assign:dim {lead}
To satisfy mypy

## Weighted._weighted_quantile#assign:da, weights~1 {lead~1}
need to align *and* broadcast
- `_weighted_quantile_1d` requires arrays with the same shape
- broadcast does an outer join, which can introduce NaN to weights
- therefore we first need to do align(..., join="inner")

## Weighted._weighted_quantile#assign:da, weights~1 {lead~2}
TODO: use broadcast(..., join="inner") once available
see https://github.com/pydata/xarray/issues/6304

## Weighted.__repr__ {doc}
provide a nice str repr of our Weighted object
