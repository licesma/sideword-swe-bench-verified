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

## assert_warns_message#with:warnings.catch_warnings(record=True) {lead}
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
    

## assert_no_warnings#with:warnings.catch_warnings(record=True) {lead}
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

## all_estimators {doc}
Get a list of all estimators from sklearn.

    This function crawls the module and gets all classes that inherit
    from BaseEstimator. Classes that are defined in test-modules are not
    included.
    By default meta_estimators such as GridSearchCV are also not included.

    Parameters
    ----------
    include_meta_estimators : boolean, default=False
        Deprecated, ignored.

        .. deprecated:: 0.21
           ``include_meta_estimators`` has been deprecated and has no effect in
           0.21 and will be removed in 0.23.

    include_other : boolean, default=False
        Deprecated, ignored.

        .. deprecated:: 0.21
           ``include_other`` has been deprecated and has not effect in 0.21 and
           will be removed in 0.23.

    type_filter : string, list of string,  or None, default=None
        Which kind of estimators should be returned. If None, no filter is
        applied and all estimators are returned.  Possible values are
        'classifier', 'regressor', 'cluster' and 'transformer' to get
        estimators only of these specific types, or a list of these to
        get the estimators that fit at least one of the types.

    include_dont_test : boolean, default=False
        Deprecated, ignored.

        .. deprecated:: 0.21
           ``include_dont_test`` has been deprecated and has no effect in 0.21
           and will be removed in 0.23.

    Returns
    -------
    estimators : list of tuples
        List of (name, class), where ``name`` is the class name as string
        and ``class`` is the actuall type of the class.
    

## all_estimators#assign:path {lead}
get parent folder

## all_estimators#for:importer, modname, ispkg in pkgutil.walk_packages( path=path, prefix='sklearn.', onerror=lambda x: None)/with:ignore_warnings(category=DeprecationWarning) {lead}
Ignore deprecation warnings triggered at import time.

## all_estimators#assign:estimators~2 {lead}
get rid of abstract base classes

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

    When changing warning filters this function is not necessary with
    Python3.5+, as __warningregistry__ will be re-set internally.
    See https://bugs.python.org/issue4180 and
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

## check_docstring_parameters#assign:param_signature {lead}
Get the arguments from the function signature

## check_docstring_parameters#if:len(param_signature) > 0 and param_signature[0] == 'self' {lead}
drop self

## check_docstring_parameters#if:doc is None {lead}
Analyze function's docstring

## check_docstring_parameters#for:name, type_definition, param_doc in doc['Parameters']/if:not type_definition.strip() {lead}
Type hints are empty only if parameter name ended with :

## check_docstring_parameters#for:name, type_definition, param_doc in doc['Parameters']/if:'*' not in name {lead}
Create a list of parameters to compare with the parameters gotten
from the func signature

## check_docstring_parameters#if:len(incorrect) > 0 {lead}
If one of the docstring's parameters had an error then return that
incorrect message

## check_docstring_parameters#assign:param_docs~2 {lead}
Remove the parameters that should be ignored from list

## check_docstring_parameters#assign:message~1 {lead}
The following is derived from pytest, Copyright (c) 2004-2017 Holger
Krekel and others, Licensed under MIT License. See
https://github.com/pytest-dev/pytest

## check_docstring_parameters#if:len(message) == 0 {lead}
If there wasn't any difference in the parameters themselves between
docstring and signature including having the same length then return
empty list

## check_docstring_parameters#assign:incorrect~2 {lead}
Prepend function name

## assert_run_python_script {doc}
Utility to check assertions in an independent Python subprocess.

    The script provided in the source code should return 0 and not print
    anything on stderr or stdout.

    This is a port from cloudpickle https://github.com/cloudpipe/cloudpickle

    Parameters
    ----------
    source_code : str
        The Python source code to execute.
    timeout : int
        Time in seconds before timeout.
    

## assert_run_python_script#try/assign:coverage_rc {lead}
If coverage is running, pass the config file to the subprocess
