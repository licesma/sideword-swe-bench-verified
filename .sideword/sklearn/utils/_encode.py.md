---
style: numpy
---

## _unique {doc}
Helper function to find unique values with support for python objects.

    Uses pure python method for object dtype, and numpy method for
    all other dtypes.

    Parameters
    ----------
    values : ndarray
        Values to check for unknowns.

    return_inverse : bool, default=False
        If True, also return the indices of the unique values.

    return_counts : bool, default=False
        If True, also return the number of times each unique item appears in
        values.

    Returns
    -------
    unique : ndarray
        The sorted unique values.

    unique_inverse : ndarray
        The indices to reconstruct the original array from the unique array.
        Only provided if `return_inverse` is True.

    unique_counts : ndarray
        The number of times each of the unique values comes up in the original
        array. Only provided if `return_counts` is True.
    

## _unique#return {lead}
numerical

## _unique_np {doc}
Helper function to find unique values for numpy arrays that correctly
    accounts for nans. See `_unique` documentation for details.

## _unique_np#if:uniques.size and is_scalar_nan(uniques[-1]) {lead}
np.unique will have duplicate missing values at the end of `uniques`
here we clip the nans and remove it from uniques

## MissingValues {doc}
Data class for missing data information

## MissingValues.to_list {doc}
Convert tuple to a list where None is always first.

## _extract_missing {doc}
Extract missing values from `values`.

    Parameters
    ----------
    values: set
        Set of values to extract missing from.

    Returns
    -------
    output: set
        Set with missing values extracted.

    missing_values: MissingValues
        Object with missing value information.
    

## _extract_missing#if:None in missing_values_set/if:len(missing_values_set) == 1/else/assign:output_missing_values {lead}
If there is more than one missing value, then it has to be
float('nan') or np.nan

## _extract_missing#assign:output {lead}
create set without the missing values

## _nandict {doc}
Dictionary with support for nans.

## _map_to_integer {doc}
Map values based on its position in uniques.

## _unique_python#try {lead}
Only used in `_uniques`, see docstring there for details

## _encode {doc}
Helper function to encode values into [0, n_uniques - 1].

    Uses pure python method for object dtype, and numpy method for
    all other dtypes.
    The numpy method has the limitation that the `uniques` need to
    be sorted. Importantly, this is not checked but assumed to already be
    the case. The calling method needs to ensure this for all non-object
    values.

    Parameters
    ----------
    values : ndarray
        Values to encode.
    uniques : ndarray
        The unique values in `values`. If the dtype is not object, then
        `uniques` needs to be sorted.
    check_unknown : bool, default=True
        If True, check for values in `values` that are not in `unique`
        and raise an error. This is ignored for object dtype, and treated as
        True in this case. This parameter is useful for
        _BaseEncoder._transform() to avoid calling _check_unknown()
        twice.

    Returns
    -------
    encoded : ndarray
        Encoded values
    

## _check_unknown {doc}

    Helper function to check for unknowns in values to be encoded.

    Uses pure python method for object dtype, and numpy method for
    all other dtypes.

    Parameters
    ----------
    values : array
        Values to check for unknowns.
    known_values : array
        Known values. Must be unique.
    return_mask : bool, default=False
        If True, return a mask of the same shape as `values` indicating
        the valid values.

    Returns
    -------
    diff : list
        The unique values present in `values` and not in `know_values`.
    valid_mask : boolean array
        Additionally returned if ``return_mask=True``.

    

## _check_unknown#if:values.dtype.kind in "OUS"/else/if:np.isnan(known_values).any() {lead}
check for nans in the known_values

## _check_unknown#if:values.dtype.kind in "OUS"/else/if:np.isnan(known_values).any()/if:diff_is_nan.any()/if:diff.size and return_mask {lead}
removes nan from valid_mask

## _check_unknown#if:values.dtype.kind in "OUS"/else/if:np.isnan(known_values).any()/if:diff_is_nan.any()/assign:diff {lead}
remove nan from diff

## _NaNCounter {doc}
Counter with support for nan values.

## _NaNCounter._generate_items {doc}
Generate items without nans. Stores the nan counts separately.

## _get_counts {doc}
Get the count of each of the `uniques` in `values`.

    The counts will use the order passed in by `uniques`. For non-object dtypes,
    `uniques` is assumed to be sorted and `np.nan` is at the end.
    

## _get_counts#assign:uniques_in_values {lead}
Recorder unique_values based on input: `uniques`
