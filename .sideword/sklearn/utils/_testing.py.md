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

## assert_no_warnings#with:warnings.catch_warnings(record=True)/if:hasattr(np, "FutureWarning")/assign:w {lead}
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
    category : tuple of warning class, default=Warning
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
    x : {array-like, sparse matrix}
        First array to compare.

    y : {array-like, sparse matrix}
        Second array to compare.

    rtol : float, default=1e-07
        relative tolerance; see numpy.allclose.

    atol : float, default=1e-9
        absolute tolerance; see numpy.allclose. Note that the default here is
        more tolerant than the default for numpy.testing.assert_allclose, where
        atol=0.

    err_msg : str, default=''
        Error message to raise.
    

## assert_allclose_dense_sparse#if:sp.sparse.issparse(x) and sp.sparse.issparse(y)/elif:not sp.sparse.issparse(x) and not sp.sparse.issparse(y)/call:assert_allclose {lead}
both dense

## set_random_state {doc}
Set random state of an estimator if it has the `random_state` param.

    Parameters
    ----------
    estimator : object
        The estimator.
    random_state : int, RandomState instance or None, default=0
        Pseudo random number generator state.
        Pass an int for reproducible results across multiple function calls.
        See :term:`Glossary <random_state>`.
    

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
    mmap_mode : str, default='r'
    

## _create_memmap_backed_array#assign:fp {lead}
https://numpy.org/doc/stable/reference/generated/numpy.memmap.html

## _create_memmap_backed_array#assign:fp[:] {trail}
write array to memmap array

## create_memmap_backed_data {doc}

    Parameters
    ----------
    data
    mmap_mode : str, default='r'
    return_folder :  bool, default=False
    aligned : bool, default=False
        If True, if input is a single numpy array and if the input array is aligned,
        the memory mapped array will also be aligned. This is a workaround for
        https://github.com/joblib/joblib/issues/563.
    

## create_memmap_backed_data#assign:has_prescott_openblas {lead}
OpenBLAS is known to segfault with unaligned data on the Prescott
architecture so force aligned=True on Prescott. For more details, see:
https://github.com/scipy/scipy/issues/14886

## create_memmap_backed_data#assign:has_prescott_openblas/arg:True for info in threadpool_info() if info["internal_api"] == "openblas" and info.get("architecture", "prescott").lower() == "prescott" {lead}
Prudently assume Prescott might be the architecture if it is unknown.

## _get_args {lead}
Utils to test docstrings

## _get_args {doc}
Helper to get function arguments.

## _get_args#try/except:ValueError/return {lead}
Error on builtin C function

## _get_func_name {doc}
Get function full name.

    Parameters
    ----------
    func : callable
        The function object.

    Returns
    -------
    name : str
        The function name.
    

## check_docstring_parameters {doc}
Helper to check docstring.

    Parameters
    ----------
    func : callable
        The function object to test.
    doc : str, default=None
        Docstring if it is passed manually to the test.
    ignore : list, default=None
        Parameters to ignore.

    Returns
    -------
    incorrect : list
        A list of string describing the incorrect results.
    

## check_docstring_parameters#if:inspect.isdatadescriptor(func) {lead}
Don't check docstring for property-functions

## check_docstring_parameters#if:func_name.split(".")[-1] in ("setup_module", "teardown_module") {lead}
Don't check docstring for setup / teardown pytest functions

## check_docstring_parameters#if:func_name.split(".")[2] == "estimator_checks" {lead}
Dont check estimator_checks module

## check_docstring_parameters#assign:param_signature {lead}
Get the arguments from the function signature

## check_docstring_parameters#if:len(param_signature) > 0 and param_signature[0] == "self" {lead}
drop self

## check_docstring_parameters#if:doc is None {lead}
Analyze function's docstring

## check_docstring_parameters#if:doc is None/with:warnings.catch_warnings(record=True)/try/except:UserWarning/if:"potentially wrong underline length" in str(exp)/assign:message {lead}
Catch warning raised as of numpydoc 1.2 when
the underline length for a section of a docstring
is not consistent.

## check_docstring_parameters#for:name, type_definition, param_doc in doc["Parameters"]/if:not type_definition.strip() {lead}
Type hints are empty only if parameter name ended with :

## check_docstring_parameters#for:name, type_definition, param_doc in doc["Parameters"]/if:"*" not in name {lead}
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
    timeout : int, default=60
        Time in seconds before timeout.
    

## assert_run_python_script#try/assign:coverage_rc {lead}
If coverage is running, pass the config file to the subprocess

## _convert_container {doc}
Convert a given container to a specific array-like with a dtype.

    Parameters
    ----------
    container : array-like
        The container to convert.
    constructor_name : {"list", "tuple", "array", "sparse", "dataframe", \
            "series", "index", "slice", "sparse_csr", "sparse_csc"}
        The type of the returned container.
    columns_name : index or array-like, default=None
        For pandas container supporting `columns_names`, it will affect
        specific names.
    dtype : dtype, default=None
        Force the dtype of the container. Does not apply to `"slice"`
        container.

    Returns
    -------
    converted_container
    

## raises {doc}
Context manager to ensure exceptions are raised within a code block.

    This is similar to and inspired from pytest.raises, but supports a few
    other cases.

    This is only intended to be used in estimator_checks.py where we don't
    want to use pytest. In the rest of the code base, just use pytest.raises
    instead.

    Parameters
    ----------
    excepted_exc_type : Exception or list of Exception
        The exception that should be raised by the block. If a list, the block
        should raise one of the exceptions.
    match : str or list of str, default=None
        A regex that the exception message should match. If a list, one of
        the entries must match. If None, match isn't enforced.
    may_pass : bool, default=False
        If True, the block is allowed to not raise an exception. Useful in
        cases where some estimators may support a feature but others must
        fail with an appropriate error message. By default, the context
        manager will raise an exception if the block does not raise an
        exception.
    err_msg : str, default=None
        If the context manager fails (e.g. the block fails to raise the
        proper exception, or fails to match), then an AssertionError is
        raised with this message. By default, an AssertionError is raised
        with a default error message (depends on the kind of failure). Use
        this to indicate how users should fix their estimators to pass the
        checks.

    Attributes
    ----------
    raised_and_matched : bool
        True if an exception was raised and a match was found, False otherwise.
    

## _Raises.__init__ {lead}
see raises() for parameters

## _Raises.__exit__#param:self {post}
see
https://docs.python.org/2.5/whatsnew/pep-343.html#SECTION000910000000000000000

## _Raises.__exit__#if:exc_type is None {trail}
No exception was raised in the block

## _Raises.__exit__#if:exc_type is None/if:self.may_pass/return {trail}
CM is happy

## _Raises.__exit__#if:not any( issubclass(exc_type, expected_type) for expected_type in self.expected_exc_types )/if:self.err_msg is not None/else/return {trail}
will re-raise the original exception

## MinimalClassifier {doc}
Minimal classifier implementation with inheriting from BaseEstimator.

    This estimator should be tested with:

    * `check_estimator` in `test_estimator_checks.py`;
    * within a `Pipeline` in `test_pipeline.py`;
    * within a `SearchCV` in `test_search.py`.
    

## MinimalRegressor {doc}
Minimal regressor implementation with inheriting from BaseEstimator.

    This estimator should be tested with:

    * `check_estimator` in `test_estimator_checks.py`;
    * within a `Pipeline` in `test_pipeline.py`;
    * within a `SearchCV` in `test_search.py`.
    

## MinimalTransformer {doc}
Minimal transformer implementation with inheriting from
    BaseEstimator.

    This estimator should be tested with:

    * `check_estimator` in `test_estimator_checks.py`;
    * within a `Pipeline` in `test_pipeline.py`;
    * within a `SearchCV` in `test_search.py`.
    
