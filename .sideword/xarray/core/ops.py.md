---
style: numpy
---

## <module> {doc}
Define core operations for xarray objects.

TODO(shoyer): rewrite this module, making use of xarray.core.computation,
NumPy's __array_ufunc__ and mixin classes instead of the unintuitive "inject"
functions.


## bn {lead}
use numpy methods instead

## NUMPY_SAME_METHODS {lead}
methods which pass on the numpy return value unchanged
be careful not to list methods that we would want to wrap later

## NUMPY_UNARY_METHODS {lead}
methods which don't modify the data shape, so the result should still be
wrapped in an Variable/DataArray

## REDUCE_METHODS {lead}
methods which remove an axis

## NAN_CUM_METHODS#item:"cumsum" {post}
TODO: wrap take, dot, sort

## fillna {doc}
Fill missing values in this object with data from the other object.
    Follows normal broadcasting and alignment rules.

    Parameters
    ----------
    join : {"outer", "inner", "left", "right"}, optional
        Method for joining the indexes of the passed objects along each
        dimension
        - "outer": use the union of object indexes
        - "inner": use the intersection of object indexes
        - "left": use indexes from the first object with each dimension
        - "right": use indexes from the last object with each dimension
        - "exact": raise `ValueError` instead of aligning when indexes to be
          aligned are not equal
    dataset_join : {"outer", "inner", "left", "right"}, optional
        Method for joining variables of Dataset objects with mismatched
        data variables.
        - "outer": take variables from both Dataset objects
        - "inner": take only overlapped variables
        - "left": take only variables from the first object
        - "right": take only variables from the last object
    

## where_method {doc}
Return elements from `self` or `other` depending on `cond`.

    Parameters
    ----------
    cond : DataArray or Dataset with boolean dtype
        Locations at which to preserve this objects values.
    other : scalar, DataArray or Dataset, optional
        Value to use for locations in this object where ``cond`` is False.
        By default, inserts missing values.

    Returns
    -------
    Same type as caller.
    

## where_method#assign:join {lead}
alignment for three arguments is complicated, so don't support it yet

## _func_slash_method_wrapper#if:name is None {lead}
try to wrap a method, but if not found use the function
this is useful when patching in a function as both a DataArray and
Dataset method

## inject_binary_ops#for:name in NUM_BINARY_OPS/call:setattr {lead}
only numeric operations have in-place and reflexive variants

## inject_all_ops_and_reduce_methods#assign:cls.__array_priority__ {lead}
prioritize our operations over those of numpy.ndarray (priority=1)
and numpy.matrix (priority=10)

## inject_all_ops_and_reduce_methods#for:name in UNARY_OPS {lead}
patch in standard special operations

## inject_all_ops_and_reduce_methods#for:name in NUMPY_UNARY_METHODS {lead}
patch in numpy/pandas methods

## inject_all_ops_and_reduce_methods#if:array_only/for:name in NUMPY_SAME_METHODS {lead}
these methods don't return arrays of the same shape as the input, so
don't try to patch these in for Dataset objects
