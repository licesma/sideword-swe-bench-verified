---
style: numpy
---

## <module> {doc}
Compatibility module defining operations on duck numpy-arrays.

Currently, this means Dask or NumPy arrays. None of these functions should
accept or return xarray objects.


## _dask_or_eager_func {doc}
Create a function that dispatches to dask for dask array inputs.

## pandas_isnull {lead}
Requires special-casing because pandas won't automatically dispatch to dask.isnull via NEP-18

## <module>#assign:around.__doc__~1 {lead}
np.around has failing doctests, overwrite it so they pass:
https://github.com/numpy/numpy/issues/19759

## isnull#if:issubclass(scalar_type, (np.datetime64, np.timedelta64))/return {lead}
datetime types use NaT for null
note: must check timedelta64 before integers, because currently
timedelta64 inherits from np.integer

## isnull#if:issubclass(scalar_type, (np.datetime64, np.timedelta64))/elif:issubclass(scalar_type, np.inexact)/assign:xp {lead}
float types use NaN for null

## isnull#if:issubclass(scalar_type, (np.datetime64, np.timedelta64))/elif:issubclass(scalar_type, (np.bool_, np.integer, np.character, np.void))/return {lead}
these types cannot represent missing values

## isnull#if:issubclass(scalar_type, (np.datetime64, np.timedelta64))/else/if:isinstance(data, np.ndarray) {lead}
at this point, array should have dtype=object

## isnull#if:issubclass(scalar_type, (np.datetime64, np.timedelta64))/else/if:isinstance(data, np.ndarray)/else/return {lead}
Not reachable yet, but intended for use with other duck array
types. For full consistency with pandas, we should accept None as
a null value as well as NaN, but it isn't clear how to do this
with duck typing.

## masked_invalid {lead}
TODO replace with simply np.ma.masked_invalid once numpy/numpy#16022 is fixed

## cumulative_trapezoid#assign:pads {lead}
Pad so that 'axis' has same length in result as it did in y

## as_shared_dtype {doc}
Cast a arrays to a shared dtype using xarray's type promotion rules.

## as_shared_dtype#assign:out_type {lead}
Pass arrays directly instead of dtypes to result_type so scalars
get handled properly.
Note that result_type() safely gets the dtype from dask arrays without
evaluating them.

## lazy_array_equiv {doc}
Like array_equal, but doesn't actually compare values.
    Returns True when arr1, arr2 identical or their dask tokens are equal.
    Returns False when shapes are not equal.
    Returns None when equality cannot determined: one or both of arr1, arr2 are numpy arrays;
    or their dask tokens are not equal
    

## lazy_array_equiv#if:dask_available and is_duck_dask_array(arr1) and is_duck_dask_array(arr2)/if:tokenize(arr1) == tokenize(arr2) {lead}
GH3068, GH4221

## allclose_or_equiv {doc}
Like np.allclose, but also allows values to be NaN in both arrays

## array_equiv {doc}
Like np.array_equal, but also allows values to be NaN in both arrays

## array_notnull_equiv {doc}
Like np.array_equal, but also allows values to be NaN in either or both
    arrays
    

## count {doc}
Count the number of non-NA in this array along the given axis or axes

## where {doc}
Three argument where() with better dtype promotion rules.

## fillna#return {lead}
we need to pass data first so pint has a chance of returning the
correct unit
TODO: revert after https://github.com/hgrecco/pint/issues/1019 is fixed

## concatenate {doc}
concatenate() with better dtype promotion rules.

## stack {doc}
stack() with better dtype promotion rules.

## _create_nan_agg_method.f#if:invariant_0d and axis == () {lead}
The data is invariant in the case of 0d data, so do not
change the data (and dtype)
See https://github.com/pydata/xarray/issues/4885

## _create_nan_agg_method.f#try/except:AttributeError/try {trail}
dask/dask#3133 dask sometimes needs dtype argument

## _create_nan_agg_method.f#try/except:AttributeError/try/return {lead}
if func does not accept dtype, then raises TypeError

## argmax {lead}
Attributes `numeric_only`, `available_min_count` is used for docs.
See ops.inject_reduce_methods

## _datetime_nanmin {doc}
nanmin() function for datetime64.

    Caveats that this function deals with:

    - In numpy < 1.18, min() on datetime64 incorrectly ignores NaT
    - numpy nanmin() don't work on datetime64 (all versions at the moment of writing)
    - dask min() does not work on datetime64 (all versions at the moment of writing)
    

## _datetime_nanmin#assign:array~1 {lead}
(NaT).astype(float) does not produce NaN...

## _datetime_nanmin#return {lead}
...but (NaN).astype("M8") does produce NaT

## datetime_to_numeric {doc}
Convert an array containing datetime-like data to numerical values.
    Convert the datetime array to a timedelta relative to an offset.
    Parameters
    ----------
    array : array-like
        Input data
    offset : None, datetime or cftime.datetime
        Datetime offset. If None, this is set by default to the array's minimum
        value to reduce round off errors.
    datetime_unit : {None, Y, M, W, D, h, m, s, ms, us, ns, ps, fs, as}
        If not None, convert output to a given datetime unit. Note that some
        conversions are not allowed due to non-linear relationships between units.
    dtype : dtype
        Output dtype.
    Returns
    -------
    array
        Numerical representation of datetime object relative to an offset.
    Notes
    -----
    Some datetime unit conversions won't work, for example from days to years, even
    though some calendars would allow for them (e.g. no_leap). This is because there
    is no `cftime.timedelta` object.
    

## datetime_to_numeric#if:offset is None {lead}
Set offset to minimum if not given

## datetime_to_numeric#if:is_duck_dask_array(array) and np.issubdtype(array.dtype, object) {lead~1}
Compute timedelta object.
For np.datetime64, this can silently yield garbage due to overflow.
One option is to enforce 1970-01-01 as the universal offset.

## datetime_to_numeric#if:is_duck_dask_array(array) and np.issubdtype(array.dtype, object) {lead~2}
This map_blocks call is for backwards compatibility.
dask == 2021.04.1 does not support subtracting object arrays
which is required for cftime

## datetime_to_numeric#if:not hasattr(array, "dtype") {lead}
Scalar is converted to 0d-array

## datetime_to_numeric#if:array.dtype.kind in "O" {lead}
Convert timedelta objects to float by first converting to microseconds.

## datetime_to_numeric#if:array.dtype.kind in "O"/elif:array.dtype.kind in "mM" {lead}
Convert np.NaT to np.nan

## datetime_to_numeric#if:array.dtype.kind in "O"/elif:array.dtype.kind in "mM"/if:datetime_unit {lead}
Convert to specified timedelta units.

## timedelta_to_numeric {doc}
Convert a timedelta-like object to numerical values.

    Parameters
    ----------
    value : datetime.timedelta, numpy.timedelta64, pandas.Timedelta, str
        Time delta representation.
    datetime_unit : {Y, M, W, D, h, m, s, ms, us, ns, ps, fs, as}
        The time units of the output values. Note that some conversions are not allowed due to
        non-linear relationships between units.
    dtype : type
        The output data type.

    

## np_timedelta64_to_float {doc}
Convert numpy.timedelta64 to float.

    Notes
    -----
    The array is first converted to microseconds, which is less likely to
    cause overflow errors.
    

## pd_timedelta_to_float {doc}
Convert pandas.Timedelta to float.

    Notes
    -----
    Built on the assumption that pandas timedelta values are in nanoseconds,
    which is also the numpy default resolution.
    

## py_timedelta_to_float {doc}
Convert a timedelta object to a float, possibly at a loss of resolution.

## mean {doc}
inhouse mean that can handle np.datetime64 or cftime.datetime
    dtypes

## mean#if:array.dtype.kind in "Mm"/assign:dtype {lead}
xarray always uses np.datetime64[ns] for np.datetime64 data

## cumprod {doc}
N-dimensional version of cumprod.

## cumsum {doc}
N-dimensional version of cumsum.

## first {doc}
Return the first non-NA elements in this array along the given axis

## first#if:(skipna or skipna is None) and values.dtype.kind not in "iSU"/call:_fail_on_dask_array_input_skipna {lead}
only bother for dtypes that can hold NaN

## last {doc}
Return the last non-NA elements in this array along the given axis

## last#if:(skipna or skipna is None) and values.dtype.kind not in "iSU"/call:_fail_on_dask_array_input_skipna {lead}
only bother for dtypes that can hold NaN

## least_squares {doc}
Return the coefficients and residuals of a least-squares fit.
