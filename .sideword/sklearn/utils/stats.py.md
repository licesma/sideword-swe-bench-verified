---
style: numpy
---

## _weighted_percentile {doc}
Compute weighted percentile

    Computes lower weighted percentile. If `array` is a 2D array, the
    `percentile` is computed along the axis 0.

        .. versionchanged:: 0.24
            Accepts 2D `array`.

    Parameters
    ----------
    array : 1D or 2D array
        Values to take the weighted percentile of.

    sample_weight: 1D or 2D array
        Weights for each value in `array`. Must be same shape as `array` or
        of shape `(array.shape[0],)`.

    percentile: int or float, default=50
        Percentile to compute. Must be value between 0 and 100.

    Returns
    -------
    percentile : int if `array` 1D, ndarray if `array` 2D
        Weighted percentile.
    

## _weighted_percentile#if:array.shape != sample_weight.shape and array.shape[0] == sample_weight.shape[0] {lead}
When sample_weight 1D, repeat for each array.shape[1]

## _weighted_percentile#assign:weight_cdf {lead}
Find index of median prediction for each sample

## _weighted_percentile#assign:mask {lead}
For percentile=0, ignore leading observations with sample_weight=0. GH20528

## _weighted_percentile#assign:max_idx {lead}
In rare cases, percentile_idx equals to sorted_idx.shape[0]
