---
style: numpy
---

## <module> {doc}

The :mod:`sklearn.utils` module includes various utilities.


## parallel_backend {lead}
Do not deprecate parallel_backend and register_parallel_backend as they are
needed to tune `scikit-learn` behavior and have different effect if called
from the vendored version or or the site-package version. The other are
utilities that are independent of scikit-learn so they are not part of
scikit-learn public API.

## msg {lead}
deprecate the joblib API in sklearn in favor of using directly joblib

## Memory#decorator:deprecate {lead}
for classes, deprecated will change the object in _joblib module so we need
to subclass them.

## Bunch.__setstate__#pass {lead}
Bunch pickles generated with scikit-learn 0.16.* have an non
empty __dict__. This causes a surprising behaviour when
loading these pickles scikit-learn 0.17: reading bunch.key
uses __dict__ but assigning to bunch.key use __setattr__ and
only changes bunch['key']. More details can be found at:
https://github.com/scikit-learn/scikit-learn/issues/6196.
Overriding __setstate__ to be a noop has the effect of
ignoring the pickled __dict__

## safe_mask {doc}
Return a mask which is safe to use on X.

    Parameters
    ----------
    X : {array-like, sparse matrix}
        Data on which to apply mask.

    mask : array
        Mask to be used on X.

    Returns
    -------
        mask
    

## axis0_safe_slice {doc}

    This mask is safer than safe_mask since it returns an
    empty array, when a sparse matrix is sliced with a boolean mask
    with all False, instead of raising an unhelpful error in older
    versions of SciPy.

    See: https://github.com/scipy/scipy/issues/5361

    Also note that we can avoid doing the dot product by checking if
    the len_mask is not zero in _huber_loss_and_gradient but this
    is not going to be the bottleneck, since the number of outliers
    and non_outliers are typically non-zero and it makes the code
    tougher to follow.

    Parameters
    ----------
    X : {array-like, sparse matrix}
        Data on which to apply mask.

    mask : array
        Mask to be used on X.

    len_mask : int
        The length of the mask.

    Returns
    -------
        mask
    

## safe_indexing {doc}
Return items or rows from X using indices.

    Allows simple indexing of lists or arrays.

    Parameters
    ----------
    X : array-like, sparse-matrix, list, pandas.DataFrame, pandas.Series.
        Data from which to sample rows or items.
    indices : array-like of int
        Indices according to which X will be subsampled.

    Returns
    -------
    subset
        Subset of X on first axis

    Notes
    -----
    CSR, CSC, and LIL sparse matrices are supported. COO sparse matrices are
    not supported.
    

## safe_indexing#if:hasattr(X, "iloc")/assign:indices {lead}
Work-around for indexing with read-only indices in pandas

## safe_indexing#if:hasattr(X, "iloc")/try {lead}
Pandas Dataframes and Series

## safe_indexing#if:hasattr(X, "iloc")/try/except:ValueError/call:warnings.warn {lead}
Cython typed memoryviews internally used in pandas do not support
readonly buffers.

## safe_indexing#if:hasattr(X, "iloc")/elif:hasattr(X, "shape")/if:hasattr(X, 'take') and (hasattr(indices, 'dtype') and indices.dtype.kind == 'i')/return {lead}
This is often substantially faster than X[indices]

## resample#assign:arrays {lead}
convert sparse matrices to CSR for row-based indexing

## resample#if:len(resampled_arrays) == 1/return {lead}
syntactic sugar for the unit argument case

## safe_sqr {doc}
Element wise squaring of array-likes and sparse matrices.

    Parameters
    ----------
    X : array like, matrix, sparse matrix

    copy : boolean, optional, default True
        Whether to create a copy of X and operate on it or to perform
        inplace computation (default behaviour).

    Returns
    -------
    X ** 2 : element wise square
    

## tosequence {doc}
Cast iterable x to a Sequence, avoiding a copy if possible.

    Parameters
    ----------
    x : iterable
    

## get_chunk_n_rows {doc}
Calculates how many rows can be processed within working_memory

    Parameters
    ----------
    row_bytes : int
        The expected number of bytes of memory that will be consumed
        during the processing of each row.
    max_n_rows : int, optional
        The maximum return value.
    working_memory : int or float, optional
        The number of rows to fit inside this number of MiB will be returned.
        When None (default), the value of
        ``sklearn.get_config()['working_memory']`` is used.

    Returns
    -------
    int or the value of n_samples

    Warns
    -----
    Issues a UserWarning if ``row_bytes`` exceeds ``working_memory`` MiB.
    

## is_scalar_nan#return {lead}
convert from numpy.bool_ to python bool to ensure that testing
is_scalar_nan(x) is True does not fail.
