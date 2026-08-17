---
style: numpy
---

## bn {lead}
use numpy methods instead

## inverse_permutation {doc}
Return indices for an inverse permutation.

    Parameters
    ----------
    indices : 1D np.ndarray with dtype=int
        Integer positions to assign elements to.

    Returns
    -------
    inverse_permutation : 1D np.ndarray with dtype=int
        Integer indices to take from the original array to create the
        permutation.
    

## inverse_permutation#assign:inverse_permutation {lead}
use intp instead of int64 because of windows :(

## _ensure_bool_is_ndarray#if:isinstance(result, bool) {lead}
numpy will sometimes return a scalar value from binary comparisons if it
can't handle the comparison instead of broadcasting, e.g.,
In [10]: 1 == np.array(['a', 'b'])
Out[10]: False
This function ensures that the result is the appropriate shape in these
cases

## _is_contiguous {doc}
Given a non-empty list, does it consist of contiguous integers?

## _advanced_indexer_subspaces {doc}
Indices of the advanced indexes subspaces for mixed indexing and vindex.
    

## _advanced_indexer_subspaces#if:not advanced_index_positions or not _is_contiguous(advanced_index_positions)/return {lead}
Nothing to reorder: dimensions on the indexing result are already
ordered like vindex. See NumPy's rule for "Combining advanced and
basic indexing":
https://docs.scipy.org/doc/numpy/reference/arrays.indexing.html#combining-advanced-and-basic-indexing

## NumpyVIndexAdapter {doc}
Object that implements indexing like vindex on a np.ndarray.

    This is a pure Python implementation of (some of) the logic in this NumPy
    proposal: https://github.com/numpy/numpy/pull/6256
    

## NumpyVIndexAdapter.__setitem__ {doc}
Value must have dimensionality matching the key.

## rolling_window {doc}
 rolling window with padding. 

## rolling_window#for:ax, win, cent in zip(axis, window, center)/if:cent/assign:start/arg:win / 2 {trail}
10 -> 5,  9 -> 4

## _create_bottleneck_method.f#if:_USE_BOTTLENECK and isinstance(values, np.ndarray) and bn_func is not None and not isinstance(axis, tuple) and values.dtype.kind in "uifc" and values.dtype.isnative and (dtype is None or np.dtype(dtype) == values.dtype)/call:kwargs.pop {lead}
bottleneck does not take care dtype, min_count
