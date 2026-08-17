---
style: numpy
---

## <module> {doc}
Testing utilities.

## <module>#import:os {lead}
Copyright (c) 2011, 2012
Authors: Pietro Berkes,
         Andreas Muller
         Mathieu Blondel
         Olivier Grisel
         Arnaud Joly
         Denis Engemann
         Giorgio Patrini
         Thierry Guillemot
License: BSD 3 clause

## <module>#try~1 {lead}
WindowsError only exist on Windows

## assert_raises_regexp {lead}
assert_raises_regexp is deprecated in Python 3.4 in favor of
assert_raises_regex but lets keep the backward compat in scikit-learn with
the old name for now

## assert_warns {doc}
Test that a certain warning occurs.

    Parameters
    ----------
    warning_class : the warning class
        The class to test for, e.g. UserWarning.

    func : callable
        Callable object to trigger warnings.

    *args : the positional arguments to `func`.

    **kw : the keyword arguments to `func`

    Returns
    -------

    result : the return value of `func`

    

## assert_warns#with:warnings.catch_warnings(record=True)/call:warnings.simplefilter {lead}
Cause all warnings to always be triggered.

## assert_warns#with:warnings.catch_warnings(record=True)/assign:result {lead}
Trigger a warning.

## assert_warns#with:warnings.catch_warnings(record=True)/if:hasattr(np, 'VisibleDeprecationWarning')/assign:w {lead}
Filter out numpy-specific warnings in numpy >= 1.9

## assert_warns#with:warnings.catch_warnings(record=True)/if:not len(w) > 0 {lead}
Verify some things

## assert_warns_message#call:clean_warning_registry {lead}
very important to avoid uncontrolled state propagation

## assert_warns_message {doc}
Test that a certain warning occurs and with a certain message.

    Parameters
    ----------
    warning_class : the warning class
        The class to test for, e.g. UserWarning.

    message : str | callable
        The message or a substring of the message to test for. If callable,
        it takes a string as the argument and will trigger an AssertionError
        if the callable returns `False`.

    func : callable
        Callable object to trigger warnings.

    *args : the positional arguments to `func`.

    **kw : the keyword arguments to `func`.

    Returns
    -------
    result : the return value of `func`

    

## assert_warns_message#with:warnings.catch_warnings(record=True)/call:warnings.simplefilter {lead}
Cause all warnings to always be triggered.

## assert_warns_message#with:warnings.catch_warnings(record=True)/if:hasattr(np, 'VisibleDeprecationWarning')/call:warnings.simplefilter {lead}
Let's not catch the numpy internal DeprecationWarnings

## assert_warns_message#with:warnings.catch_warnings(record=True)/assign:result {lead}
Trigger a warning.

## assert_warns_message#with:warnings.catch_warnings(record=True)/if:not len(w) > 0 {lead}
Verify some things

## assert_warns_message#with:warnings.catch_warnings(record=True)/for:index in [i for i, x in enumerate(found) if x] {lead}
Checks the message of all warnings belong to warning_class

## assert_warns_message#with:warnings.catch_warnings(record=True)/for:index in [i for i, x in enumerate(found) if x]/assign:msg~1 {lead}
substring will match, the entire message with typo won't

## assert_warns_message#with:warnings.catch_warnings(record=True)/for:index in [i for i, x in enumerate(found) if x]/assign:msg~1 {trail}
For Python 3 compatibility

## assert_warns_message#with:warnings.catch_warnings(record=True)/for:index in [i for i, x in enumerate(found) if x]/if:callable(message) {trail}
add support for certain tests

## assert_warns_div0 {doc}
Assume that numpy's warning for divide by zero is raised

    Handles the case of platforms that do not support warning on divide by zero

    Parameters
    ----------
    func
    *args
    **kw
    

## assert_warns_div0#with:np.errstate(divide='warn', invalid='warn')/try/except:AssertionError/return {lead}
This platform does not report numpy divide by zeros

## assert_no_warnings {lead}
To remove when we support numpy 1.7

## assert_no_warnings {doc}

    Parameters
    ----------
    func
    *args
    **kw
    

## assert_no_warnings#call:clean_warning_registry {lead}
very important to avoid uncontrolled state propagation

## assert_no_warnings#with:warnings.catch_warnings(record=True)/if:hasattr(np, 'VisibleDeprecationWarning')/assign:w {lead}
Filter out numpy-specific warnings in numpy >= 1.9

## ignore_warnings#if:isinstance(obj, type) and issubclass(obj, Warning)/assign:warning_name {lead}
Avoid common pitfall of passing category as the first positional
argument which result in the test not being run

## _IgnoreWarnings {doc}
Improved and simplified Python warnings context manager and decorator.

    This class allows the user to ignore the warnings raised by a function.
    Copied from Python 2.7.5 and modified as required.

    Parameters
    ----------
    category : tuple of warning class, default to Warning
        The category to filter. By default, all the categories will be muted.

    

## _IgnoreWarnings.__call__ {doc}
Decorator to catch and hide warnings without visual nesting.

## assert_raise_message {doc}
Helper function to test the message raised in an exception.

    Given an exception, a callable to raise the exception, and
    a message string, tests that the correct exception is raised and
    that the message is a substring of the error thrown. Used to test
    that the specific message thrown during an exception is correct.

    Parameters
    ----------
    exceptions : exception or tuple of exception
        An Exception object.

    message : str
        The error message or a substring of the error message.

    function : callable
        Callable object to raise error.

    *args : the positional arguments to `function`.

    **kwargs : the keyword arguments to `function`.
    

## assert_raise_message#try/else/if:isinstance(exceptions, tuple) {lead}
concatenate exception names

## assert_allclose_dense_sparse {doc}
Assert allclose for sparse and dense data.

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

    err_msg : string, default=''
        Error message to raise.
    

## assert_allclose_dense_sparse#if:sp.sparse.issparse(x) and sp.sparse.issparse(y)/elif:not sp.sparse.issparse(x) and not sp.sparse.issparse(y)/call:assert_allclose {lead}
both dense

## fake_mldata {doc}
Create a fake mldata data set.

    .. deprecated:: 0.20
        Will be removed in version 0.22

    Parameters
    ----------
    columns_dict : dict, keys=str, values=ndarray
        Contains data as columns_dict[column_name] = array of data.

    dataname : string
        Name of data set.

    matfile : string or file object
        The file name string or the file-like object of the output file.

    ordering : list, default None
        List of column_names, determines the ordering in the data set.

    Notes
    -----
    This function transposes all arrays, while fetch_mldata only transposes
    'data', keep that into account in the tests.
    

## fake_mldata#for:name in datasets {lead}
transpose all variables

## fake_mldata#assign:datasets['mldata_descr_ordering'] {lead}
NOTE: setting up this array is tricky, because of the way Matlab
re-packages 1D arrays

## mock_mldata_urlopen {doc}
Object that mocks the urlopen function to fake requests to mldata.

    When requesting a dataset with a name that is in mock_datasets, this object
    creates a fake dataset in a StringIO object and returns it. Otherwise, it
    raises an HTTPError.

    .. deprecated:: 0.20
        Will be removed in version 0.22

    Parameters
    ----------
    mock_datasets : dict
        A dictionary of {dataset_name: data_dict}, or
        {dataset_name: (data_dict, ordering). `data_dict` itself is a
        dictionary of {column_name: data_array}, and `ordering` is a list of
        column_names to determine the ordering in the data set (see
        :func:`fake_mldata` for details).
    

## mock_mldata_urlopen.__call__ {doc}

        Parameters
        ----------
        urlname : string
            The url
        

## install_mldata_mock {doc}

    Parameters
    ----------
    mock_datasets : dict
        A dictionary of {dataset_name: data_dict}, or
        {dataset_name: (data_dict, ordering). `data_dict` itself is a
        dictionary of {column_name: data_array}, and `ordering` is a list of
        column_names to determine the ordering in the data set (see
        :func:`fake_mldata` for details).
    

## install_mldata_mock#import:sklearn {lead}
Lazy import to avoid mutually recursive imports

## uninstall_mldata_mock#import:sklearn {lead}
Lazy import to avoid mutually recursive imports

## META_ESTIMATORS {lead}
Meta estimators need another estimator to be instantiated.

## OTHER {lead}
estimators that there is no way to default-construct sensibly

## DONT_TEST {lead}
some strange ones

## DONT_TEST#item:'ZeroEstimator' {lead}
GradientBoosting base estimators, maybe should
exclude them in another way

## all_estimators {doc}
Get a list of all estimators from sklearn.

    This function crawls the module and gets all classes that inherit
    from BaseEstimator. Classes that are defined in test-modules are not
    included.
    By default meta_estimators such as GridSearchCV are also not included.

    Parameters
    ----------
    include_meta_estimators : boolean, default=False
        Whether to include meta-estimators that can be constructed using
        an estimator as their first argument. These are currently
        BaseEnsemble, OneVsOneClassifier, OutputCodeClassifier,
        OneVsRestClassifier, RFE, RFECV.

    include_other : boolean, default=False
        Wether to include meta-estimators that are somehow special and can
        not be default-constructed sensibly. These are currently
        Pipeline, FeatureUnion and GridSearchCV

    type_filter : string, list of string,  or None, default=None
        Which kind of estimators should be returned. If None, no filter is
        applied and all estimators are returned.  Possible values are
        'classifier', 'regressor', 'cluster' and 'transformer' to get
        estimators only of these specific types, or a list of these to
        get the estimators that fit at least one of the types.

    include_dont_test : boolean, default=False
        Whether to include "special" label estimator or test processors.

    Returns
    -------
    estimators : list of tuples
        List of (name, class), where ``name`` is the class name as string
        and ``class`` is the actuall type of the class.
    

## all_estimators#assign:path {lead}
get parent folder

## all_estimators#assign:estimators~2 {lead}
get rid of abstract base classes

## all_estimators#if:not include_meta_estimators {lead}
possibly get rid of meta estimators

## all_estimators#if:type_filter is not None/if:not isinstance(type_filter, list)/else/assign:type_filter/arg:type_filter {trail}
copy

## all_estimators#return {lead}
drop duplicates, sort for reproducibility
itemgetter is used to ensure the sort does not extend to the 2nd item of
the tuple

## set_random_state {doc}
Set random state of an estimator if it has the `random_state` param.

    Parameters
    ----------
    estimator : object
        The estimator
    random_state : int, RandomState instance or None, optional, default=0
        Pseudo random number generator state.  If int, random_state is the seed
        used by the random number generator; If RandomState instance,
        random_state is the random number generator; If None, the random number
        generator is the RandomState instance used by `np.random`.
    

## if_matplotlib {doc}
Test decorator that skips test if matplotlib not installed.

    Parameters
    ----------
    func
    

## if_matplotlib.run_test#try/import:matplotlib.pyplot {lead}
this fails if no $DISPLAY specified

## if_safe_multiprocessing_with_blas {lead}
 Decorator for tests involving both BLAS calls and multiprocessing.

 Under POSIX (e.g. Linux or OSX), using multiprocessing in conjunction
 with some implementation of BLAS (or other libraries that manage an
 internal posix thread pool) can cause a crash or a freeze of the Python
 process.

 In practice all known packaged distributions (from Linux distros or
 Anaconda) of BLAS under Linux seems to be safe. So we this problem seems
 to only impact OSX users.

 This wrapper makes it possible to skip tests that can possibly cause
 this crash under OS X with.

 Under Python 3.4+ it is possible to use the `forkserver` start method
 for multiprocessing to avoid this issue. However it can cause pickling
 errors on interactively defined functions. It therefore not enabled by
 default.

## clean_warning_registry {doc}
Clean Python warning registry for easier testing of warning messages.

    We may not need to do this any more when getting rid of Python 2, not
    entirely sure. See https://bugs.python.org/issue4180 and
    https://bugs.python.org/issue21724 for more details.

    

## _delete_folder {doc}
Utility function to cleanup a temporary folder if still existing.

    Copy from joblib.pool (for independence).
    

## _delete_folder#try/if:os.path.exists(folder_path)/call:shutil.rmtree {lead}
This can fail under windows,
 but will succeed when called by atexit

## TempMemmap {doc}

    Parameters
    ----------
    data
    mmap_mode
    

## create_memmap_backed_data {doc}

    Parameters
    ----------
    data
    mmap_mode
    return_folder
    

## _get_args {lead}
Utils to test docstrings

## _get_args {doc}
Helper to get function arguments

## _get_args#try/except:ValueError/return {lead}
Error on builtin C function

## _get_func_name {doc}
Get function full name

    Parameters
    ----------
    func : callable
        The function object.
    class_name : string, optional (default: None)
       If ``func`` is a class method and the class name is known specify
       class_name for the error message.

    Returns
    -------
    name : str
        The function name.
    

## check_docstring_parameters {doc}
Helper to check docstring

    Parameters
    ----------
    func : callable
        The function object to test.
    doc : str, optional (default: None)
        Docstring if it is passed manually to the test.
    ignore : None | list
        Parameters to ignore.
    class_name : string, optional (default: None)
       If ``func`` is a class method and the class name is known specify
       class_name for the error message.

    Returns
    -------
    incorrect : list
        A list of string describing the incorrect results.
    

## check_docstring_parameters#if:inspect.isdatadescriptor(func) {lead}
Don't check docstring for property-functions

## check_docstring_parameters#if:func_name.split('.')[-1] in ('setup_module', 'teardown_module') {lead}
Don't check docstring for setup / teardown pytest functions

## check_docstring_parameters#if:func_name.split('.')[2] == 'estimator_checks' {lead}
Dont check estimator_checks module

## check_docstring_parameters#if:len(args) > 0 and args[0] == 'self' {lead}
drop self
