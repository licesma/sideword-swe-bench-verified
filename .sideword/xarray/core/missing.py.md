---
style: numpy
---

## _get_nan_block_lengths {doc}

    Return an object where each NaN element in 'obj' is replaced by the
    length of the gap the element is in.
    

## _get_nan_block_lengths#assign:index {lead}
make variable so that we get broadcasting for free

## _get_nan_block_lengths#assign:arange {lead}
algorithm from https://github.com/pydata/xarray/pull/3302#discussion_r324707072

## BaseInterpolator {doc}
Generic interpolator class for normalizing interpolation methods

## NumpyInterpolator {doc}
One-dimensional linear interpolation.

    See Also
    --------
    numpy.interp
    

## ScipyInterpolator {doc}
Interpolate a 1-D function using Scipy interp1d

    See Also
    --------
    scipy.interpolate.interp1d
    

## SplineInterpolator {doc}
One-dimensional smoothing spline fit to a given set of data points.

    See Also
    --------
    scipy.interpolate.UnivariateSpline
    

## _apply_over_vars_with_dim {doc}
Wrapper for datasets

## get_clean_interp_index {doc}
Return index to use for x values in interpolation or curve fitting.

    Parameters
    ----------
    arr : DataArray
        Array to interpolate or fit to a curve.
    dim : str
        Name of dimension along which to fit.
    use_coordinate : str or bool
        If use_coordinate is True, the coordinate that shares the name of the
        dimension along which interpolation is being performed will be used as the
        x values. If False, the x values are set as an equally spaced sequence.
    strict : bool
        Whether to raise errors if the index is either non-unique or non-monotonic (default).

    Returns
    -------
    Variable
        Numerical values for the x-coordinates.

    Notes
    -----
    If indexing is along the time dimension, datetime coordinates are converted
    to time deltas with respect to 1970-01-01.
    

## get_clean_interp_index#import:xarray.coding.cftimeindex {lead}
Question: If use_coordinate is a string, what role does `dim` play?

## get_clean_interp_index#if:use_coordinate is True/else {trail}
string

## get_clean_interp_index#if:isinstance(index, pd.MultiIndex) {lead}
TODO: index.name is None for multiindexes
set name for nice error messages below

## get_clean_interp_index#if:isinstance(index, (CFTimeIndex, pd.DatetimeIndex)) {lead}
Special case for non-standard calendar indexes
Numerical datetime values are defined with respect to 1970-01-01T00:00:00 in units of nanoseconds

## get_clean_interp_index#try {lead}
raise if index cannot be cast to a float (e.g. MultiIndex)

## get_clean_interp_index#try/except:(TypeError, ValueError)/raise:TypeError {lead}
pandas raises a TypeError
xarray/numpy raise a ValueError

## interp_na {doc}
Interpolate values according to different methods.

## interp_na#if:max_gap is not None~1/if:dim in self._indexes and isinstance( self._indexes[dim].to_pandas_index(), (pd.DatetimeIndex, CFTimeIndex) ) and use_coordinate/assign:max_gap {lead}
Convert to float

## interp_na#assign:index {lead}
method

## func_interpolate_na {doc}
helper function to apply interpolation along 1 dimension

## func_interpolate_na#assign:out {lead}
reversed arguments are so that attrs are preserved from da, not index
it would be nice if this wasn't necessary, works around:
"ValueError: assignment destination is read-only" in assignment below

## func_interpolate_na#assign:n_nans {lead}
fast track for no-nans, all nan but one, and all-nans cases

## _bfill {doc}
inverse of ffill

## _bfill#assign:arr~2 {lead}
fill

## _bfill#return {lead}
reverse back to original

## ffill {doc}
forward fill missing values

## ffill#assign:_limit {lead}
work around for bottleneck 178

## bfill {doc}
backfill missing values

## bfill#assign:_limit {lead}
work around for bottleneck 178

## _import_interpolant {doc}
Import interpolant from scipy.interpolate.

## _get_interpolator {doc}
helper function to select the appropriate interpolator class

    returns interpolator class and keyword arguments for the class
    

## _get_interpolator#if:method == "linear" and not kwargs.get("fill_value", None) == "extrapolate" and not vectorizeable_only {lead}
prioritize scipy.interpolate

## _get_interpolator_nd {doc}
helper function to select the appropriate interpolator class

    returns interpolator class and keyword arguments for the class
    

## _get_valid_fill_mask {doc}
helper function to determine values that can be filled when limit is not
    None

## _get_valid_fill_mask#assign:new_dim {lead}
we explicitly use construct method to avoid copy.

## _localize {doc}
Speed up for linear and nearest neighbor method.
    Only consider a subspace that is needed for the interpolation
    

## _floatize_x {doc}
Make x and new_x float.
    This is particularly useful for datetime dtype.
    x, new_x: tuple of np.ndarray
    

## _floatize_x#for:i in range(len(x))/if:_contains_datetime_like_objects(x[i])/assign:xmin {lead}
Scipy casts coordinates to np.float64, which is not accurate
enough for datetime64 (uses 64bit integer).
We assume that the most of the bits are used to represent the
offset (min(x)) and the variation (x - min(x)) can be
represented by float.

## interp {doc}
Make an interpolation of Variable

    Parameters
    ----------
    var : Variable
    indexes_coords
        Mapping from dimension name to a pair of original and new coordinates.
        Original coordinates should be sorted in strictly ascending order.
        Note that all the coordinates should be Variable objects.
    method : string
        One of {'linear', 'nearest', 'zero', 'slinear', 'quadratic',
        'cubic'}. For multidimensional interpolation, only
        {'linear', 'nearest'} can be used.
    **kwargs
        keyword arguments to be passed to scipy.interpolate

    Returns
    -------
    Interpolated Variable

    See Also
    --------
    DataArray.interp
    Dataset.interp
    

## interp#assign:kwargs["bounds_error"] {lead}
default behavior

## interp#for:indexes_coords in decompose_interp(indexes_coords) {lead}
decompose the interpolation into a succession of independent interpolation

## interp#for:indexes_coords in decompose_interp(indexes_coords)/assign:dims {lead}
target dimensions

## interp#for:indexes_coords in decompose_interp(indexes_coords)/assign:broadcast_dims {lead}
transpose to make the interpolated axis to the last position

## interp#for:indexes_coords in decompose_interp(indexes_coords)/assign:out_dims {lead}
dimension of the output array

## interp_func {doc}

    multi-dimensional interpolation for array-like. Interpolated axes should be
    located in the last position.

    Parameters
    ----------
    var : np.ndarray or dask.array.Array
        Array to be interpolated. The final dimension is interpolated.
    x : a list of 1d array.
        Original coordinates. Should not contain NaN.
    new_x : a list of 1d array
        New coordinates. Should not contain NaN.
    method : string
        {'linear', 'nearest', 'zero', 'slinear', 'quadratic', 'cubic'} for
        1-dimensional interpolation.
        {'linear', 'nearest'} for multidimensional interpolation
    **kwargs
        Optional keyword arguments to be passed to scipy.interpolator

    Returns
    -------
    interpolated: array
        Interpolated array

    Notes
    -----
    This requiers scipy installed.

    See Also
    --------
    scipy.interpolate.interp1d
    

## interp_func#if:is_duck_dask_array(var)/assign:x_arginds~1 {lead}
blockwise args format

## interp_func#if:is_duck_dask_array(var)/assign:localize {lead}
if useful, re-use localize for each chunk of new_x

## interp_func#if:is_duck_dask_array(var)/if:not issubclass(var.dtype.type, np.inexact) {lead}
scipy.interpolate.interp1d always forces to float.
Use the same check for blockwise as well:

## interp_func#if:is_duck_dask_array(var)/if:mod_version("dask") < Version("2020.12")/assign:meta {lead}
Using meta and dtype at the same time doesn't work.
Remove this whenever the minimum requirement for dask is 2020.12:

## _interp1d#assign:x, new_x {lead}
x, new_x are tuples of size 1.

## _interpnd#assign:var {lead}
move the interpolation axes to the start position

## _interpnd#assign:xi {lead}
stack new_x to 1 vector, with reshape

## _interpnd#assign:rslt~2 {lead}
move back the interpolation axes to the last position

## _dask_aware_interpnd {doc}
Wrapper for `_interpnd` through `blockwise`

    The first half arrays in `coords` are original coordinates,
    the other half are destination coordinates
    

## _dask_aware_interpnd#assign:x {lead}
_interpnd expect coords to be Variables

## _dask_aware_interpnd#if:localize/assign:var~1 {lead}
_localize expect var to be a Variable

## _dask_aware_interpnd#if:localize/assign:var, indexes_coords {lead}
simple speed up for the local interpolation

## _dask_aware_interpnd#if:localize/assign:var~2 {lead}
put var back as a ndarray

## decompose_interp {doc}
Decompose the interpolation into a succession of independent interpolation keeping the order

## decompose_interp#for:i, index_coords in enumerate(indexes_coords.items())/if:not s_partial_dest_dims.intersection(s_other_dims)/yield {lead}
this interpolation is orthogonal to the rest
