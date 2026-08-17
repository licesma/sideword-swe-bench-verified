---
style: plain
---

## <module> {doc}
xarray specific universal functions

Handles unary and binary operations for the following types, in ascending
priority order:
- scalars
- numpy.ndarray
- dask.array.Array
- xarray.Variable
- xarray.DataArray
- xarray.Dataset
- xarray.core.groupby.GroupBy

Once NumPy 1.10 comes out with support for overriding ufuncs, this module will
hopefully no longer be necessary.


## _UFuncDispatcher {doc}
Wrapper for dispatching ufuncs.

## _UFuncDispatcher.__call__#if:len(args) > 2 or len(args) == 0/else {trail}
len(args) = 2
