---
style: numpy
---

## <module> {doc}

Functions for applying functions that act on arrays to xarray's labeled data.


## _first_of_type {doc}
Return either first object of type 'kind' or raise if not found.

## _all_of_type {doc}
Return all objects of type 'kind'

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

        Also creates unique names for input_core_dims contained in exclude_dims.
        

## _UFuncSignature.to_gufunc_string#if:exclude_dims {lead}
enumerate input_core_dims contained in exclude_dims to make them unique

## result_name#assign:names {lead}
use the same naming heuristics as pandas:
https://github.com/blaze/blaze/issues/458#issuecomment-51936356

## _get_coords_list#for:arg in args/try/except:AttributeError/pass {trail}
skip this argument

## build_output_coords_and_indexes {doc}
Build output coordinates and indexes for an operation.

    Parameters
    ----------
    args : Iterable
        List of raw operation arguments. Any valid types for xarray operations
        are OK, e.g., scalars, Variable, DataArray, Dataset.
    signature : _UfuncSignature
        Core dimensions signature for the operation.
    exclude_dims : set, optional
        Dimensions excluded from the operation. Coordinates along these
        dimensions are dropped.
    combine_attrs : {"drop", "identical", "no_conflicts", "drop_conflicts", \
                     "override"} or callable, default: "drop"
        A callable or a string indicating how to combine attrs of the objects being
        merged:

        - "drop": empty attrs on returned Dataset.
        - "identical": all attrs must be the same on every object.
        - "no_conflicts": attrs from all objects are combined, any that have
          the same name must also have the same value.
        - "drop_conflicts": attrs from all objects are combined, any that have
          the same name but different values are dropped.
        - "override": skip comparing and copy attrs from the first dataset to
          the result.

        If a callable, it must expect a sequence of ``attrs`` dicts and a context object
        as its only parameters.

    Returns
    -------
    Dictionaries of Variable and Index objects with merged coordinates.
    

## build_output_coords_and_indexes#if:len(coords_list) == 1 and not exclude_dims/assign:(unpacked_coords,) {lead}
we can skip the expensive merge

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

## apply_variable_ufunc#if:any(is_duck_dask_array(array) for array in input_data)/if:dask == "forbidden"/elif:dask == "parallelized"/if:allow_rechunk is None/for:n, (data, core_dims) in enumerate( zip(input_data, signature.input_core_dims) )/if:is_duck_dask_array(data)/for:axis, dim in enumerate(core_dims, start=-len(core_dims)) {lead}
core dimensions cannot span multiple chunks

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

N.B. `skipna=True` is required or auto-covariance is computed incorrectly. E.g.
Try xr.cov(da,da) for da = xr.DataArray([[1, 2], [1, np.nan]], dims=["x", "time"])

## _cov_corr#if:method == "cov"/else/assign:da_a_std {lead}
compute std + corr

## cross#if:a.sizes[dim] != b.sizes[dim]/if:not isinstance(a, Variable) and dim in getattr(a, "coords", {}) and not isinstance(b, Variable) and dim in getattr(b, "coords", {}) {lead~1}
Arrays have different sizes. Append zeros where the smaller
array is missing a value, zeros will not affect np.cross:

## cross#if:a.sizes[dim] != b.sizes[dim]/if:not isinstance(a, Variable) and dim in getattr(a, "coords", {}) and not isinstance(b, Variable) and dim in getattr(b, "coords", {}) {lead~2}
Only used to make mypy happy.

## cross#if:a.sizes[dim] != b.sizes[dim]/if:not isinstance(a, Variable) and dim in getattr(a, "coords", {}) and not isinstance(b, Variable) and dim in getattr(b, "coords", {}) {lead~3}
Only used to make mypy happy.

## cross#if:a.sizes[dim] != b.sizes[dim]/if:not isinstance(a, Variable) and dim in getattr(a, "coords", {}) and not isinstance(b, Variable) and dim in getattr(b, "coords", {})/assign:a, b {lead}
If the arrays have coords we know which indexes to fill
with zeros:

## cross#if:a.sizes[dim] != b.sizes[dim]/if:not isinstance(a, Variable) and dim in getattr(a, "coords", {}) and not isinstance(b, Variable) and dim in getattr(b, "coords", {})/elif:min(a.sizes[dim], b.sizes[dim]) == 2/if:a.sizes[dim] < b.sizes[dim] {lead}
If the array doesn't have coords we can only infer
that it has composite values if the size is at least 2.
Once padded, rechunk the padded array because apply_ufunc
requires core dimensions not to be chunked:

## cross#if:a.sizes[dim] != b.sizes[dim]/if:not isinstance(a, Variable) and dim in getattr(a, "coords", {}) and not isinstance(b, Variable) and dim in getattr(b, "coords", {})/elif:min(a.sizes[dim], b.sizes[dim]) == 2/if:a.sizes[dim] < b.sizes[dim]/assign:a~2 {lead}
TODO: Should pad or apply_ufunc handle correct chunking?

## cross#if:a.sizes[dim] != b.sizes[dim]/if:not isinstance(a, Variable) and dim in getattr(a, "coords", {}) and not isinstance(b, Variable) and dim in getattr(b, "coords", {})/elif:min(a.sizes[dim], b.sizes[dim]) == 2/if:a.sizes[dim] < b.sizes[dim]/else/assign:b~2 {lead}
TODO: Should pad or apply_ufunc handle correct chunking?

## dot#if:dims is .../elif:dims is None/assign:dim_counts {lead}
find dimensions that occur more than one times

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

## where#if:keep_attrs is True/assign:keep_attrs {lead}
keep the attributes of x, the second parameter, by default to
be consistent with the `where` method of `DataArray` and `Dataset`

## where#return {lead}
alignment for three arguments is complicated, so don't support it yet

## polyval~6 {doc}
Evaluate a polynomial at specific values

    Parameters
    ----------
    coord : DataArray or Dataset
        Values at which to evaluate the polynomial.
    coeffs : DataArray or Dataset
        Coefficients of the polynomial.
    degree_dim : Hashable, default: "degree"
        Name of the polynomial degree dimension in `coeffs`.

    Returns
    -------
    DataArray or Dataset
        Evaluated polynomial.

    See Also
    --------
    xarray.DataArray.polyfit
    numpy.polynomial.polynomial.polyval
    

## polyval~6#assign:res {lead}
using Horner's method
https://en.wikipedia.org/wiki/Horner%27s_method

## _ensure_numeric {doc}
Converts all datetime64 variables to float64

    Parameters
    ----------
    data : DataArray or Dataset
        Variables with possible datetime dtypes.

    Returns
    -------
    DataArray or Dataset
        Variables with datetime64 dtypes converted to float64.
    

## _ensure_numeric._cfoffset#if:not is_scalar(scalar)/assign:scalar {lead}
we do not get a scalar back on dask == 2021.04.1

## _ensure_numeric.to_floatable#if:x.dtype.kind in "MO"/assign:offset {lead}
datetimes (CFIndexes are object type)

## _ensure_numeric.to_floatable#if:x.dtype.kind in "MO"/elif:x.dtype.kind == "m"/return {lead}
timedeltas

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

## _calc_idxminmax#if:is_duck_dask_array(array.data) {lead}
Handle dask arrays.

## _calc_idxminmax#if:is_duck_dask_array(array.data)/assign:res.name {lead}
we need to attach back the dim name

## _calc_idxminmax#if:is_duck_dask_array(array.data)/else/del:res.coords[dim] {lead}
The dim is gone but we need to remove the corresponding coordinate.

## _calc_idxminmax#if:skipna or (skipna is None and array.dtype.kind in na_dtypes)~2/assign:res {lead}
Put the NaN values back in after removing them

## _calc_idxminmax#assign:res.attrs {lead}
Copy attributes from argmin/argmax, if any

## unify_chunks~5 {doc}

    Given any number of Dataset and/or DataArray objects, returns
    new objects with unified chunk size along all chunked dimensions.

    Returns
    -------
    unified (DataArray or Dataset) – Tuple of objects with the same type as
    *objects with consistent chunk sizes for all dask-array variables

    See Also
    --------
    dask.array.core.unify_chunks
    

## unify_chunks~5#assign:datasets {lead}
Convert all objects to datasets

## unify_chunks~5#assign:unify_chunks_args {lead}
Get arguments to pass into dask.array.core.unify_chunks

## unify_chunks~5#for:ds in datasets/for:v in ds._variables.values()/if:v.chunks is not None/for:dim, size in v.sizes.items() {lead}
Check that sizes match across different datasets

## unify_chunks~5#if:not unify_chunks_args {lead}
No dask arrays: Return inputs

## unify_chunks~5#import:dask.array.core {lead}
Run dask.array.core.unify_chunks
