---
style: plain
---

## <module> {doc}

This is our testing framework.

Goals:

* it should be compatible with py.test and operate very similarly
  (or identically)
* doesn't require any external dependencies
* preferably all the functionality should be in this file only
* no magic, just import the test file and execute the test functions, that's it
* portable



## <module>#import:doctest~1 {trail}
avoid clashing with our doctest() function

## SPLIT_DENSITY {lead}
emperically generated list of the proportion of time spent running
an even split of tests.  This should periodically be regenerated.
A list of [.6, .1, .3] would mean that if the tests are evenly split
into '1/3', '2/3', '3/3', the first split would take 60% of the time,
the second 10% and the third 30%.  These lists are normalized to sum
to 1, so [60, 10, 30] has the same behavior as [6, 1, 3] or [.6, .1, .3].

This list can be generated with the code:
    from time import time
    import sympy

    delays, num_splits = [], 30
    for i in range(1, num_splits + 1):
        tic = time()
        sympy.test(split='{}/{}'.format(i, num_splits), time_balance=False) # Add slow=True for slow tests
        delays.append(time() - tic)
    tot = sum(delays)
    print([round(x / tot, 4) for x in delays])

## future_flags {lead}
add more flags ??

## _indent {doc}

    Add the given number of space characters to the beginning of
    every non-blank line in ``s``, and return the result.
    If the string ``s`` is Unicode, it is encoded using the stdout
    encoding and the ``backslashreplace`` error handler.
    

## _indent#if:not PY3 {lead}
After a 2to3 run the below code is bogus, so wrap it with a version check

## _indent#return {lead}
This regexp matches the start of non-blank lines:

## _report_failure {lead}
override reporter to maintain windows and python3

## _report_failure {doc}

    Report that the given example failed.
    

## convert_to_native_paths {doc}

    Converts a list of '/' separated paths into a list of
    native (os.sep separated) paths and converts to lowercase
    if the system is case insensitive.
    

## convert_to_native_paths#for:i, rv in enumerate(lst)/if:sys.platform == "win32" {lead}
on windows the slash after the colon is dropped

## get_sympy_dir {doc}

    Returns the root sympy directory and set the global value
    indicating whether the system is case sensitive or not.
    

## setup_pprint#assign:use_unicode_prev {lead}
force pprint to be in ascii mode in doctests

## setup_pprint#call:init_printing {lead}
hook our nice, hash-stable strprinter

## setup_pprint#assign:interactive_printing.NO_GLOBAL {lead}
Prevent init_printing() in doctests from affecting other doctests

## run_in_subprocess_with_hash_randomization#assign:p {lead~1}
Note, we must return False everywhere, not None, as subprocess.call will
sometimes return None.

## run_in_subprocess_with_hash_randomization#assign:p {lead~2}
First check if the Python version supports hash randomization
If it doesn't have this support, it won't reconize the -R flag

## run_in_subprocess_with_hash_randomization#assign:commandstring {lead}
Now run the command

## run_in_subprocess_with_hash_randomization#try/finally/if:hash_seed is None {lead}
Put the environment variable back, so that it reads correctly for
the current Python process.

## run_all_tests#try/if:not test(*test_args, **test_kwargs) {lead}
Regular tests

## run_all_tests#try/if:not test(*test_args, **test_kwargs)/assign:tests_successful {lead}
some regular test fails, so set the tests_successful
flag to false and continue running the doctests

## run_all_tests#try/call:print~1 {lead}
Doctests

## run_all_tests#try/call:print~2 {lead}
Examples

## run_all_tests#try/import:all/item:run_examples {trail}
examples/all.py

## run_all_tests#try/if:sys.platform != "win32" and not PY3 and os.path.exists("bin/test") {lead}
Sage tests

## run_all_tests#try/if:sys.platform != "win32" and not PY3 and os.path.exists("bin/test")/assign:dev_null {lead}
run Sage tests; Sage currently doesn't support Windows or Python 3
Only run Sage tests if 'bin/test' is present (it is missing from
our release because everything in the 'bin' directory gets
installed).

## run_all_tests#try/if:tests_successful/else/call:sys.exit {lead}
Return nonzero exit code

## test#assign:print_counter {lead}
count up from 0, do not print 0

## test#if:subprocess/for:i in range(rerun, -1, -1) {lead}
loop backwards so last i is 0

## test#if:subprocess/for:i in range(rerun, -1, -1)/if:not val or i == 0 {lead}
exit on the first failure or if done

## test#for:i in range(rerun, -1, -1) {lead}
rerun even if hash randomization is not supported

## _test {doc}

    Internal function that actually runs the tests.

    All keyword arguments from ``test()`` are passed to this function except for
    ``subprocess``.

    Returns 0 if tests passed and 1 if they failed.  See the docstring of
    ``test()`` for more information.
    

## _test#if:isinstance(kw, string_types) {lead}
ensure that kw is a tuple

## _test#if:ON_TRAVIS and timeout is False/assign:timeout {lead}
Travis times out if no activity is seen for 10 minutes.

## _test#if:ON_TRAVIS/call:blacklist.extend {lead}
pyglet does not work on Travis

## _test#import:warnings {lead}
Show deprecation warnings

## doctest#assign:print_counter {lead}
count up from 0, do not print 0

## doctest#if:subprocess/for:i in range(rerun, -1, -1) {lead}
loop backwards so last i is 0

## doctest#if:subprocess/for:i in range(rerun, -1, -1)/if:not val or i == 0 {lead}
exit on the first failure or if done

## doctest#for:i in range(rerun, -1, -1) {lead}
rerun even if hash randomization is not supported

## _get_doctest_blacklist {doc}
Get the default blacklist for the doctests

## _get_doctest_blacklist#call:blacklist.extend~1/arg:[ "doc/src/modules/plotting.rst", "doc/src/modules/physics/mechanics/autolev_parser.rst", "sympy/physics/gaussopt.py", "sympy/galgebra.py", "sympy/this.py", "sympy/matrices/densearith.py", "sympy/matrices/densesolve.py", "sympy/matrices/densetools.py", "sympy/physics/unitsystems.py", "sympy/parsing/autolev/_antlr/autolevlexer.py", "sympy/parsing/autolev/_antlr/autolevparser.py", "sympy/parsing/autolev/_antlr/autolevlistener.py", "sympy/parsing/latex/_antlr/latexlexer.py", "sympy/parsing/latex/_antlr/latexparser.py", "sympy/integrals/rubi/rubi.py" ]/item:"doc/src/modules/plotting.rst" {trail}
generates live plots

## _get_doctest_blacklist#call:blacklist.extend~1/arg:[ "doc/src/modules/plotting.rst", "doc/src/modules/physics/mechanics/autolev_parser.rst", "sympy/physics/gaussopt.py", "sympy/galgebra.py", "sympy/this.py", "sympy/matrices/densearith.py", "sympy/matrices/densesolve.py", "sympy/matrices/densetools.py", "sympy/physics/unitsystems.py", "sympy/parsing/autolev/_antlr/autolevlexer.py", "sympy/parsing/autolev/_antlr/autolevparser.py", "sympy/parsing/autolev/_antlr/autolevlistener.py", "sympy/parsing/latex/_antlr/latexlexer.py", "sympy/parsing/latex/_antlr/latexparser.py", "sympy/integrals/rubi/rubi.py" ]/item:"sympy/physics/gaussopt.py" {trail}
raises deprecation warning

## _get_doctest_blacklist#call:blacklist.extend~1/arg:[ "doc/src/modules/plotting.rst", "doc/src/modules/physics/mechanics/autolev_parser.rst", "sympy/physics/gaussopt.py", "sympy/galgebra.py", "sympy/this.py", "sympy/matrices/densearith.py", "sympy/matrices/densesolve.py", "sympy/matrices/densetools.py", "sympy/physics/unitsystems.py", "sympy/parsing/autolev/_antlr/autolevlexer.py", "sympy/parsing/autolev/_antlr/autolevparser.py", "sympy/parsing/autolev/_antlr/autolevlistener.py", "sympy/parsing/latex/_antlr/latexlexer.py", "sympy/parsing/latex/_antlr/latexparser.py", "sympy/integrals/rubi/rubi.py" ]/item:"sympy/galgebra.py" {trail}
raises ImportError

## _get_doctest_blacklist#call:blacklist.extend~1/arg:[ "doc/src/modules/plotting.rst", "doc/src/modules/physics/mechanics/autolev_parser.rst", "sympy/physics/gaussopt.py", "sympy/galgebra.py", "sympy/this.py", "sympy/matrices/densearith.py", "sympy/matrices/densesolve.py", "sympy/matrices/densetools.py", "sympy/physics/unitsystems.py", "sympy/parsing/autolev/_antlr/autolevlexer.py", "sympy/parsing/autolev/_antlr/autolevparser.py", "sympy/parsing/autolev/_antlr/autolevlistener.py", "sympy/parsing/latex/_antlr/latexlexer.py", "sympy/parsing/latex/_antlr/latexparser.py", "sympy/integrals/rubi/rubi.py" ]/item:"sympy/this.py" {trail}
Prints text to the terminal

## _get_doctest_blacklist#call:blacklist.extend~1/arg:[ "doc/src/modules/plotting.rst", "doc/src/modules/physics/mechanics/autolev_parser.rst", "sympy/physics/gaussopt.py", "sympy/galgebra.py", "sympy/this.py", "sympy/matrices/densearith.py", "sympy/matrices/densesolve.py", "sympy/matrices/densetools.py", "sympy/physics/unitsystems.py", "sympy/parsing/autolev/_antlr/autolevlexer.py", "sympy/parsing/autolev/_antlr/autolevparser.py", "sympy/parsing/autolev/_antlr/autolevlistener.py", "sympy/parsing/latex/_antlr/latexlexer.py", "sympy/parsing/latex/_antlr/latexparser.py", "sympy/integrals/rubi/rubi.py" ]/item:"sympy/matrices/densearith.py" {trail}
raises deprecation warning

## _get_doctest_blacklist#call:blacklist.extend~1/arg:[ "doc/src/modules/plotting.rst", "doc/src/modules/physics/mechanics/autolev_parser.rst", "sympy/physics/gaussopt.py", "sympy/galgebra.py", "sympy/this.py", "sympy/matrices/densearith.py", "sympy/matrices/densesolve.py", "sympy/matrices/densetools.py", "sympy/physics/unitsystems.py", "sympy/parsing/autolev/_antlr/autolevlexer.py", "sympy/parsing/autolev/_antlr/autolevparser.py", "sympy/parsing/autolev/_antlr/autolevlistener.py", "sympy/parsing/latex/_antlr/latexlexer.py", "sympy/parsing/latex/_antlr/latexparser.py", "sympy/integrals/rubi/rubi.py" ]/item:"sympy/matrices/densesolve.py" {trail}
raises deprecation warning

## _get_doctest_blacklist#call:blacklist.extend~1/arg:[ "doc/src/modules/plotting.rst", "doc/src/modules/physics/mechanics/autolev_parser.rst", "sympy/physics/gaussopt.py", "sympy/galgebra.py", "sympy/this.py", "sympy/matrices/densearith.py", "sympy/matrices/densesolve.py", "sympy/matrices/densetools.py", "sympy/physics/unitsystems.py", "sympy/parsing/autolev/_antlr/autolevlexer.py", "sympy/parsing/autolev/_antlr/autolevparser.py", "sympy/parsing/autolev/_antlr/autolevlistener.py", "sympy/parsing/latex/_antlr/latexlexer.py", "sympy/parsing/latex/_antlr/latexparser.py", "sympy/integrals/rubi/rubi.py" ]/item:"sympy/matrices/densetools.py" {trail}
raises deprecation warning

## _get_doctest_blacklist#call:blacklist.extend~1/arg:[ "doc/src/modules/plotting.rst", "doc/src/modules/physics/mechanics/autolev_parser.rst", "sympy/physics/gaussopt.py", "sympy/galgebra.py", "sympy/this.py", "sympy/matrices/densearith.py", "sympy/matrices/densesolve.py", "sympy/matrices/densetools.py", "sympy/physics/unitsystems.py", "sympy/parsing/autolev/_antlr/autolevlexer.py", "sympy/parsing/autolev/_antlr/autolevparser.py", "sympy/parsing/autolev/_antlr/autolevlistener.py", "sympy/parsing/latex/_antlr/latexlexer.py", "sympy/parsing/latex/_antlr/latexparser.py", "sympy/integrals/rubi/rubi.py" ]/item:"sympy/physics/unitsystems.py" {trail}
raises deprecation warning

## _get_doctest_blacklist#call:blacklist.extend~1/arg:[ "doc/src/modules/plotting.rst", "doc/src/modules/physics/mechanics/autolev_parser.rst", "sympy/physics/gaussopt.py", "sympy/galgebra.py", "sympy/this.py", "sympy/matrices/densearith.py", "sympy/matrices/densesolve.py", "sympy/matrices/densetools.py", "sympy/physics/unitsystems.py", "sympy/parsing/autolev/_antlr/autolevlexer.py", "sympy/parsing/autolev/_antlr/autolevparser.py", "sympy/parsing/autolev/_antlr/autolevlistener.py", "sympy/parsing/latex/_antlr/latexlexer.py", "sympy/parsing/latex/_antlr/latexparser.py", "sympy/integrals/rubi/rubi.py" ]/item:"sympy/parsing/autolev/_antlr/autolevlexer.py" {trail}
generated code

## _get_doctest_blacklist#call:blacklist.extend~1/arg:[ "doc/src/modules/plotting.rst", "doc/src/modules/physics/mechanics/autolev_parser.rst", "sympy/physics/gaussopt.py", "sympy/galgebra.py", "sympy/this.py", "sympy/matrices/densearith.py", "sympy/matrices/densesolve.py", "sympy/matrices/densetools.py", "sympy/physics/unitsystems.py", "sympy/parsing/autolev/_antlr/autolevlexer.py", "sympy/parsing/autolev/_antlr/autolevparser.py", "sympy/parsing/autolev/_antlr/autolevlistener.py", "sympy/parsing/latex/_antlr/latexlexer.py", "sympy/parsing/latex/_antlr/latexparser.py", "sympy/integrals/rubi/rubi.py" ]/item:"sympy/parsing/autolev/_antlr/autolevparser.py" {trail}
generated code

## _get_doctest_blacklist#call:blacklist.extend~1/arg:[ "doc/src/modules/plotting.rst", "doc/src/modules/physics/mechanics/autolev_parser.rst", "sympy/physics/gaussopt.py", "sympy/galgebra.py", "sympy/this.py", "sympy/matrices/densearith.py", "sympy/matrices/densesolve.py", "sympy/matrices/densetools.py", "sympy/physics/unitsystems.py", "sympy/parsing/autolev/_antlr/autolevlexer.py", "sympy/parsing/autolev/_antlr/autolevparser.py", "sympy/parsing/autolev/_antlr/autolevlistener.py", "sympy/parsing/latex/_antlr/latexlexer.py", "sympy/parsing/latex/_antlr/latexparser.py", "sympy/integrals/rubi/rubi.py" ]/item:"sympy/parsing/autolev/_antlr/autolevlistener.py" {trail}
generated code

## _get_doctest_blacklist#call:blacklist.extend~1/arg:[ "doc/src/modules/plotting.rst", "doc/src/modules/physics/mechanics/autolev_parser.rst", "sympy/physics/gaussopt.py", "sympy/galgebra.py", "sympy/this.py", "sympy/matrices/densearith.py", "sympy/matrices/densesolve.py", "sympy/matrices/densetools.py", "sympy/physics/unitsystems.py", "sympy/parsing/autolev/_antlr/autolevlexer.py", "sympy/parsing/autolev/_antlr/autolevparser.py", "sympy/parsing/autolev/_antlr/autolevlistener.py", "sympy/parsing/latex/_antlr/latexlexer.py", "sympy/parsing/latex/_antlr/latexparser.py", "sympy/integrals/rubi/rubi.py" ]/item:"sympy/parsing/latex/_antlr/latexlexer.py" {trail}
generated code

## _get_doctest_blacklist#call:blacklist.extend~1/arg:[ "doc/src/modules/plotting.rst", "doc/src/modules/physics/mechanics/autolev_parser.rst", "sympy/physics/gaussopt.py", "sympy/galgebra.py", "sympy/this.py", "sympy/matrices/densearith.py", "sympy/matrices/densesolve.py", "sympy/matrices/densetools.py", "sympy/physics/unitsystems.py", "sympy/parsing/autolev/_antlr/autolevlexer.py", "sympy/parsing/autolev/_antlr/autolevparser.py", "sympy/parsing/autolev/_antlr/autolevlistener.py", "sympy/parsing/latex/_antlr/latexlexer.py", "sympy/parsing/latex/_antlr/latexparser.py", "sympy/integrals/rubi/rubi.py" ]/item:"sympy/parsing/latex/_antlr/latexparser.py" {trail}
generated code

## _get_doctest_blacklist#assign:num {lead}
autolev parser tests

## _get_doctest_blacklist#if:import_module('numpy') is None/else/if:import_module('matplotlib') is None/else/import:matplotlib {lead}
Use a non-windowed backend, so that the tests work on Travis

## _get_doctest_blacklist#call:blacklist.extend~3 {lead}
disabled because of doctest failures in asmeurer's bot

## _get_doctest_blacklist#call:blacklist.extend~4 {lead}
blacklist these modules until issue 4840 is resolved

## _doctest {doc}

    Internal function that actually runs the doctests.

    All keyword arguments from ``doctest()`` are passed to this function
    except for ``subprocess``.

    Returns 0 if tests passed and 1 if they failed.  See the docstrings of
    ``doctest()`` and ``test()`` for more information.
    

## _doctest#if:import_module('matplotlib') is not None {lead}
Use a non-windowed backend, so that the tests work on Travis

## _doctest#import:sympy.external {lead}
Disable warnings for external modules

## _doctest#import:sympy.plotting.plot {lead}
Disable showing up of plots

## _doctest#import:warnings {lead}
Show deprecation warnings

## _doctest#if:len(paths) == 0~1/else/assign:paths {lead}
take only what was requested...but not blacklisted items
and allow for partial match anywhere or fnmatch of name

## _doctest#if:t._testfiles {lead}
run the tests and record the result for this *py portion of the tests

## _doctest#assign:test_files~2 {lead}
N.B.
--------------------------------------------------------------------
Here we test *.rst files at or below doc/src. Code from these must
be self supporting in terms of imports since there is no importing
of necessary modules by doctest.testfile. If you try to pass *.py
files through this they might fail because they will lack the needed
imports and smarter parsing that can be done with source code.


## _doctest#if:len(paths) == 0~2/else/assign:matched {lead}
Take only what was requested as long as it's not on the blacklist.
Paths were already made native in *py tests so don't repeat here.
There's no chance of having a *py file slip through since we
only have *rst files in test_files.

## _doctest#for:rst_file in matched/try/finally/assign:sys.displayhook {lead}
make sure we return to the original displayhook in case some
doctest has changed that

## _doctest#for:rst_file in matched/try/finally/import:sympy.interactive.printing {lead}
The NO_GLOBAL flag overrides the no_global flag to init_printing
if True

## _doctest#for:rst_file in matched/if:tested/assign:file_id {lead}
use as the id, everything past the first 'sympy'

## _doctest#for:rst_file in matched/if:tested/call:print~1/arg:file_id {post}
get at least the name out so it is know who is being tested

## _doctest#for:rst_file in matched/if:tested/assign:wid {trail}
update width

## _doctest#if:not first_report and failed {lead}
the doctests for *py will have printed this message already if there was
a failure, so now only print it if there was intervening reporting by
testing the *rst as evidenced by first_report no longer being True.

## split_list#assign:tot {lead}
normalize density

## split_list.density_inv {doc}
Interpolate the inverse to the cumulative
        distribution function given by density

## split_list.density_inv#assign:cumm {lead}
find the first time the cumulative sum surpasses x
and linearly interpolate

## sympytestfile {doc}

    Test examples in the given file.  Return (#failures, #tests).

    Optional keyword arg ``module_relative`` specifies how filenames
    should be interpreted:

    - If ``module_relative`` is True (the default), then ``filename``
      specifies a module-relative path.  By default, this path is
      relative to the calling module's directory; but if the
      ``package`` argument is specified, then it is relative to that
      package.  To ensure os-independence, ``filename`` should use
      "/" characters to separate path segments, and should not
      be an absolute path (i.e., it may not begin with "/").

    - If ``module_relative`` is False, then ``filename`` specifies an
      os-specific path.  The path may be absolute or relative (to
      the current working directory).

    Optional keyword arg ``name`` gives the name of the test; by default
    use the file's basename.

    Optional keyword argument ``package`` is a Python package or the
    name of a Python package whose directory should be used as the
    base directory for a module relative filename.  If no package is
    specified, then the calling module's directory is used as the base
    directory for module relative filenames.  It is an error to
    specify ``package`` if ``module_relative`` is False.

    Optional keyword arg ``globs`` gives a dict to be used as the globals
    when executing examples; by default, use {}.  A copy of this dict
    is actually used for each docstring, so that each docstring's
    examples start with a clean slate.

    Optional keyword arg ``extraglobs`` gives a dictionary that should be
    merged into the globals that are used to execute examples.  By
    default, no extra globals are used.

    Optional keyword arg ``verbose`` prints lots of stuff if true, prints
    only failures if false; by default, it's true iff "-v" is in sys.argv.

    Optional keyword arg ``report`` prints a summary at the end when true,
    else prints nothing at the end.  In verbose mode, the summary is
    detailed, else very brief (in fact, empty if all tests passed).

    Optional keyword arg ``optionflags`` or's together module constants,
    and defaults to 0.  Possible values (see the docs for details):

    - DONT_ACCEPT_TRUE_FOR_1
    - DONT_ACCEPT_BLANKLINE
    - NORMALIZE_WHITESPACE
    - ELLIPSIS
    - SKIP
    - IGNORE_EXCEPTION_DETAIL
    - REPORT_UDIFF
    - REPORT_CDIFF
    - REPORT_NDIFF
    - REPORT_ONLY_FIRST_FAILURE

    Optional keyword arg ``raise_on_error`` raises an exception on the
    first unexpected exception or failure. This allows failures to be
    post-mortem debugged.

    Optional keyword arg ``parser`` specifies a DocTestParser (or
    subclass) that should be used to extract tests from the files.

    Optional keyword arg ``encoding`` specifies an encoding that should
    be used to convert the file to unicode.

    Advanced tomfoolery:  testmod runs methods of a local instance of
    class doctest.Tester, then merges the results into (or creates)
    global Tester instance doctest.master.  Methods of doctest.master
    can be called directly too, if you want to do something unusual.
    Passing report=0 to testmod is especially useful then, to delay
    displaying a summary.  Invoke doctest.master.summarize(verbose)
    when you're done fiddling.
    

## sympytestfile#if:not PY3 {lead}
Relativize the path

## sympytestfile#if:name is None {lead}
If no name was given, then use the file's name.

## sympytestfile#if:globs is None {lead}
Assemble the globals.

## sympytestfile#assign:test {lead}
Read the file, convert it to a test, and run it.

## SymPyTests.__init__#if:fast_threshold {lead}
Defaults in seconds, from human / UX design limits
http://www.nngroup.com/articles/response-times-3-important-limits/

These defaults are *NOT* set in stone as we are measuring different
things, so others feel free to come up with a better yardstick :)

## SymPyTests.test {doc}

        Runs the tests returning True if all tests pass, otherwise False.

        If sort=False run tests in random order.
        

## SymPyTests.test_file#try/if:not disabled/assign:funcs~1 {lead}
we need to filter only those functions that begin with 'test_'
We have to be careful about decorated functions. As long as
the decorator uses functools.wraps, we can detect it.

## SymPyTests.test_file#try/if:not disabled/for:f in gl/if:f.startswith("test_") and (inspect.isfunction(gl[f]) or inspect.ismethod(gl[f]))/while:hasattr(func, '__wrapped__') {lead}
Handle multiple decorators

## SymPyTests.test_file#try/if:not disabled/call:funcs.sort {lead}
Sorting of XFAILed functions isn't fixed yet :-(

## SymPyTests.test_file#try/if:not disabled/while:i < len(funcs)/if:inspect.isgeneratorfunction(funcs[i])/assign:f {lead}
some tests can be generators, that return the actual
test functions. We unpack it below:

## SymPyTests.test_file#try/if:not disabled/assign:funcs~2 {lead}
drop functions that are not selected with the keyword expression:

## SymPyTests.test_file#for:f in funcs/try/except:Exception/if:timeout/call:signal.alarm/arg:0 {trail}
Disable the alarm. It could not be handled before.

## SymPyTests._timeout#call:signal.alarm~1/arg:timeout {trail}
Set an alarm with a given timeout

## SymPyTests._timeout#call:signal.alarm~2/arg:0 {trail}
Disable the alarm

## SymPyTests.matches {doc}

        Does the keyword expression self._kw match "x"? Returns True/False.

        Always returns True if self._kw is "".
        

## SymPyTests.get_test_files {doc}

        Returns the list of test_*.py (default) files at or below directory
        ``dir`` relative to the sympy home directory.
        

## SymPyDocTests.test {doc}

        Runs the tests and returns True if all tests pass, otherwise False.
        

## SymPyDocTests.test_file#if:rel_name.startswith("examples")/call:sys.path.insert {lead}
Examples files do not have __init__.py files,
So we have to temporarily extend sys.path to import them

## SymPyDocTests.test_file#if:rel_name.startswith("examples")/assign:module {trail}
remove ".py"

## SymPyDocTests.test_file#call:tests.sort {lead}
By default tests are sorted by alphabetical order by function name.
We sort by line number so one can edit the file sequentially from
bottom to top. However, if there are decorated functions, their line
numbers will be too large and for now one must just search for these
by text and function name.

## SymPyDocTests.test_file#for:test in tests/if:'_doctest_depends_on' in test.globs {lead}
check if there are external dependencies which need to be met

## SymPyDocTests.test_file#for:test in tests/if:not self._normal {lead}
If the testing is normal, the doctests get importing magic to
provide the global namespace. If not normal (the default) then
then must run on their own; all imports must be explicit within
a function's docstring. Once imported that import will be
available to the rest of the tests in a given function's
docstring (unless clear_globs=True below).

## SymPyDocTests.test_file#for:test in tests/if:not self._normal/assign:test.globs {post}
if this is uncommented then all the test would get is what
comes by default with a "from sympy import *"
exec('from sympy import *') in test.globs

## SymPyDocTests.get_test_files {doc}

        Returns the list of \*.py files (default) from which docstrings
        will be tested which are at or below directory ``dir``. By default,
        only those that have an __init__.py in their parent directory
        and do not start with ``test_`` will be included.
        

## SymPyDocTests.get_test_files.importable {doc}

            Checks if given pathname x is an importable module by checking for
            __init__.py file.

            Returns True/False.

            Currently we only test if the __init__.py file exists in the
            directory with the file "x" (in theory we should also test all the
            parent dirs).
            

## SymPyDocTests.get_test_files#if:init_only/assign:g {lead}
skip files that are not importable (i.e. missing __init__.py)

## SymPyDocTests._check_dependencies {doc}

        Checks if the dependencies for the test are installed.

        Raises ``DependencyError`` it at least one dependency is not installed.
        

## SymPyDocTests._check_dependencies#if:disable_viewers/for:viewer in disable_viewers/call:os.chmod {lead}
make the file executable

## SymPyDocTests._check_dependencies#if:'pyglet' in modules/import:pyglet {lead}
monkey-patch pyglet s.t. it does not open a window during
doctesting

## SymPyDocTestFinder {doc}

    A class used to extract the DocTests that are relevant to a given
    object, from its docstring and the docstrings of its contained
    objects.  Doctests can currently be extracted from the following
    object types: modules, functions, classes, methods, staticmethods,
    classmethods, and properties.

    Modified from doctest's version to look harder for code that
    appears comes from a different module. For example, the @vectorize
    decorator makes it look like functions come from multidimensional.py
    even though their code exists elsewhere.
    

## SymPyDocTestFinder._find {doc}

        Find tests for the given object and any contained objects, and
        add them to ``tests``.
        

## SymPyDocTestFinder._find#if:id(obj) in seen {lead}
If we've already processed this object, then ignore it.

## SymPyDocTestFinder._find#if:inspect.isclass(obj)~1 {lead}
Make sure we don't run doctests for classes outside of sympy, such
as in numpy or scipy.

## SymPyDocTestFinder._find#assign:test {lead}
Find a test for this object, and add it to the list of tests.

## SymPyDocTestFinder._find#if:inspect.ismodule(obj) {lead}
Look for tests in a module's contained objects.

## SymPyDocTestFinder._find#if:inspect.ismodule(obj)/for:rawname, val in obj.__dict__.items()/if:inspect.isfunction(val) or inspect.isclass(val) {lead}
Recurse to functions & classes.

## SymPyDocTestFinder._find#if:inspect.ismodule(obj)/for:rawname, val in obj.__dict__.items()/if:inspect.isfunction(val) or inspect.isclass(val)/if:val.__module__ != module.__name__ {lead}
Make sure we don't run doctests functions or classes
from different modules

## SymPyDocTestFinder._find#if:inspect.ismodule(obj)/for:valname, val in getattr(obj, '__test__', {}).items() {lead}
Look for tests in a module's __test__ dictionary.

## SymPyDocTestFinder._find#if:inspect.isclass(obj)~2 {lead}
Look for tests in a class's contained objects.

## SymPyDocTestFinder._find#if:inspect.isclass(obj)~2/for:valname, val in obj.__dict__.items()/if:isinstance(val, staticmethod) {lead}
Special handling for staticmethod/classmethod.

## SymPyDocTestFinder._find#if:inspect.isclass(obj)~2/for:valname, val in obj.__dict__.items()/if:(inspect.isfunction(unwrap(val)) or inspect.isclass(val) or isinstance(val, property)) and self._from_module(module, val) {lead}
Recurse to methods, properties, and nested classes.

## SymPyDocTestFinder._find#if:inspect.isclass(obj)~2/for:valname, val in obj.__dict__.items()/if:(inspect.isfunction(unwrap(val)) or inspect.isclass(val) or isinstance(val, property)) and self._from_module(module, val)/if:isinstance(val, property) {lead}
Make sure we don't run doctests functions or classes
from different modules

## SymPyDocTestFinder._get_test {doc}

        Return a DocTest for the given object, if it defines a docstring;
        otherwise, return None.
        

## SymPyDocTestFinder._get_test#if:isinstance(obj, string_types) {lead}
Extract the object's docstring.  If it doesn't have one,
then return None (no test for this object).

## SymPyDocTestFinder._get_test#if:isinstance(obj, string_types)/assign:docstring {lead}
obj is a string in the case for objects in the polys package.
Note that source_lines is a binary string (compiled polys
modules), which can't be handled by _find_lineno so determine
the line number here.

## SymPyDocTestFinder._get_test#if:isinstance(obj, string_types)/assign:lineno {lead}
NOTE: this is not the exact linenumber but its better than no
lineno ;)

## SymPyDocTestFinder._get_test#if:self._exclude_empty and not docstring {lead}
Don't bother if the docstring is empty.

## SymPyDocTestFinder._get_test#if:isinstance(obj, property) {lead}
check that properties have a docstring because _find_lineno
assumes it

## SymPyDocTestFinder._get_test#if:lineno is None~1 {lead}
Find the docstring's location in the file.

## SymPyDocTestFinder._get_test#if:lineno is None~1/if:hasattr(obj, 'func_closure') and obj.func_closure is not None {lead}
handling of properties is not implemented in _find_lineno so do
it here

## SymPyDocTestFinder._get_test#if:module is None {lead}
Return a DocTest for this object.

## SymPyDocTestRunner {doc}

    A class used to run DocTest test cases, and accumulate statistics.
    The ``run`` method is used to process a single DocTest case.  It
    returns a tuple ``(f, t)``, where ``t`` is the number of test cases
    tried, and ``f`` is the number of test cases that failed.

    Modified from the doctest version to not reset the sys.displayhook (see
    issue 5140).

    See the docstring of the original DocTestRunner for more information.
    

## SymPyDocTestRunner.run {doc}

        Run the examples in ``test``, and display the results using the
        writer function ``out``.

        The examples are run in the namespace ``test.globs``.  If
        ``clear_globs`` is true (the default), then this namespace will
        be cleared after the test runs, to help with garbage
        collection.  If you would like to examine the namespace after
        the test completes, then use ``clear_globs=False``.

        ``compileflags`` gives the set of flags that should be used by
        the Python compiler when running the examples.  If not
        specified, then it will default to the set of future-import
        flags that apply to ``globs``.

        The output of each example is checked using
        ``SymPyDocTestRunner.check_output``, and the results are
        formatted by the ``SymPyDocTestRunner.report_*`` methods.
        

## SymPyDocTestRunner.run#assign:save_set_trace {lead}
Patch pdb.set_trace to restore sys.stdout during interactive
debugging (so it's not still redirected to self._fakeout).
Note that the interactive output will go to *our*
save_stdout, even if that's not the real sys.stdout; this
allows us to write test cases for the set_trace behavior.

## SymPyDocTestRunner.save_linecache_getlines {lead}
Patch linecache.getlines, so we can see the example's source
when we're inside the debugger.

## <module>#assign:SymPyDocTestRunner._SymPyDocTestRunner__patched_linecache_getlines {lead}
We have to override the name mangled methods.

## SymPyOutputChecker {doc}

    Compared to the OutputChecker from the stdlib our OutputChecker class
    supports numerical comparison of floats occurring in the output of the
    doctest examples
    

## SymPyOutputChecker.__init__#param:self {post}
NOTE OutputChecker is an old-style class with no __init__ method,
so we can't call the base class version of __init__ here

## SymPyOutputChecker.__init__#assign:want_floats {lead}
floats in the 'want' string may contain ellipses

## SymPyOutputChecker.check_output {doc}

        Return True iff the actual output from an example (`got`)
        matches the expected output (`want`).  These strings are
        always considered to match if they are identical; but
        depending on what option flags the test runner is using,
        several non-exact match types are also possible.  See the
        documentation for `TestRunner` for more information about
        option flags.
        

## SymPyOutputChecker.check_output#if:got == want {lead}
Handle the common case first, for efficiency:
if they're string-identical, always return true.

## SymPyOutputChecker.check_output#assign:matches~1 {lead}
TODO parse integers as well ?
Parse floats and compare them. If some of the parsed floats contain
ellipses, skip the comparison.

## SymPyOutputChecker.check_output#assign:numbers_got {trail}
list of strs

## SymPyOutputChecker.check_output#assign:numbers_want {trail}
list of strs

## SymPyOutputChecker.check_output#if:not (optionflags & pdoctest.DONT_ACCEPT_BLANKLINE) {lead}
<BLANKLINE> can be used as a special sequence to signify a
blank line, unless the DONT_ACCEPT_BLANKLINE flag is used.

## SymPyOutputChecker.check_output#if:not (optionflags & pdoctest.DONT_ACCEPT_BLANKLINE)/assign:want {lead}
Replace <BLANKLINE> in want with a blank line.

## SymPyOutputChecker.check_output#if:not (optionflags & pdoctest.DONT_ACCEPT_BLANKLINE)/assign:got {lead}
If a line in got contains only spaces, then remove the
spaces.

## SymPyOutputChecker.check_output#if:optionflags & pdoctest.NORMALIZE_WHITESPACE {lead}
This flag causes doctest to ignore any differences in the
contents of whitespace strings.  Note that this can be used
in conjunction with the ELLIPSIS flag.

## SymPyOutputChecker.check_output#if:optionflags & pdoctest.ELLIPSIS {lead}
The ELLIPSIS flag says to let the sequence "..." in `want`
match any substring in `got`.

## SymPyOutputChecker.check_output#return {lead}
We didn't find any match; return false.

## Reporter {doc}

    Parent class for all reporters.
    

## PyTestReporter {doc}

    Py.test like reporter. Should produce output identical to py.test.
    

## PyTestReporter.slow_test_functions {lead}
TODO: Should these be protected?

## PyTestReporter._write_pos {lead}
this tracks the x-position of the cursor (useful for positioning
things on the screen), without the need for any readline library:

## PyTestReporter.terminal_width.findout_terminal_width#returns {post}
Windows support is based on:

 http://code.activestate.com/recipes/
 440694-determine-size-of-console-window-on-windows/

## PyTestReporter.terminal_width.findout_terminal_width#if:hasattr(sys.stdout, 'isatty') and not sys.stdout.isatty()/return {trail}
leave PIPEs alone

## PyTestReporter.terminal_width.findout_terminal_width#try/except:(OSError, IOError)/pass {post}
We support the following output formats from stty:

1) Linux   -> columns 80
2) OS X    -> 80 columns
3) Solaris -> columns = 80

## PyTestReporter.write {doc}

        Prints a text on the screen.

        It uses sys.stdout.write(), so no readline library is necessary.

        Parameters
        ==========

        color : choose from the colors below, "" means default color
        align : "left"/"right", "left" is a normal print, "right" is aligned on
                the right-hand side of the screen, filled with spaces if
                necessary
        width : the screen width

        

## PyTestReporter.write#if:align == "right"/if:self._write_pos + len(text) > width/call:self.write {lead}
we don't fit on the current line, create a new line

## PyTestReporter.write#if:not self._force_colors and hasattr(sys.stdout, 'isatty') and not sys.stdout.isatty()/assign:color {lead}
the stdout is not a terminal, this for example happens if the
output is piped to less, e.g. "bin/test | less". In this case,
the terminal control sequences would be printed verbatim, so
don't use any colors.

## PyTestReporter.write#if:not self._force_colors and hasattr(sys.stdout, 'isatty') and not sys.stdout.isatty()/elif:sys.platform == "win32"/assign:color {lead}
Windows consoles don't support ANSI escape sequences

## PyTestReporter.write#if:PY3 and IS_WINDOWS {lead}
Avoid UnicodeEncodeError when printing out test failures

## PyTestReporter.write_exception#assign:tb {lead}
remove the first item, as that is always runtests.py

## PyTestReporter.doctest_fail#assign:error_msg {lead}
the first line contains "******", remove it:
