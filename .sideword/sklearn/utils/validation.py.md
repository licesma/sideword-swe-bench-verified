---
style: numpy
---

## <module> {doc}
Utilities for input validation

## <module>#import:functools {lead}
Authors: Olivier Grisel
         Gael Varoquaux
         Andreas Mueller
         Lars Buitinck
         Alexandre Gramfort
         Nicolas Tresegnie
         Sylvain Marie
License: BSD 3 clause

## <module>#import:numpy.core.numeric {lead}
mypy error: Module 'numpy.core.numeric' has no attribute 'ComplexWarning'

## _deprecate_positional_args {lead}
This function is not used anymore at this moment in the code base but we keep it in
case that we merge a new public function without kwarg only by mistake, which would
require a deprecation cycle to fix.

## _deprecate_positional_args {doc}
Decorator for methods that issues warnings for positional arguments.

    Using the keyword-only argument syntax in pep 3102, arguments after the
    * will issue a warning when passed as a positional argument.

    Parameters
    ----------
    func : callable, default=None
        Function to check arguments on.
    version : callable, default="1.3"
        The version when positional arguments will result in error.
    

## _deprecate_positional_args._inner_deprecate_positional_args.inner_f#assign:args_msg~1 {lead}
extra_args > 0

## _assert_all_finite {doc}
Like assert_all_finite, but only for ndarray.

## _assert_all_finite#if:X.dtype == np.dtype("object") and not allow_nan {lead}
for object dtype data, we only check for NaNs (GH-13254)

## _assert_all_finite#if:X.dtype.kind not in "fc" {lead}
We need only consider float arrays, hence can early return for all else.

## _assert_all_finite#with:np.errstate(over="ignore") {lead}
First try an O(n) time, O(1) space solution for the common case that
everything is finite; fall back to O(n) space `np.isinf/isnan` or custom
Cython implementation to prevent false positives and provide a detailed
error message.

## _assert_all_finite#assign:use_cython {lead}
Cython implementation doesn't support FP16 or complex numbers

## _assert_all_finite#if:has_inf or has_nan_error/if:estimator_name and input_name == "X" and has_nan_error/assign:msg_err {lead}
Improve the error message on how to handle missing values in
scikit-learn.

## assert_all_finite {doc}
Throw a ValueError if X contains NaN or infinity.

    Parameters
    ----------
    X : {ndarray, sparse matrix}
        The input data.

    allow_nan : bool, default=False
        If True, do not throw error when `X` contains NaN.

    estimator_name : str, default=None
        The estimator name, used to construct the error message.

    input_name : str, default=""
        The data name used to construct the error message. In particular
        if `input_name` is "X" and the data has NaN values and
        allow_nan is False, the error message will link to the imputer
        documentation.
    

## as_float_array {doc}
Convert an array-like to an array of floats.

    The new dtype will be np.float32 or np.float64, depending on the original
    type. The function can create a copy or modify the argument depending
    on the argument copy.

    Parameters
    ----------
    X : {array-like, sparse matrix}
        The input data.

    copy : bool, default=True
        If True, a copy of X will be created. If False, a copy may still be
        returned if X's dtype is not a floating point type.

    force_all_finite : bool or 'allow-nan', default=True
        Whether to raise an error on np.inf, np.nan, pd.NA in X. The
        possibilities are:

        - True: Force all values of X to be finite.
        - False: accepts np.inf, np.nan, pd.NA in X.
        - 'allow-nan': accepts only np.nan and pd.NA values in X. Values cannot
          be infinite.

        .. versionadded:: 0.20
           ``force_all_finite`` accepts the string ``'allow-nan'``.

        .. versionchanged:: 0.23
           Accepts `pd.NA` and converts it into `np.nan`

    Returns
    -------
    XT : {ndarray, sparse matrix}
        An array of type float.
    

## as_float_array#if:isinstance(X, np.matrix) or ( not isinstance(X, np.ndarray) and not sp.issparse(X) )/elif:X.dtype in [np.float32, np.float64] {trail}
is numpy array

## _is_arraylike {doc}
Returns whether the input is array-like.

## _is_arraylike_not_scalar {doc}
Return True if array is array-like and not a scalar

## _num_features {doc}
Return the number of features in an array-like X.

    This helper function tries hard to avoid to materialize an array version
    of X unless necessary. For instance, if X is a list of lists,
    this function will return the length of the first element, assuming
    that subsequent elements are all lists of the same length without
    checking.
    Parameters
    ----------
    X : array-like
        array-like to get the number of features.

    Returns
    -------
    features : int
        Number of features
    

## _num_features#if:not hasattr(X, "__len__") and not hasattr(X, "shape")/assign:X {lead}
Only convert X to a numpy array if there is no cheaper, heuristic
option.

## _num_features#if:isinstance(first_sample, (str, bytes, dict)) {lead}
Do not consider an array-like of strings or dicts to be a 2D array

## _num_features#try/return {lead}
If X is a list of lists, for instance, we assume that all nested
lists have the same length without checking or converting to
a numpy array to keep this function call as cheap as possible.

## _num_samples {doc}
Return number of samples in array-like x.

## _num_samples#if:hasattr(x, "fit") and callable(x.fit)/raise:TypeError {lead}
Don't get num_samples from an ensembles length!

## _num_samples#if:hasattr(x, "shape") and x.shape is not None/if:isinstance(x.shape[0], numbers.Integral) {lead}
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
        - If string, the location where to create the `joblib.Memory` interface.
        - If None, no caching is done and the Memory object is completely transparent.

    Returns
    -------
    memory : object with the joblib.Memory interface
        A correct joblib.Memory object.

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
    

## _make_indexable {doc}
Ensure iterable supports indexing or convert to an indexable variant.

    Convert sparse matrices to csr and other non-indexable iterable to arrays.
    Let `None` and indexable objects (e.g. pandas dataframes) pass unchanged.

    Parameters
    ----------
    iterable : {list, dataframe, ndarray, sparse matrix} or None
        Object to be converted to an indexable iterable.
    

## indexable {doc}
Make arrays indexable for cross-validation.

    Checks consistent length, passes through None, and ensures that everything
    can be indexed by converting sparse matrices to csr and converting
    non-interable objects to arrays.

    Parameters
    ----------
    *iterables : {lists, dataframes, ndarrays, sparse matrices}
        List of objects to ensure sliceability.

    Returns
    -------
    result : list of {ndarray, sparse matrix, dataframe} or None
        Returns a list containing indexable arrays (i.e. NumPy array,
        sparse matrix, or dataframe) or `None`.
    

## _ensure_sparse_format {doc}
Convert a sparse matrix to a given format.

    Checks the sparse format of spmatrix and converts if necessary.

    Parameters
    ----------
    spmatrix : sparse matrix
        Input to validate and convert.

    accept_sparse : str, bool or list/tuple of str
        String[s] representing allowed sparse matrix formats ('csc',
        'csr', 'coo', 'dok', 'bsr', 'lil', 'dia'). If the input is sparse but
        not in the allowed format, it will be converted to the first listed
        format. True allows the input to be any format. False means
        that a sparse matrix input will raise an error.

    dtype : str, type or None
        Data type of result. If None, the dtype of the input is preserved.

    copy : bool
        Whether a forced copy will be triggered. If copy=False, a copy might
        be triggered by a conversion.

    force_all_finite : bool or 'allow-nan'
        Whether to raise an error on np.inf, np.nan, pd.NA in X. The
        possibilities are:

        - True: Force all values of X to be finite.
        - False: accepts np.inf, np.nan, pd.NA in X.
        - 'allow-nan': accepts only np.nan and pd.NA values in X. Values cannot
          be infinite.

        .. versionadded:: 0.20
           ``force_all_finite`` accepts the string ``'allow-nan'``.

        .. versionchanged:: 0.23
           Accepts `pd.NA` and converts it into `np.nan`


    estimator_name : str, default=None
        The estimator name, used to construct the error message.

    input_name : str, default=""
        The data name used to construct the error message. In particular
        if `input_name` is "X" and the data has NaN values and
        allow_nan is False, the error message will link to the imputer
        documentation.

    Returns
    -------
    spmatrix_converted : sparse matrix.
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

## _pandas_dtype_needs_early_conversion {doc}
Return True if pandas extension pd_dtype need to be converted early.

## _pandas_dtype_needs_early_conversion#import:pandas.api.types {lead}
Check these early for pandas versions without extension dtypes

## _pandas_dtype_needs_early_conversion#if:is_bool_dtype(pd_dtype)/return {lead}
bool and extension booleans need early converstion because __array__
converts mixed dtype dataframes into object dtypes

## _pandas_dtype_needs_early_conversion#if:is_sparse(pd_dtype)/return {lead}
Sparse arrays will be converted later in `check_array`

## _pandas_dtype_needs_early_conversion#if:is_sparse(pd_dtype) or not is_extension_array_dtype(pd_dtype)/return {lead}
Sparse arrays will be converted later in `check_array`
Only handle extension arrays for integer and floats

## _pandas_dtype_needs_early_conversion#if:is_sparse(pd_dtype) or not is_extension_array_dtype(pd_dtype)/elif:is_float_dtype(pd_dtype)/return {lead}
Float ndarrays can normally support nans. They need to be converted
first to map pd.NA to np.nan

## _pandas_dtype_needs_early_conversion#if:is_sparse(pd_dtype) or not is_extension_array_dtype(pd_dtype)/elif:is_integer_dtype(pd_dtype)/return {lead}
XXX: Warn when converting from a high integer to a float

## check_array {doc}
Input validation on an array, list, sparse matrix or similar.

    By default, the input is checked to be a non-empty 2D array containing
    only finite values. If the dtype of the array is object, attempt
    converting to float, raising on failure.

    Parameters
    ----------
    array : object
        Input object to check / convert.

    accept_sparse : str, bool or list/tuple of str, default=False
        String[s] representing allowed sparse matrix formats, such as 'csc',
        'csr', etc. If the input is sparse but not in the allowed format,
        it will be converted to the first listed format. True allows the input
        to be any format. False means that a sparse matrix input will
        raise an error.

    accept_large_sparse : bool, default=True
        If a CSR, CSC, COO or BSR sparse matrix is supplied and accepted by
        accept_sparse, accept_large_sparse=False will cause it to be accepted
        only if its indices are stored with a 32-bit dtype.

        .. versionadded:: 0.20

    dtype : 'numeric', type, list of type or None, default='numeric'
        Data type of result. If None, the dtype of the input is preserved.
        If "numeric", dtype is preserved unless array.dtype is object.
        If dtype is a list of types, conversion on the first type is only
        performed if the dtype of the input is not in the list.

    order : {'F', 'C'} or None, default=None
        Whether an array will be forced to be fortran or c-style.
        When order is None (default), then if copy=False, nothing is ensured
        about the memory layout of the output array; otherwise (copy=True)
        the memory layout of the returned array is kept as close as possible
        to the original array.

    copy : bool, default=False
        Whether a forced copy will be triggered. If copy=False, a copy might
        be triggered by a conversion.

    force_all_finite : bool or 'allow-nan', default=True
        Whether to raise an error on np.inf, np.nan, pd.NA in array. The
        possibilities are:

        - True: Force all values of array to be finite.
        - False: accepts np.inf, np.nan, pd.NA in array.
        - 'allow-nan': accepts only np.nan and pd.NA values in array. Values
          cannot be infinite.

        .. versionadded:: 0.20
           ``force_all_finite`` accepts the string ``'allow-nan'``.

        .. versionchanged:: 0.23
           Accepts `pd.NA` and converts it into `np.nan`

    ensure_2d : bool, default=True
        Whether to raise a value error if array is not 2D.

    allow_nd : bool, default=False
        Whether to allow array.ndim > 2.

    ensure_min_samples : int, default=1
        Make sure that the array has a minimum number of samples in its first
        axis (rows for a 2D array). Setting to 0 disables this check.

    ensure_min_features : int, default=1
        Make sure that the 2D array has some minimum number of features
        (columns). The default value of 1 rejects empty datasets.
        This check is only enforced when the input data has effectively 2
        dimensions or is originally 1D and ``ensure_2d`` is True. Setting to 0
        disables this check.

    estimator : str or estimator instance, default=None
        If passed, include the name of the estimator in warning messages.

    input_name : str, default=""
        The data name used to construct the error message. In particular
        if `input_name` is "X" and the data has NaN values and
        allow_nan is False, the error message will link to the imputer
        documentation.

        .. versionadded:: 1.1.0

    Returns
    -------
    array_converted : object
        The converted and validated array.
    

## check_array#assign:array_orig {lead}
store reference to original array to check if copy is needed when
function returns

## check_array#assign:dtype_numeric {lead}
store whether originally we wanted numeric dtype

## check_array#if:not hasattr(dtype_orig, "kind")/assign:dtype_orig {lead}
not a data type (e.g. a column named dtype in a pandas DataFrame)

## check_array#assign:dtypes_orig {lead}
check if the object contains several dtypes (typically a pandas
DataFrame), and store them. If not, store None.

## check_array#if:hasattr(array, "dtypes") and hasattr(array.dtypes, "__array__")/with:suppress(ImportError) {lead}
throw warning if columns are sparse. If all columns are sparse, then
array.sparse exists and sparsity will be preserved (later).

## check_array#if:hasattr(array, "dtypes") and hasattr(array.dtypes, "__array__")/elif:hasattr(array, "iloc") and hasattr(array, "dtype")/assign:pandas_requires_conversion {lead}
array is a pandas series

## check_array#if:hasattr(array, "dtypes") and hasattr(array.dtypes, "__array__")/elif:hasattr(array, "iloc") and hasattr(array, "dtype")/if:isinstance(array.dtype, np.dtype)/else/assign:dtype_orig {lead}
Set to None to let array.astype work out the best dtype

## check_array#if:dtype_numeric/if:dtype_orig is not None and dtype_orig.kind == "O"/assign:dtype {lead}
if input is object, convert to float.

## check_array#if:isinstance(dtype, (list, tuple))/if:dtype_orig is not None and dtype_orig in dtype/assign:dtype {lead}
no dtype conversion required

## check_array#if:isinstance(dtype, (list, tuple))/if:dtype_orig is not None and dtype_orig in dtype/else/assign:dtype {lead}
dtype conversion required. Let's select the first element of the
list of accepted types.

## check_array#if:pandas_requires_conversion/assign:new_dtype {lead}
pandas dataframe requires conversion earlier to handle extension dtypes with
nans
Use the original dtype for conversion if dtype is None

## check_array#if:pandas_requires_conversion/assign:dtype {lead}
Since we converted here, we do not need to convert again later

## check_array#if:hasattr(array, "sparse") and array.ndim > 1 {lead}
When all dataframe columns are sparse, convert to a sparse array

## check_array#if:hasattr(array, "sparse") and array.ndim > 1/with:suppress(ImportError)/if:array.dtypes.apply(is_sparse).all()/assign:array {lead}
DataFrame.sparse only supports `to_coo`

## check_array#if:sp.issparse(array)/else/with:warnings.catch_warnings() {lead}
If np.array(..) gives ComplexWarning, then we convert the warning
to an error. This is needed because specifying a non complex
dtype to the function converts complex to real dtype,
thereby passing the test made in the lines following the scope
of warnings context manager.

## check_array#if:sp.issparse(array)/else/with:warnings.catch_warnings()/try/if:dtype is not None and np.dtype(dtype).kind in "iu"/assign:array~1 {lead}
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

## check_array#if:copy/if:xp.__name__ in {"numpy", "numpy.array_api"}/if:np.may_share_memory(array, array_orig) {lead}
only make a copy if `array` and `array_orig` may share memory`

## check_array#if:copy/if:xp.__name__ in {"numpy", "numpy.array_api"}/else/assign:array {lead}
always make a copy for non-numpy arrays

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
    X : {ndarray, list, sparse matrix}
        Input data.

    y : {ndarray, list, sparse matrix}
        Labels.

    accept_sparse : str, bool or list of str, default=False
        String[s] representing allowed sparse matrix formats, such as 'csc',
        'csr', etc. If the input is sparse but not in the allowed format,
        it will be converted to the first listed format. True allows the input
        to be any format. False means that a sparse matrix input will
        raise an error.

    accept_large_sparse : bool, default=True
        If a CSR, CSC, COO or BSR sparse matrix is supplied and accepted by
        accept_sparse, accept_large_sparse will cause it to be accepted only
        if its indices are stored with a 32-bit dtype.

        .. versionadded:: 0.20

    dtype : 'numeric', type, list of type or None, default='numeric'
        Data type of result. If None, the dtype of the input is preserved.
        If "numeric", dtype is preserved unless array.dtype is object.
        If dtype is a list of types, conversion on the first type is only
        performed if the dtype of the input is not in the list.

    order : {'F', 'C'}, default=None
        Whether an array will be forced to be fortran or c-style.

    copy : bool, default=False
        Whether a forced copy will be triggered. If copy=False, a copy might
        be triggered by a conversion.

    force_all_finite : bool or 'allow-nan', default=True
        Whether to raise an error on np.inf, np.nan, pd.NA in X. This parameter
        does not influence whether y can have np.inf, np.nan, pd.NA values.
        The possibilities are:

        - True: Force all values of X to be finite.
        - False: accepts np.inf, np.nan, pd.NA in X.
        - 'allow-nan': accepts only np.nan or pd.NA values in X. Values cannot
          be infinite.

        .. versionadded:: 0.20
           ``force_all_finite`` accepts the string ``'allow-nan'``.

        .. versionchanged:: 0.23
           Accepts `pd.NA` and converts it into `np.nan`

    ensure_2d : bool, default=True
        Whether to raise a value error if X is not 2D.

    allow_nd : bool, default=False
        Whether to allow X.ndim > 2.

    multi_output : bool, default=False
        Whether to allow 2D y (array or sparse matrix). If false, y will be
        validated as a vector. y cannot have np.nan or np.inf values if
        multi_output=True.

    ensure_min_samples : int, default=1
        Make sure that X has a minimum number of samples in its first
        axis (rows for a 2D array).

    ensure_min_features : int, default=1
        Make sure that the 2D array has some minimum number of features
        (columns). The default value of 1 rejects empty datasets.
        This check is only enforced when X has effectively 2 dimensions or
        is originally 1D and ``ensure_2d`` is True. Setting to 0 disables
        this check.

    y_numeric : bool, default=False
        Whether to ensure that y has a numeric type. If dtype of y is object,
        it is converted to float64. Should only be used for regression
        algorithms.

    estimator : str or estimator instance, default=None
        If passed, include the name of the estimator in warning messages.

    Returns
    -------
    X_converted : object
        The converted and validated X.

    y_converted : object
        The converted and validated y.
    

## _check_y {doc}
Isolated part of check_X_y dedicated to y validation

## column_or_1d {doc}
Ravel column or 1d numpy array, else raises an error.

    Parameters
    ----------
    y : array-like
       Input data.

    dtype : data-type, default=None
        Data type for `y`.

        .. versionadded:: 1.2

    warn : bool, default=False
       To control display of warnings.

    Returns
    -------
    y : ndarray
       Output data.

    Raises
    ------
    ValueError
        If `y` is not a 1D array or a 2D array with a single row or column.
    

## check_random_state {doc}
Turn seed into a np.random.RandomState instance.

    Parameters
    ----------
    seed : None, int or instance of RandomState
        If seed is None, return the RandomState singleton used by np.random.
        If seed is an int, return a new RandomState instance seeded with seed.
        If seed is already a RandomState instance, return it.
        Otherwise raise ValueError.

    Returns
    -------
    :class:`numpy:numpy.random.RandomState`
        The random state object based on `seed` parameter.
    

## check_symmetric {doc}
Make sure that array is 2D, square and symmetric.

    If the array is not symmetric, then a symmetrized version is returned.
    Optionally, a warning or exception is raised if the matrix is not
    symmetric.

    Parameters
    ----------
    array : {ndarray, sparse matrix}
        Input object to check / convert. Must be two-dimensional and square,
        otherwise a ValueError will be raised.

    tol : float, default=1e-10
        Absolute tolerance for equivalence of arrays. Default = 1E-10.

    raise_warning : bool, default=True
        If True then raise a warning if conversion is required.

    raise_exception : bool, default=False
        If True then raise an exception if array is not symmetric.

    Returns
    -------
    array_sym : {ndarray, sparse matrix}
        Symmetrized version of the input array, i.e. the average of array
        and array.transpose(). If sparse, then duplicate entries are first
        summed and zeros are eliminated.
    

## check_symmetric#if:sp.issparse(array)/if:diff.format not in ["csr", "csc", "coo"] {lead}
only csr, csc, and coo have `data` attribute

## check_is_fitted {doc}
Perform is_fitted validation for estimator.

    Checks if the estimator is fitted by verifying the presence of
    fitted attributes (ending with a trailing underscore) and otherwise
    raises a NotFittedError with the given message.

    If an estimator does not set any attributes with a trailing underscore, it
    can define a ``__sklearn_is_fitted__`` method returning a boolean to specify if the
    estimator is fitted or not.

    Parameters
    ----------
    estimator : estimator instance
        Estimator instance for which the check is performed.

    attributes : str, list or tuple of str, default=None
        Attribute name(s) given as string or a list/tuple of strings
        Eg.: ``["coef_", "estimator_", ...], "coef_"``

        If `None`, `estimator` is considered fitted if there exist an
        attribute that ends with a underscore and does not start with double
        underscore.

    msg : str, default=None
        The default error message is, "This %(name)s instance is not fitted
        yet. Call 'fit' with appropriate arguments before using this
        estimator."

        For custom messages if "%(name)s" is present in the message string,
        it is substituted for the estimator name.

        Eg. : "Estimator, %(name)s, must be fitted before sparsifying".

    all_or_any : callable, {all, any}, default=all
        Specify whether all or any of the given attributes must exist.

    Raises
    ------
    TypeError
        If the estimator is a class or not an estimator instance

    NotFittedError
        If the attributes are not found.
    

## check_non_negative {doc}

    Check if there is any negative value in an array.

    Parameters
    ----------
    X : {array-like, sparse matrix}
        Input data.

    whom : str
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

    min_val : float or int, default=None
        The minimum valid value the parameter can take. If None (default) it
        is implied that the parameter does not have a lower bound.

    max_val : float or int, default=None
        The maximum valid value the parameter can take. If None (default) it
        is implied that the parameter does not have an upper bound.

    include_boundaries : {"left", "right", "both", "neither"}, default="both"
        Whether the interval defined by `min_val` and `max_val` should include
        the boundaries. Possible choices are:

        - `"left"`: only `min_val` is included in the valid interval.
          It is equivalent to the interval `[ min_val, max_val )`.
        - `"right"`: only `max_val` is included in the valid interval.
          It is equivalent to the interval `( min_val, max_val ]`.
        - `"both"`: `min_val` and `max_val` are included in the valid interval.
          It is equivalent to the interval `[ min_val, max_val ]`.
        - `"neither"`: neither `min_val` nor `max_val` are included in the
          valid interval. It is equivalent to the interval `( min_val, max_val )`.

    Returns
    -------
    x : numbers.Number
        The validated number.

    Raises
    ------
    TypeError
        If the parameter's type does not match the desired type.

    ValueError
        If the parameter's value violates the given bounds.
        If `min_val`, `max_val` and `include_boundaries` are inconsistent.
    

## check_scalar.type_name {doc}
Convert type into humman readable string.

## _check_psd_eigenvalues#assign:significant_imag_ratio {lead~1}
note: the minimum value available is
 - single-precision: np.finfo('float32').eps = 1.2e-07
 - double-precision: np.finfo('float64').eps = 2.2e-16

## _check_psd_eigenvalues#assign:significant_imag_ratio {lead~2}
the various thresholds used for validation
we may wish to change the value according to precision.

## _check_psd_eigenvalues#if:not np.isreal(lambdas).all() {lead}
Check that there are no significant imaginary parts

## _check_psd_eigenvalues#if:not np.isreal(lambdas).all()/if:enable_warnings {lead}
warn about imaginary parts being removed

## _check_psd_eigenvalues#assign:lambdas~2 {lead}
Remove all imaginary parts (even if zero)

## _check_psd_eigenvalues#assign:max_eig {lead}
Check that there are no significant negative eigenvalues

## _check_psd_eigenvalues#if:max_eig < 0/else/if:min_eig < -significant_neg_ratio * max_eig and min_eig < -significant_neg_value/elif:min_eig < 0/if:enable_warnings {lead}
Remove all negative values and warn about it

## _check_psd_eigenvalues#assign:too_small_lambdas {lead}
Check for conditioning (small positive non-zeros)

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

    X : {ndarray, list, sparse matrix}
        Input data.

    only_non_negative : bool, default=False,
        Whether or not the weights are expected to be non-negative.

        .. versionadded:: 1.0

    dtype : dtype, default=None
        dtype of the validated `sample_weight`.
        If None, and the input `sample_weight` is an array, the dtype of the
        input is preserved; otherwise an array with the default numpy dtype
        is be allocated.  If `dtype` is not one of `float32`, `float64`,
        `None`, the output will be of dtype `float64`.

    copy : bool, default=False
        If True, a copy of sample_weight will be created.

    Returns
    -------
    sample_weight : ndarray of shape (n_samples,)
        Validated sample weight. It is guaranteed to be "C" contiguous.
    

## _allclose_dense_sparse {doc}
Check allclose for sparse and dense data.

    Both x and y need to be either sparse or dense, they
    can't be mixed.

    Parameters
    ----------
    x : {array-like, sparse matrix}
        First array to compare.

    y : {array-like, sparse matrix}
        Second array to compare.

    rtol : float, default=1e-7
        Relative tolerance; see numpy.allclose.

    atol : float, default=1e-9
        absolute tolerance; see numpy.allclose. Note that the default here is
        more tolerant than the default for numpy.testing.assert_allclose, where
        atol=0.
    

## _check_fit_params {doc}
Check and validate the parameters passed during `fit`.

    Parameters
    ----------
    X : array-like of shape (n_samples, n_features)
        Data array.

    fit_params : dict
        Dictionary containing the parameters passed at fit.

    indices : array-like of shape (n_samples,), default=None
        Indices to be selected if the parameter has the same size as `X`.

    Returns
    -------
    fit_params_validated : dict
        Validated parameters. We ensure that the values support indexing.
    

## _check_fit_params#for:param_key, param_value in fit_params.items()/if:not _is_arraylike(param_value) or _num_samples(param_value) != _num_samples( X )/assign:fit_params_validated[param_key] {lead}
Non-indexable pass-through (for now for backward-compatibility).
https://github.com/scikit-learn/scikit-learn/issues/15805

## _check_fit_params#for:param_key, param_value in fit_params.items()/if:not _is_arraylike(param_value) or _num_samples(param_value) != _num_samples( X )/else/assign:fit_params_validated[param_key]~1 {lead}
Any other fit_params should support indexing
(e.g. for cross-validation).

## _get_feature_names {doc}
Get feature names from X.

    Support for other array containers should place its implementation here.

    Parameters
    ----------
    X : {ndarray, dataframe} of shape (n_samples, n_features)
        Array container to extract feature names.

        - pandas dataframe : The columns will be considered to be feature
          names. If the dataframe contains non-string feature names, `None` is
          returned.
        - All other array containers will return `None`.

    Returns
    -------
    names: ndarray or None
        Feature names of `X`. Unrecognized array containers will return `None`.
    

## _get_feature_names#if:hasattr(X, "columns") {lead}
extract feature names for support array containers

## _get_feature_names#if:len(types) > 1 and "str" in types {lead}
mixed type of string and non-string is not supported

## _get_feature_names#if:len(types) == 1 and types[0] == "str" {lead}
Only feature names of all strings are supported

## _check_feature_names_in {doc}
Check `input_features` and generate names if needed.

    Commonly used in :term:`get_feature_names_out`.

    Parameters
    ----------
    input_features : array-like of str or None, default=None
        Input features.

        - If `input_features` is `None`, then `feature_names_in_` is
          used as feature names in. If `feature_names_in_` is not defined,
          then the following input feature names are generated:
          `["x0", "x1", ..., "x(n_features_in_ - 1)"]`.
        - If `input_features` is an array-like, then `input_features` must
          match `feature_names_in_` if `feature_names_in_` is defined.

    generate_names : bool, default=True
        Whether to generate names when `input_features` is `None` and
        `estimator.feature_names_in_` is not defined. This is useful for transformers
        that validates `input_features` but do not require them in
        :term:`get_feature_names_out` e.g. `PCA`.

    Returns
    -------
    feature_names_in : ndarray of str or `None`
        Feature names in.
    

## _check_feature_names_in#if:n_features_in_ is None {lead}
Generates feature names if `n_features_in_` is defined

## _generate_get_feature_names_out {doc}
Generate feature names out for estimator using the estimator name as the prefix.

    The input_feature names are validated but not used. This function is useful
    for estimators that generate their own names based on `n_features_out`, i.e. PCA.

    Parameters
    ----------
    estimator : estimator instance
        Estimator producing output feature names.

    n_feature_out : int
        Number of feature names out.

    input_features : array-like of str or None, default=None
        Only used to validate feature names with `estimator.feature_names_in_`.

    Returns
    -------
    feature_names_in : ndarray of str or `None`
        Feature names in.
    

## _check_monotonic_cst {doc}
Check the monotonic constraints and return the corresponding array.

    This helper function should be used in the `fit` method of an estimator
    that supports monotonic constraints and called after the estimator has
    introspected input data to set the `n_features_in_` and optionally the
    `feature_names_in_` attributes.

    .. versionadded:: 1.2

    Parameters
    ----------
    estimator : estimator instance

    monotonic_cst : array-like of int, dict of str or None, default=None
        Monotonic constraints for the features.

        - If array-like, then it should contain only -1, 0 or 1. Each value
            will be checked to be in [-1, 0, 1]. If a value is -1, then the
            corresponding feature is required to be monotonically decreasing.
        - If dict, then it the keys should be the feature names occurring in
            `estimator.feature_names_in_` and the values should be -1, 0 or 1.
        - If None, then an array of 0s will be allocated.

    Returns
    -------
    monotonic_cst : ndarray of int
        Monotonic constraints for each feature.
    

## _check_monotonic_cst#if:monotonic_cst is None or isinstance(monotonic_cst, dict)/if:isinstance(original_monotonic_cst, dict)/call:unexpected_feature_names.sort {trail}
deterministic error message
