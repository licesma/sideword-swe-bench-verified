---
style: plain
---

## dask_rolling_wrapper {doc}
Wrapper to apply bottleneck moving window funcs on dask arrays

## dask_rolling_wrapper#if:axis < 0 {lead}
inputs for overlap

## dask_rolling_wrapper#assign:ag {lead}
Create overlap array.

## dask_rolling_wrapper#assign:out {lead}
apply rolling func

## dask_rolling_wrapper#assign:result {lead}
trim array

## least_squares#if:skipna/else/assign:coeffs, residuals, _, _ {lead}
Residuals here are (1, 1) but should be (K,) as rhs is (N, K)
See issue dask/dask#6516

## push {doc}

    Dask-aware bottleneck.push
    

## push._fill_with_last_one#return {lead}
cumreduction apply the push func over all the blocks first so, the only missing part is filling
the missing values using the last data of the previous chunk

## push#if:n is not None and 0 < n < array.shape[axis] - 1/return {lead}
omit the forward fill that violate the limit

## push#return {lead}
The method parameter makes that the tests for python 3.7 fails.
