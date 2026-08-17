---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This module contains functions for computing robust statistics using
Tukey's biweight function.


## biweight_location#if:axis is not None~1/assign:M/arg:M {trail}
NUMPY_LT_1_18

## biweight_location#assign:d {lead}
set up the differences

## biweight_location#assign:mad {lead}
set up the weighting

## biweight_location#if:axis is None and (mad == 0. or np.isnan(mad)) {lead}
mad = 0 means data is constant or mostly constant
mad = np.nan means data contains NaNs and ignore_nan=False

## biweight_location#if:axis is not None~2/assign:mad/arg:mad {trail}
NUMPY_LT_1_18

## biweight_location#with:np.errstate(invalid='ignore') {lead}
now remove the outlier points
ignore RuntimeWarnings for comparisons with NaN data values

## biweight_location#with:np.errstate(divide='ignore', invalid='ignore')~2 {lead}
If mad == 0 along the specified ``axis`` in the input data, return
the median value along that axis.
Ignore RuntimeWarnings for divide by zero

## biweight_location#with:np.errstate(divide='ignore', invalid='ignore')~2/if:isinstance(data, np.ma.MaskedArray)/assign:where_func {trail}
return MaskedArray

## biweight_midvariance#if:axis is not None/assign:M/arg:M {trail}
NUMPY_LT_1_18

## biweight_midvariance#assign:d {lead}
set up the differences

## biweight_midvariance#assign:mad {lead}
set up the weighting

## biweight_midvariance#if:axis is None/if:mad == 0. or np.isnan(mad) {lead}
data is constant or mostly constant OR
data contains NaNs and ignore_nan=False

## biweight_midvariance#if:axis is None/if:mad == 0. or np.isnan(mad)/return {trail}
variance units

## biweight_midvariance#if:axis is None/else/assign:mad/arg:mad {trail}
NUMPY_LT_1_18

## biweight_midvariance#with:np.errstate(invalid='ignore') {lead}
now remove the outlier points
ignore RuntimeWarnings for comparisons with NaN data values

## biweight_midvariance#if:isinstance(mask, np.ma.MaskedArray)/assign:mask/arg:fill_value {trail}
exclude masked data values

## biweight_midvariance#if:modify_sample_size/else/assign:include_mask {lead}
set good values to 1, bad values to 0

## biweight_midvariance#with:np.errstate(divide='ignore', invalid='ignore')~2 {lead}
If mad == 0 along the specified ``axis`` in the input data, return
0.0 along that axis.
Ignore RuntimeWarnings for divide by zero.

## biweight_midvariance#with:np.errstate(divide='ignore', invalid='ignore')~2/if:isinstance(data, np.ma.MaskedArray)/assign:where_func {trail}
return MaskedArray

## biweight_midcovariance#if:data.ndim == 1 {lead}
ensure data is 2D

## biweight_midcovariance#if:M is None {lead}
estimate location if not given

## biweight_midcovariance#assign:d {lead}
set up the differences

## biweight_midcovariance#assign:mad {lead}
set up the weighting

## biweight_midcovariance#with:np.errstate(invalid='ignore') {lead}
now remove the outlier points
ignore RuntimeWarnings for comparisons with NaN data values
