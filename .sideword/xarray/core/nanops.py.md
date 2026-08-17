---
style: plain
---

## _replace_nan {doc}

    replace nan in a by val, and returns the replaced array and the nan
    position
    

## _maybe_null_out {doc}

    xarray version of pandas.core.nanops._maybe_null_out
    

## _maybe_null_out#if:hasattr(axis, "__len__") {trail}
if tuple or list

## _nan_argminmax_object {doc}
 In house nanargmin, nanargmax for object arrays. Always return integer
    type
    

## _nan_argminmax_object#if:(valid_count == 0).any() {lead}
TODO This will evaluate dask arrays and might be costly.

## _nan_minmax_object {doc}
 In house nanmin and nanmax for object array 

## _nan_minmax_object#if:not hasattr(data, "dtype") {trail}
scalar case

## _nan_minmax_object#if:not hasattr(data, "dtype")/return {lead}
we've computed a single min, max value of type object.
don't let np.array turn a tuple back into an array

## _nanmean_ddof_object {doc}
 In house nanmean. ddof argument will be used in _nanvar method 

## _nanmean_ddof_object#if:dtype is None and value.dtype.kind == "O" {lead}
As dtype inference is impossible for object dtype, we assume float
https://github.com/dask/dask/issues/3162

## nanmedian#if:axis is not None and len(np.atleast_1d(axis)) == a.ndim {lead}
The dask algorithm works by rechunking to one chunk along axis
Make sure we trigger the dask error when passing all dimensions
so that we don't rechunk the entire array to one chunk and
possibly blow memory
