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
    

## _array_indexing {doc}
Index an array or scipy.sparse consistently across NumPy version.

## _array_indexing#if:np_version < (1, 12) or issparse(array)/if:key_dtype == 'bool' {lead}
FIXME: Remove the check for NumPy when using >= 1.12
check if we have an boolean array-likes to make the proper indexing

## _pandas_indexing {doc}
Index a pandas dataframe or a series.

## _pandas_indexing#if:hasattr(key, 'shape')/assign:key~1 {lead}
Work-around for indexing with read-only key in pandas
FIXME: solved in pandas 0.25

## _pandas_indexing#assign:indexer {lead}
check whether we should index with loc or iloc

## _list_indexing {doc}
Index a Python list.

## _list_indexing#if:np.isscalar(key) or isinstance(key, slice)/return {lead}
key is a slice or a scalar

## _list_indexing#if:key_dtype == 'bool'/return {lead}
key is a boolean array-like

## _list_indexing#return {lead}
key is a integer array-like of key

## _determine_key_type {doc}
Determine the data type of key.

    Parameters
    ----------
    key : scalar, slice or array-like
        The key from which we want to infer the data type.

    Returns
    -------
    dtype : {'int', 'str', 'bool', None}
        Returns the data type of key.
    

## safe_indexing {doc}
Return rows, items or columns of X using indices.

    Parameters
    ----------
    X : array-like, sparse-matrix, list, pandas.DataFrame, pandas.Series
        Data from which to sample rows, items or columns. `list` are only
        supported when `axis=0`.
    indices : bool, int, str, slice, array-like
        - If `axis=0`, boolean and integer array-like, integer slice,
          and scalar integer are supported.
        - If `axis=1`:
            - to select a single column, `indices` can be of `int` type for
              all `X` types and `str` only for dataframe. The selected subset
              will be 1D, unless `X` is a sparse matrix in which case it will
              be 2D.
            - to select multiples columns, `indices` can be one of the
              following: `list`, `array`, `slice`. The type used in
              these containers can be one of the following: `int`, 'bool' and
              `str`. However, `str` is only supported when `X` is a dataframe.
              The selected subset will be 2D.
    axis : int, default=0
        The axis along which `X` will be subsampled. `axis=0` will select
        rows while `axis=1` will select columns.

    Returns
    -------
    subset
        Subset of X on axis 0 or 1.

    Notes
    -----
    CSR, CSC, and LIL sparse matrices are supported. COO sparse matrices are
    not supported.
    

## _get_column_indices {doc}
Get feature column indices for input data X and key.

    For accepted values of `key`, see the docstring of
    :func:`_safe_indexing_column`.
    

## _get_column_indices#if:isinstance(key, list) and not key/return {lead}
we get an empty list

## _get_column_indices#if:isinstance(key, list) and not key/elif:key_dtype in ('bool', 'int')/try {lead}
Convert key into positive indexes

## _get_column_indices#if:isinstance(key, list) and not key/elif:key_dtype == 'str'/if:isinstance(key, str)/elif:isinstance(key, slice)/if:stop is not None/assign:stop {lead}
pandas indexing with strings is endpoint included

## resample#if:stratify is None/else/assign:y {lead}
Code adapted from StratifiedShuffleSplit()

## resample#if:stratify is None/else/if:y.ndim == 2/assign:y {lead}
for multi-label y, map each distinct row to a string repr
using join because str(row) uses an ellipsis if len(row) > 1000

## resample#if:stratify is None/else/assign:class_indices {lead}
Find the sorted list of instances for each class:
(np.unique above performs a sort, so code is O(n logn) already)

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
    

## _chunk_generator {doc}
Chunk generator, ``gen`` into lists of length ``chunksize``. The last
    chunk may have a length less than ``chunksize``.

## tosequence {doc}
Cast iterable x to a Sequence, avoiding a copy if possible.

    Parameters
    ----------
    x : iterable
    

## _message_with_time {doc}
Create one line message for logging purposes

    Parameters
    ----------
    source : str
        String indicating the source or the reference of the message

    message : str
        Short message

    time : int
        Time in seconds
    

## _message_with_time#if:time > 60 {lead}
adapted from joblib.logger.short_format_time without the Windows -.1s
adjustment

## _print_elapsed_time {doc}
Log elapsed time to stdout when the context is exited

    Parameters
    ----------
    source : str
        String indicating the source or the reference of the message

    message : str or None
        Short message. If None, nothing will be printed

    Returns
    -------
    context_manager
        Prints elapsed time upon exit if verbose
    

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

## _approximate_mode#assign:continuous {lead}
this computes a bad approximation to the mode of the
multivariate hypergeometric given by class_counts and n_draws

## _approximate_mode#assign:floored {lead}
floored means we don't overshoot n_samples, but probably undershoot

## _approximate_mode#assign:need_to_add {lead}
we add samples according to how much "left over" probability
they had, until we arrive at n_samples

## _approximate_mode#if:need_to_add > 0/for:value in values {lead}
add according to remainder, but break ties
randomly to avoid biases

## _approximate_mode#if:need_to_add > 0/for:value in values/assign:add_now {lead}
if we need_to_add less than what's in inds
we draw randomly from them.
if we need to add more, we add them all and
go to the next value

## check_matplotlib_support {doc}
Raise ImportError with detailed error message if mpl is not installed.

    Plot utilities like :func:`plot_partial_dependence` should lazily import
    matplotlib and call this helper before any computation.

    Parameters
    ----------
    caller_name : str
        The name of the caller that requires matplotlib.
    

## check_pandas_support {doc}
Raise ImportError with detailed error message if pandsa is not
    installed.

    Plot utilities like :func:`fetch_openml` should lazily import
    pandas and call this helper before any computation.

    Parameters
    ----------
    caller_name : str
        The name of the caller that requires pandas.
    
