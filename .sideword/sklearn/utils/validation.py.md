---
style: numpy
---

## <module> {doc}
Utilities for input validation

## <module>#import:warnings {lead}
Authors: Olivier Grisel
         Gael Varoquaux
         Andreas Mueller
         Lars Buitinck
         Alexandre Gramfort
         Nicolas Tresegnie
License: BSD 3 clause

## <module>#call:warnings.simplefilter {lead}
Silenced by default to reduce verbosity. Turn on at runtime for
performance profiling.

## _assert_all_finite {doc}
Like assert_all_finite, but only for ndarray.

## _assert_all_finite#import:.extmath {lead}
validation is also imported in extmath

## _assert_all_finite#assign:is_float {lead}
First try an O(n) time, O(1) space solution for the common case that
everything is finite; fall back to O(n) space np.isfinite to prevent
false positives from overflow in sum method. The sum is also calculated
safely to reduce dtype induced overflows.

## _assert_all_finite#if:is_float and (np.isfinite(_safe_accumulator_op(np.sum, X)))/elif:X.dtype == np.dtype('object') and not allow_nan {lead}
for object dtype data, we only check for NaNs (GH-13254)

## assert_all_finite {doc}
Throw a ValueError if X contains NaN or infinity.

    Parameters
    ----------
    X : array or sparse matrix

    allow_nan : bool
    

## as_float_array {doc}
Converts an array-like to an array of floats.

    The new dtype will be np.float32 or np.float64, depending on the original
    type. The function can create a copy or modify the argument depending
    on the argument copy.

    Parameters
    ----------
    X : {array-like, sparse matrix}

    copy : bool, optional
        If True, a copy of X will be created. If False, a copy may still be
        returned if X's dtype is not a floating point type.

    force_all_finite : boolean or 'allow-nan', (default=True)
        Whether to raise an error on np.inf and np.nan in X. The possibilities
        are:

        - True: Force all values of X to be finite.
        - False: accept both np.inf and np.nan in X.
        - 'allow-nan': accept only np.nan values in X. Values cannot be
          infinite.

        .. versionadded:: 0.20
           ``force_all_finite`` accepts the string ``'allow-nan'``.

    Returns
    -------
    XT : {array, sparse matrix}
        An array of type np.float
    

## as_float_array#if:isinstance(X, np.matrix) or (not isinstance(X, np.ndarray) and not sp.issparse(X))/elif:X.dtype in [np.float32, np.float64] {trail}
is numpy array

## _is_arraylike {doc}
Returns whether the input is array-like

## _num_samples {doc}
Return number of samples in array-like x.

## _num_samples#if:hasattr(x, 'fit') and callable(x.fit)/raise:TypeError {lead}
Don't get num_samples from an ensembles length!

## _num_samples#if:hasattr(x, 'shape') and x.shape is not None/if:isinstance(x.shape[0], numbers.Integral) {lead}
Check that shape is returning an integer or default to len
Dask dataframes may not return numeric shape[0] value

## check_memory {doc}
Check that ``memory`` is joblib.Memory-like.

    joblib.Memory-like means that ``memory`` can be converted into a
    joblib.Memory instance (typically a str denoting the ``location``)
    or has the same interface (has a ``cache`` method).

    Parameters
    ----------
    memory : None, str or object with the joblib.Memory interface

    Returns
    -------
    memory : object with the joblib.Memory interface

    Raises
    ------
    ValueError
        If ``memory`` is not joblib.Memory-like.
    

## check_consistent_length {doc}
Check that all arrays have consistent first dimensions.

    Checks whether all objects in arrays have the same shape or length.

    Parameters
    ----------
    *arrays : list or tuple of input objects.
        Objects that will be checked for consistent length.
    

## indexable {doc}
Make arrays indexable for cross-validation.

    Checks consistent length, passes through None, and ensures that everything
    can be indexed by converting sparse matrices to csr and converting
    non-interable objects to arrays.

    Parameters
    ----------
    *iterables : lists, dataframes, arrays, sparse matrices
        List of objects to ensure sliceability.
    

## _ensure_sparse_format {doc}
Convert a sparse matrix to a given format.

    Checks the sparse format of spmatrix and converts if necessary.

    Parameters
    ----------
    spmatrix : scipy sparse matrix
        Input to validate and convert.

    accept_sparse : string, boolean or list/tuple of strings
        String[s] representing allowed sparse matrix formats ('csc',
        'csr', 'coo', 'dok', 'bsr', 'lil', 'dia'). If the input is sparse but
        not in the allowed format, it will be converted to the first listed
        format. True allows the input to be any format. False means
        that a sparse matrix input will raise an error.

    dtype : string, type or None
        Data type of result. If None, the dtype of the input is preserved.

    copy : boolean
        Whether a forced copy will be triggered. If copy=False, a copy might
        be triggered by a conversion.

    force_all_finite : boolean or 'allow-nan', (default=True)
        Whether to raise an error on np.inf and np.nan in X. The possibilities
        are:

        - True: Force all values of X to be finite.
        - False: accept both np.inf and np.nan in X.
        - 'allow-nan': accept only np.nan values in X. Values cannot be
          infinite.

        .. versionadded:: 0.20
           ``force_all_finite`` accepts the string ``'allow-nan'``.

    Returns
    -------
    spmatrix_converted : scipy sparse matrix.
        Matrix that is ensured to have an allowed type.
    

## _ensure_sparse_format#call:_check_large_sparse {lead}
Indices dtype validation

## _ensure_sparse_format#if:accept_sparse is False/elif:isinstance(accept_sparse, (list, tuple))/if:spmatrix.format not in accept_sparse {lead}
ensure correct sparse format

## _ensure_sparse_format#if:accept_sparse is False/elif:isinstance(accept_sparse, (list, tuple))/if:spmatrix.format not in accept_sparse/assign:spmatrix {lead}
create new with correct sparse

## _ensure_sparse_format#if:accept_sparse is False/elif:accept_sparse is not True/raise:ValueError {lead}
any other type

## _ensure_sparse_format#if:dtype != spmatrix.dtype/assign:spmatrix {lead}
convert dtype

## _ensure_sparse_format#if:dtype != spmatrix.dtype/elif:copy and not changed_format/assign:spmatrix {lead}
force copy

## check_array {doc}
Input validation on an array, list, sparse matrix or similar.

    By default, the input is checked to be a non-empty 2D array containing
    only finite values. If the dtype of the array is object, attempt
    converting to float, raising on failure.

    Parameters
    ----------
    array : object
        Input object to check / convert.

    accept_sparse : string, boolean or list/tuple of strings (default=False)
        String[s] representing allowed sparse matrix formats, such as 'csc',
        'csr', etc. If the input is sparse but not in the allowed format,
        it will be converted to the first listed format. True allows the input
        to be any format. False means that a sparse matrix input will
        raise an error.

    accept_large_sparse : bool (default=True)
        If a CSR, CSC, COO or BSR sparse matrix is supplied and accepted by
        accept_sparse, accept_large_sparse=False will cause it to be accepted
        only if its indices are stored with a 32-bit dtype.

        .. versionadded:: 0.20

    dtype : string, type, list of types or None (default="numeric")
        Data type of result. If None, the dtype of the input is preserved.
        If "numeric", dtype is preserved unless array.dtype is object.
        If dtype is a list of types, conversion on the first type is only
        performed if the dtype of the input is not in the list.

    order : 'F', 'C' or None (default=None)
        Whether an array will be forced to be fortran or c-style.
        When order is None (default), then if copy=False, nothing is ensured
        about the memory layout of the output array; otherwise (copy=True)
        the memory layout of the returned array is kept as close as possible
        to the original array.

    copy : boolean (default=False)
        Whether a forced copy will be triggered. If copy=False, a copy might
        be triggered by a conversion.

    force_all_finite : boolean or 'allow-nan', (default=True)
        Whether to raise an error on np.inf and np.nan in array. The
        possibilities are:

        - True: Force all values of array to be finite.
        - False: accept both np.inf and np.nan in array.
        - 'allow-nan': accept only np.nan values in array. Values cannot
          be infinite.

        For object dtyped data, only np.nan is checked and not np.inf.

        .. versionadded:: 0.20
           ``force_all_finite`` accepts the string ``'allow-nan'``.

    ensure_2d : boolean (default=True)
        Whether to raise a value error if array is not 2D.

    allow_nd : boolean (default=False)
        Whether to allow array.ndim > 2.

    ensure_min_samples : int (default=1)
        Make sure that the array has a minimum number of samples in its first
        axis (rows for a 2D array). Setting to 0 disables this check.

    ensure_min_features : int (default=1)
        Make sure that the 2D array has some minimum number of features
        (columns). The default value of 1 rejects empty datasets.
        This check is only enforced when the input data has effectively 2
        dimensions or is originally 1D and ``ensure_2d`` is True. Setting to 0
        disables this check.

    warn_on_dtype : boolean or None, optional (default=None)
        Raise DataConversionWarning if the dtype of the input data structure
        does not match the requested dtype, causing a memory copy.

        .. deprecated:: 0.21
            ``warn_on_dtype`` is deprecated in version 0.21 and will be
            removed in 0.23.

    estimator : str or estimator instance (default=None)
        If passed, include the name of the estimator in warning messages.

    Returns
    -------
    array_converted : object
        The converted and validated array.
    

## check_array#if:warn_on_dtype is not None {lead}
warn_on_dtype deprecation

## check_array#assign:array_orig {lead}
store reference to original array to check if copy is needed when
function returns

## check_array#assign:dtype_numeric {lead}
store whether originally we wanted numeric dtype

## check_array#if:not hasattr(dtype_orig, 'kind')/assign:dtype_orig {lead}
not a data type (e.g. a column named dtype in a pandas DataFrame)

## check_array#assign:dtypes_orig {lead}
check if the object contains several dtypes (typically a pandas
DataFrame), and store them. If not, store None.

## check_array#if:dtype_numeric/if:dtype_orig is not None and dtype_orig.kind == "O"/assign:dtype {lead}
if input is object, convert to float.

## check_array#if:isinstance(dtype, (list, tuple))/if:dtype_orig is not None and dtype_orig in dtype/assign:dtype {lead}
no dtype conversion required

## check_array#if:isinstance(dtype, (list, tuple))/if:dtype_orig is not None and dtype_orig in dtype/else/assign:dtype {lead}
dtype conversion required. Let's select the first element of the
list of accepted types.

## check_array#if:sp.issparse(array)/else/with:warnings.catch_warnings() {lead}
If np.array(..) gives ComplexWarning, then we convert the warning
to an error. This is needed because specifying a non complex
dtype to the function converts complex to real dtype,
thereby passing the test made in the lines following the scope
of warnings context manager.

## check_array#if:sp.issparse(array)/else/with:warnings.catch_warnings()/try/if:dtype is not None and np.dtype(dtype).kind in 'iu'/assign:array~1 {lead}
Conversion float -> int should not contain NaN or
inf (numpy#14412). We cannot use casting='safe' because
then conversion float -> int would be disallowed.

## check_array#if:sp.issparse(array)/else/call:_ensure_no_complex_data {lead}
It is possible that the np.array(..) gave no warning. This happens
when no dtype conversion happened, for example dtype = None. The
result is that np.array(..) produces an array of complex dtype
and we need to catch and raise exception for such cases.

## check_array#if:sp.issparse(array)/else/if:ensure_2d/if:array.ndim == 0 {lead}
If input is scalar raise error

## check_array#if:sp.issparse(array)/else/if:ensure_2d/if:array.ndim == 1 {lead}
If input is 1D raise error

## check_array#if:sp.issparse(array)/else/if:dtype_numeric and np.issubdtype(array.dtype, np.flexible) {lead}
in the future np.flexible dtypes will be handled like object dtypes

## check_array#if:sp.issparse(array)/else/if:dtype_numeric and array.dtype.kind == "O" {lead}
make sure we actually converted to numeric:

## check_array#if:warn_on_dtype and dtypes_orig is not None and {array.dtype} != set(dtypes_orig)/assign:msg {lead}
if there was at the beginning some other types than the final one
(for instance in a DataFrame that can contain several dtypes) then
some data must have been converted

## _check_large_sparse {doc}
Raise a ValueError if X has 64bit indices and accept_large_sparse=False
    

## check_X_y {doc}
Input validation for standard estimators.

    Checks X and y for consistent length, enforces X to be 2D and y 1D. By
    default, X is checked to be non-empty and containing only finite values.
    Standard input checks are also applied to y, such as checking that y
    does not have np.nan or np.inf targets. For multi-label y, set
    multi_output=True to allow 2D and sparse y. If the dtype of X is
    object, attempt converting to float, raising on failure.

    Parameters
    ----------
    X : nd-array, list or sparse matrix
        Input data.

    y : nd-array, list or sparse matrix
        Labels.

    accept_sparse : string, boolean or list of string (default=False)
        String[s] representing allowed sparse matrix formats, such as 'csc',
        'csr', etc. If the input is sparse but not in the allowed format,
        it will be converted to the first listed format. True allows the input
        to be any format. False means that a sparse matrix input will
        raise an error.

    accept_large_sparse : bool (default=True)
        If a CSR, CSC, COO or BSR sparse matrix is supplied and accepted by
        accept_sparse, accept_large_sparse will cause it to be accepted only
        if its indices are stored with a 32-bit dtype.

        .. versionadded:: 0.20

    dtype : string, type, list of types or None (default="numeric")
        Data type of result. If None, the dtype of the input is preserved.
        If "numeric", dtype is preserved unless array.dtype is object.
        If dtype is a list of types, conversion on the first type is only
        performed if the dtype of the input is not in the list.

    order : 'F', 'C' or None (default=None)
        Whether an array will be forced to be fortran or c-style.

    copy : boolean (default=False)
        Whether a forced copy will be triggered. If copy=False, a copy might
        be triggered by a conversion.

    force_all_finite : boolean or 'allow-nan', (default=True)
        Whether to raise an error on np.inf and np.nan in X. This parameter
        does not influence whether y can have np.inf or np.nan values.
        The possibilities are:

        - True: Force all values of X to be finite.
        - False: accept both np.inf and np.nan in X.
        - 'allow-nan': accept only np.nan values in X. Values cannot be
          infinite.

        .. versionadded:: 0.20
           ``force_all_finite`` accepts the string ``'allow-nan'``.

    ensure_2d : boolean (default=True)
        Whether to raise a value error if X is not 2D.

    allow_nd : boolean (default=False)
        Whether to allow X.ndim > 2.

    multi_output : boolean (default=False)
        Whether to allow 2D y (array or sparse matrix). If false, y will be
        validated as a vector. y cannot have np.nan or np.inf values if
        multi_output=True.

    ensure_min_samples : int (default=1)
        Make sure that X has a minimum number of samples in its first
        axis (rows for a 2D array).

    ensure_min_features : int (default=1)
        Make sure that the 2D array has some minimum number of features
        (columns). The default value of 1 rejects empty datasets.
        This check is only enforced when X has effectively 2 dimensions or
        is originally 1D and ``ensure_2d`` is True. Setting to 0 disables
        this check.

    y_numeric : boolean (default=False)
        Whether to ensure that y has a numeric type. If dtype of y is object,
        it is converted to float64. Should only be used for regression
        algorithms.

    warn_on_dtype : boolean or None, optional (default=None)
        Raise DataConversionWarning if the dtype of the input data structure
        does not match the requested dtype, causing a memory copy.

        .. deprecated:: 0.21
            ``warn_on_dtype`` is deprecated in version 0.21 and will be
             removed in 0.23.

    estimator : str or estimator instance (default=None)
        If passed, include the name of the estimator in warning messages.

    Returns
    -------
    X_converted : object
        The converted and validated X.

    y_converted : object
        The converted and validated y.
    

## column_or_1d {doc}
 Ravel column or 1d numpy array, else raises an error

    Parameters
    ----------
    y : array-like

    warn : boolean, default False
       To control display of warnings.

    Returns
    -------
    y : array

    

## check_random_state {doc}
Turn seed into a np.random.RandomState instance

    Parameters
    ----------
    seed : None | int | instance of RandomState
        If seed is None, return the RandomState singleton used by np.random.
        If seed is an int, return a new RandomState instance seeded with seed.
        If seed is already a RandomState instance, return it.
        Otherwise raise ValueError.
    

## check_symmetric {doc}
Make sure that array is 2D, square and symmetric.

    If the array is not symmetric, then a symmetrized version is returned.
    Optionally, a warning or exception is raised if the matrix is not
    symmetric.

    Parameters
    ----------
    array : nd-array or sparse matrix
        Input object to check / convert. Must be two-dimensional and square,
        otherwise a ValueError will be raised.
    tol : float
        Absolute tolerance for equivalence of arrays. Default = 1E-10.
    raise_warning : boolean (default=True)
        If True then raise a warning if conversion is required.
    raise_exception : boolean (default=False)
        If True then raise an exception if array is not symmetric.

    Returns
    -------
    array_sym : ndarray or sparse matrix
        Symmetrized version of the input array, i.e. the average of array
        and array.transpose(). If sparse, then duplicate entries are first
        summed and zeros are eliminated.
    

## check_symmetric#if:sp.issparse(array)/if:diff.format not in ['csr', 'csc', 'coo'] {lead}
only csr, csc, and coo have `data` attribute

## check_is_fitted {doc}
Perform is_fitted validation for estimator.

    Checks if the estimator is fitted by verifying the presence of
    fitted attributes (ending with a trailing underscore) and otherwise
    raises a NotFittedError with the given message.

    Parameters
    ----------
    estimator : estimator instance.
        estimator instance for which the check is performed.

    attributes : deprecated, ignored
        .. deprecated:: 0.22
           `attributes` is deprecated, is currently ignored and will be removed
           in 0.23.

    msg : string
        The default error message is, "This %(name)s instance is not fitted
        yet. Call 'fit' with appropriate arguments before using this method."

        For custom messages if "%(name)s" is present in the message string,
        it is substituted for the estimator name.

        Eg. : "Estimator, %(name)s, must be fitted before sparsifying".

    all_or_any : deprecated, ignored
        .. deprecated:: 0.21
           `all_or_any` is deprecated, is currently ignored and will be removed
           in 0.23.

    Returns
    -------
    None

    Raises
    ------
    NotFittedError
        If the attributes are not found.
    

## check_non_negative {doc}

    Check if there is any negative value in an array.

    Parameters
    ----------
    X : array-like or sparse matrix
        Input data.

    whom : string
        Who passed X to this function.
    

## check_non_negative#if:sp.issparse(X) {lead}
avoid X.min() on sparse matrix since it also sorts the indices

## check_scalar {doc}
Validate scalar parameters type and value.

    Parameters
    ----------
    x : object
        The scalar parameter to validate.

    name : str
        The name of the parameter to be printed in error messages.

    target_type : type or tuple
        Acceptable data types for the parameter.

    min_val : float or int, optional (default=None)
        The minimum valid value the parameter can take. If None (default) it
        is implied that the parameter does not have a lower bound.

    max_val : float or int, optional (default=None)
        The maximum valid value the parameter can take. If None (default) it
        is implied that the parameter does not have an upper bound.

    Raises
    -------
    TypeError
        If the parameter's type does not match the desired type.

    ValueError
        If the parameter's value violates the given bounds.
    

## _check_sample_weight {doc}
Validate sample weights.

    Note that passing sample_weight=None will output an array of ones.
    Therefore, in some cases, you may want to protect the call with:
    if sample_weight is not None:
        sample_weight = _check_sample_weight(...)

    Parameters
    ----------
    sample_weight : {ndarray, Number or None}, shape (n_samples,)
       Input sample weights.

    X : nd-array, list or sparse matrix
        Input data.

    dtype: dtype
       dtype of the validated `sample_weight`.
       If None, and the input `sample_weight` is an array, the dtype of the
       input is preserved; otherwise an array with the default numpy dtype
       is be allocated.  If `dtype` is not one of `float32`, `float64`,
       `None`, the output will be of dtype `float64`.

    Returns
    -------
    sample_weight : ndarray, shape (n_samples,)
       Validated sample weight. It is guaranteed to be "C" contiguous.
    

## _allclose_dense_sparse {doc}
Check allclose for sparse and dense data.

    Both x and y need to be either sparse or dense, they
    can't be mixed.

    Parameters
    ----------
    x : array-like or sparse matrix
        First array to compare.

    y : array-like or sparse matrix
        Second array to compare.

    rtol : float, optional
        relative tolerance; see numpy.allclose

    atol : float, optional
        absolute tolerance; see numpy.allclose. Note that the default here is
        more tolerant than the default for numpy.testing.assert_allclose, where
        atol=0.
    
