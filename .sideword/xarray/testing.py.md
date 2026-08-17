---
style: numpy
---

## <module> {doc}
Testing functions exposed to the user API

## ensure_warnings.wrapper#decorator:functools.wraps {lead}
sometimes tests elevate warnings to errors
-> make sure that does not happen in the assert_* functions

## ensure_warnings.wrapper#with:warnings.catch_warnings()/assign:warnings.filters {lead}
only remove filters that would "error"

## assert_equal {doc}
Like :py:func:`numpy.testing.assert_array_equal`, but for xarray
    objects.

    Raises an AssertionError if two objects are not equal. This will match
    data values, dimensions and coordinates, but not names or attributes
    (except for Dataset objects for which the variable names must match).
    Arrays with NaN in the same location are considered equal.

    Parameters
    ----------
    a : xarray.Dataset, xarray.DataArray or xarray.Variable
        The first object to compare.
    b : xarray.Dataset, xarray.DataArray or xarray.Variable
        The second object to compare.

    See Also
    --------
    assert_identical, assert_allclose, Dataset.equals, DataArray.equals
    numpy.testing.assert_array_equal
    

## assert_identical {doc}
Like :py:func:`xarray.testing.assert_equal`, but also matches the
    objects' names and attributes.

    Raises an AssertionError if two objects are not identical.

    Parameters
    ----------
    a : xarray.Dataset, xarray.DataArray or xarray.Variable
        The first object to compare.
    b : xarray.Dataset, xarray.DataArray or xarray.Variable
        The second object to compare.

    See Also
    --------
    assert_equal, assert_allclose, Dataset.equals, DataArray.equals
    

## assert_allclose {doc}
Like :py:func:`numpy.testing.assert_allclose`, but for xarray objects.

    Raises an AssertionError if two objects are not equal up to desired
    tolerance.

    Parameters
    ----------
    a : xarray.Dataset, xarray.DataArray or xarray.Variable
        The first object to compare.
    b : xarray.Dataset, xarray.DataArray or xarray.Variable
        The second object to compare.
    rtol : float, optional
        Relative tolerance.
    atol : float, optional
        Absolute tolerance.
    decode_bytes : bool, optional
        Whether byte dtypes should be decoded to strings as UTF-8 or not.
        This is useful for testing serialization methods on Python 3 that
        return saved strings as bytes.

    See Also
    --------
    assert_identical, assert_equal, numpy.testing.assert_allclose
    

## assert_duckarray_allclose {doc}
Like `np.testing.assert_allclose`, but for duckarrays.

## assert_duckarray_equal {doc}
Like `np.testing.assert_array_equal`, but for duckarrays

## assert_chunks_equal {doc}

    Assert that chunksizes along chunked dimensions are equal.

    Parameters
    ----------
    a : xarray.Dataset or xarray.DataArray
        The first object to compare.
    b : xarray.Dataset or xarray.DataArray
        The second object to compare.
    

## _assert_indexes_invariants_checks#for:k, index in indexes.items() {lead}
check pandas index wrappers vs. coordinate data adapters

## _assert_indexes_invariants_checks#for:k, index in indexes.items()/if:isinstance(index, PandasIndex)/if:k == index.dim/assert:index.coord_dtype == var.dtype {lead}
skip multi-index levels here (checked below)

## _assert_indexes_invariants_checks#for:k, index in indexes.items()/if:isinstance(index, PandasIndex)/assert:pd_index.equals(var._data.array) {lead}
TODO: check identity instead of equality?

## _assert_indexes_invariants_checks#for:k, index in indexes.items()/if:isinstance(index, PandasMultiIndex)/for:name in index.index.names/assert:name in indexes {lead}
check all all levels are in `indexes`

## _assert_indexes_invariants_checks#for:k, index in indexes.items()/if:isinstance(index, PandasMultiIndex)/for:name in index.index.names/assert:index is indexes[name] {lead}
index identity is used to find unique indexes in `indexes`

## _assert_internal_invariants {doc}
Validate that an xarray object satisfies its own internal invariants.

    This exists for the benefit of xarray's own test suite, but may be useful
    in external projects if they (ill-advisedly) create objects using xarray's
    private APIs.
    
