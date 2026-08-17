---
style: numpy
---

## <module> {doc}

Functions for applying functions that act on arrays to xarray's labeled data.


## _UFuncSignature {doc}
Core dimensions signature for a given function.

    Based on the signature provided by generalized ufuncs in NumPy.

    Attributes
    ----------
    input_core_dims : tuple[tuple]
        Core dimension names on each input variable.
    output_core_dims : tuple[tuple]
        Core dimension names on each output variable.
    

## _UFuncSignature.to_gufunc_string {doc}
Create an equivalent signature string for a NumPy gufunc.

        Unlike __str__, handles dimensions that don't map to Python
        identifiers.
        

## result_name#assign:names {lead}
use the same naming heuristics as pandas:
https://github.com/blaze/blaze/issues/458#issuecomment-51936356

## _get_coords_list#for:arg in args/try/except:AttributeError/pass {trail}
skip this argument

## build_output_coords {doc}
Build output coordinates for an operation.

    Parameters
    ----------
    args : list
        List of raw operation arguments. Any valid types for xarray operations
        are OK, e.g., scalars, Variable, DataArray, Dataset.
    signature : _UfuncSignature
        Core dimensions signature for the operation.
    exclude_dims : set, optional
        Dimensions excluded from the operation. Coordinates along these
        dimensions are dropped.

    Returns
    -------
    Dictionary of Variable objects with merged coordinates.
    

## build_output_coords#if:len(coords_list) == 1 and not exclude_dims/assign:(unpacked_coords,) {lead}
we can skip the expensive merge

## build_output_coords#if:len(coords_list) == 1 and not exclude_dims/else/assign:merged_vars, unused_indexes {lead}
TODO: save these merged indexes, instead of re-computing them later

## apply_dataarray_vfunc {doc}
Apply a variable level function over DataArray, Variable and/or ndarray
    objects.
    

## apply_dict_of_variables_vfunc {doc}
Apply a variable level function over dicts of DataArray, DataArray,
    Variable and ndarray objects.
    

## _fast_dataset {doc}
Create a dataset as quickly as possible.

    Beware: the `variables` dict is modified INPLACE.
    

## apply_dataset_vfunc {doc}
Apply a variable level function over Dataset, dict of DataArray,
    DataArray, Variable and/or ndarray objects.
    

## apply_dataset_vfunc#assign:first_obj {trail}
we'll copy attrs from this in case keep_attrs=True

## _iter_over_selections {doc}
Iterate over selections of an xarray object in the provided order.

## apply_groupby_func {doc}
Apply a dataset or datarray level function over GroupBy, Dataset,
    DataArray, Variable and/or ndarray objects.
    

## broadcast_compat_data#if:new_dims == old_dims/return {lead}
optimize for the typical case

## broadcast_compat_data#assign:old_broadcast_dims {lead}
for consistency with numpy, keep broadcast dimensions to the left

## broadcast_compat_data#if:new_dims != reordered_dims/for:dim in new_dims/if:dim in set_old_dims/elif:key_parts/call:key_parts.append {lead}
no need to insert new axes at the beginning that are already
handled by broadcasting

## apply_variable_ufunc {doc}
Apply a ndarray level function over Variable and/or ndarray objects.
    

## apply_variable_ufunc.func#import:dask {lead}
todo: covers for https://github.com/dask/dask/pull/6207
 remove when minimal dask version >= 2.17.0

## apply_array_ufunc {doc}
Apply a ndarray level function over ndarray objects.

## apply_ufunc#if:dask == "parallelized" {lead}
handle dask_gufunc_kwargs

## apply_ufunc#if:dask == "parallelized"/if:meta is not None {lead}
todo: remove warnings after deprecation cycle

## apply_ufunc#if:any(isinstance(a, GroupBy) for a in args) {lead}
feed groupby-apply_ufunc through apply_groupby_func

## apply_ufunc#if:any(isinstance(a, GroupBy) for a in args)/elif:any(is_dict_like(a) for a in args) {lead}
feed datasets apply_variable_ufunc through apply_dataset_vfunc

## apply_ufunc#if:any(isinstance(a, GroupBy) for a in args)/elif:any(isinstance(a, DataArray) for a in args) {lead}
feed DataArray apply_variable_ufunc through apply_dataarray_vfunc

## apply_ufunc#if:any(isinstance(a, GroupBy) for a in args)/elif:any(isinstance(a, Variable) for a in args) {lead}
feed Variables directly through apply_variable_ufunc

## apply_ufunc#if:any(isinstance(a, GroupBy) for a in args)/else/return {lead}
feed anything else through apply_array_ufunc

## _cov_corr {doc}

    Internal method for xr.cov() and xr.corr() so only have to
    sanitize the input arrays once and we don't repeat code.
    

## _cov_corr#assign:da_a, da_b {lead}
1. Broadcast the two arrays

## _cov_corr#assign:valid_values {lead}
2. Ignore the nans

## _cov_corr#assign:demeaned_da_a {lead}
3. Detrend along the given dim

## _cov_corr#assign:cov {lead}
4. Compute covariance along the given dim
N.B. `skipna=False` is required or there is a bug when computing
auto-covariance. E.g. Try xr.cov(da,da) for
da = xr.DataArray([[1, 2], [1, np.nan]], dims=["x", "time"])

## _cov_corr#if:method == "cov"/else/assign:da_a_std {lead}
compute std + corr

## dot#if:dims is .../elif:dims is None/assign:dim_counts {lead}
find dimensions that occur more than one times

## dot#assign:dims/arg:dims {trail}
make dims a tuple

## dot#assign:broadcast_dims {lead}
dimensions to be parallelized

## dot#assign:subscripts_list {lead}
construct einsum subscripts, such as '...abc,...ab->...c'
Note: input_core_dims are always moved to the last position

## dot#if:join != "exact" {lead}
using "inner" emulates `(a * b).sum()` for all joins (except "exact")

## dot#assign:func {lead}
subscripts should be passed to np.einsum as arg, not as kwargs. We need
to construct a partial function for apply_ufunc to work.

## where#return {lead}
alignment for three arguments is complicated, so don't support it yet

## polyval {doc}
Evaluate a polynomial at specific values

    Parameters
    ----------
    coord : DataArray
        The 1D coordinate along which to evaluate the polynomial.
    coeffs : DataArray
        Coefficients of the polynomials.
    degree_dim : str, default: "degree"
        Name of the polynomial degree dimension in `coeffs`.

    See also
    --------
    xarray.DataArray.polyfit
    numpy.polyval
    

## _calc_idxminmax {doc}
Apply common operations for idxmin and idxmax.

## _calc_idxminmax#if:not array.ndim {lead}
This function doesn't make sense for scalars so don't try

## _calc_idxminmax#if:dim is not None/pass {trail}
Use the dim if available

## _calc_idxminmax#if:dim is not None/elif:array.ndim == 1/assign:dim {lead}
it is okay to guess the dim if there is only 1

## _calc_idxminmax#if:dim is not None/else/raise:ValueError {lead}
The dim is not specified and ambiguous.  Don't guess.

## _calc_idxminmax#assign:na_dtypes {lead}
These are dtypes with NaN values argmin and argmax can handle

## _calc_idxminmax#if:skipna or (skipna is None and array.dtype.kind in na_dtypes)~1/assign:allna {lead}
Need to skip NaN values since argmin and argmax can't handle them

## _calc_idxminmax#assign:indx {lead}
This will run argmin or argmax.

## _calc_idxminmax#if:isinstance(array.data, dask_array_type) {lead}
Handle dask arrays.

## _calc_idxminmax#if:isinstance(array.data, dask_array_type)/assign:res.name {lead}
we need to attach back the dim name

## _calc_idxminmax#if:isinstance(array.data, dask_array_type)/else/del:res.coords[dim] {lead}
The dim is gone but we need to remove the corresponding coordinate.

## _calc_idxminmax#if:skipna or (skipna is None and array.dtype.kind in na_dtypes)~2/assign:res {lead}
Put the NaN values back in after removing them

## _calc_idxminmax#assign:res.attrs {lead}
Copy attributes from argmin/argmax, if any
