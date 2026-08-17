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

## _in_unstable_openblas_configuration {doc}
Return True if in an unstable configuration for OpenBLAS

## _in_unstable_openblas_configuration#import:numpy {lead}
Import libraries which might load OpenBLAS.

## _in_unstable_openblas_configuration#assign:openblas_arm64_stable_version {lead}
OpenBLAS 0.3.16 fixed unstability for arm64, see:

## _in_unstable_openblas_configuration#for:info in modules_info/if:openblas_version is None or openblas_architecture is None/return {lead}
Cannot be sure that OpenBLAS is good enough. Assume unstable:

## _in_unstable_openblas_configuration#for:info in modules_info/if:openblas_architecture == "neoversen1" and parse_version(openblas_version) < openblas_arm64_stable_version/return {lead}
See discussions in https://github.com/numpy/numpy/issues/19411

## safe_mask {doc}
Return a mask which is safe to use on X.

    Parameters
    ----------
    X : {array-like, sparse matrix}
        Data on which to apply mask.

    mask : ndarray
        Mask to be used on X.

    Returns
    -------
    mask : ndarray
        Array that is safe to use on X.
    

## axis0_safe_slice {doc}
Return a mask which is safer to use on X than safe_mask.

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

    mask : ndarray
        Mask to be used on X.

    len_mask : int
        The length of the mask.

    Returns
    -------
    mask : ndarray
        Array that is safe to use on X.
    

## _array_indexing {doc}
Index an array or scipy.sparse consistently across NumPy version.

## _pandas_indexing {doc}
Index a pandas dataframe or a series.

## _pandas_indexing#if:key_dtype == "int" and not (isinstance(key, slice) or np.isscalar(key))/return {lead}
using take() instead of iloc[] ensures the return value is a "proper"
copy that will not raise SettingWithCopyWarning

## _pandas_indexing#if:key_dtype == "int" and not (isinstance(key, slice) or np.isscalar(key))/else/assign:indexer {lead}
check whether we should index with loc or iloc

## _list_indexing {doc}
Index a Python list.

## _list_indexing#if:np.isscalar(key) or isinstance(key, slice)/return {lead}
key is a slice or a scalar

## _list_indexing#if:key_dtype == "bool"/return {lead}
key is a boolean array-like

## _list_indexing#return {lead}
key is a integer array-like of key

## _determine_key_type {doc}
Determine the data type of key.

    Parameters
    ----------
    key : scalar, slice or array-like
        The key from which we want to infer the data type.

    accept_slice : bool, default=True
        Whether or not to raise an error if the key is a slice.

    Returns
    -------
    dtype : {'int', 'str', 'bool', None}
        Returns the data type of key.
    

## _safe_indexing {doc}
Return rows, items or columns of X using indices.

    .. warning::

        This utility is documented, but **private**. This means that
        backward compatibility might be broken without any deprecation
        cycle.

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
    

## _safe_assign {doc}
Safe assignment to a numpy array, sparse matrix, or pandas dataframe.

    Parameters
    ----------
    X : {ndarray, sparse-matrix, dataframe}
        Array to be modified. It is expected to be 2-dimensional.

    values : ndarray
        The values to be assigned to `X`.

    row_indexer : array-like, dtype={int, bool}, default=None
        A 1-dimensional array to select the rows of interest. If `None`, all
        rows are selected.

    column_indexer : array-like, dtype={int, bool}, default=None
        A 1-dimensional array to select the columns of interest. If `None`, all
        columns are selected.
    

## _safe_assign#if:hasattr(X, "iloc") {trail}
pandas dataframe

## _safe_assign#if:hasattr(X, "iloc")/with:warnings.catch_warnings()/call:warnings.simplefilter {lead}
pandas >= 1.5 raises a warning when using iloc to set values in a column
that does not have the same type as the column being set. It happens
for instance when setting a categorical column with a string.
In the future the behavior won't change and the warning should disappear.
TODO(1.3): check if the warning is still raised or remove the filter.

## _safe_assign#if:hasattr(X, "iloc")/else {trail}
numpy array or sparse matrix

## _get_column_indices {doc}
Get feature column indices for input data X and key.

    For accepted values of `key`, see the docstring of
    :func:`_safe_indexing_column`.
    

## _get_column_indices#if:isinstance(key, (list, tuple)) and not key/return {lead}
we get an empty list

## _get_column_indices#if:isinstance(key, (list, tuple)) and not key/elif:key_dtype in ("bool", "int")/try {lead}
Convert key into positive indexes

## _get_column_indices#if:isinstance(key, (list, tuple)) and not key/elif:key_dtype == "str"/if:isinstance(key, str)/elif:isinstance(key, slice)/if:stop is not None/assign:stop {lead}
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
    X : {array-like, ndarray, sparse matrix}

    copy : bool, default=True
        Whether to create a copy of X and operate on it or to perform
        inplace computation (default behaviour).

    Returns
    -------
    X ** 2 : element wise square
         Return the element-wise square of the input.
    

## _chunk_generator {doc}
Chunk generator, ``gen`` into lists of length ``chunksize``. The last
    chunk may have a length less than ``chunksize``.

## tosequence {doc}
Cast iterable x to a Sequence, avoiding a copy if possible.

    Parameters
    ----------
    x : iterable
        The iterable to be converted.

    Returns
    -------
    x : Sequence
        If `x` is a NumPy array, it returns it as a `ndarray`. If `x`
        is a `Sequence`, `x` is returned as-is. If `x` is from any other
        type, `x` is returned casted as a list.
    

## _message_with_time {doc}
Create one line message for logging purposes.

    Parameters
    ----------
    source : str
        String indicating the source or the reference of the message.

    message : str
        Short message.

    time : int
        Time in seconds.
    

## _message_with_time#if:time > 60 {lead}
adapted from joblib.logger.short_format_time without the Windows -.1s
adjustment

## _print_elapsed_time {doc}
Log elapsed time to stdout when the context is exited.

    Parameters
    ----------
    source : str
        String indicating the source or the reference of the message.

    message : str, default=None
        Short message. If None, nothing will be printed.

    Returns
    -------
    context_manager
        Prints elapsed time upon exit if verbose.
    

## get_chunk_n_rows {doc}
Calculate how many rows can be processed within `working_memory`.

    Parameters
    ----------
    row_bytes : int
        The expected number of bytes of memory that will be consumed
        during the processing of each row.
    max_n_rows : int, default=None
        The maximum return value.
    working_memory : int or float, default=None
        The number of rows to fit inside this number of MiB will be
        returned. When None (default), the value of
        ``sklearn.get_config()['working_memory']`` is used.

    Returns
    -------
    int
        The number of rows which can be processed within `working_memory`.

    Warns
    -----
    Issues a UserWarning if `row_bytes exceeds `working_memory` MiB.
    

## _is_pandas_na {doc}
Test if x is pandas.NA.

    We intentionally do not use this function to return `True` for `pd.NA` in
    `is_scalar_nan`, because estimators that support `pd.NA` are the exception
    rather than the rule at the moment. When `pd.NA` is more universally
    supported, we may reconsider this decision.

    Parameters
    ----------
    x : any type

    Returns
    -------
    boolean
    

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

    Plot utilities like any of the Display's plotting functions should lazily import
    matplotlib and call this helper before any computation.

    Parameters
    ----------
    caller_name : str
        The name of the caller that requires matplotlib.
    

## check_pandas_support {doc}
Raise ImportError with detailed error message if pandas is not installed.

    Plot utilities like :func:`fetch_openml` should lazily import
    pandas and call this helper before any computation.

    Parameters
    ----------
    caller_name : str
        The name of the caller that requires pandas.

    Returns
    -------
    pandas
        The pandas package.
    
