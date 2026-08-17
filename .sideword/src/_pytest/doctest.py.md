---
style: plain
---

## <module> {doc}
Discover and run doctests in modules and test files.

## RUNNER_CLASS {lead}
Lazy definition of runner class

## CHECKER_CLASS {lead}
Lazy definition of output checker class

## _init_runner_class.PytestDoctestRunner {doc}
Runner to collect failures.

        Note that the out variable in this case is a list instead of a
        stdout-like object.
        

## _get_runner#global:RUNNER_CLASS {lead}
We need this in order to do a lazy import on doctest

## _get_runner#return {lead}
Type ignored because the continue_on_failure argument is only defined on
PytestDoctestRunner, which is lazily defined so can't be used as a type.

## DoctestItem.from_parent#return {lead}
incompatible signature due to imposed limits on subclass

## DoctestItem.from_parent {doc}
The public named constructor.

## DoctestItem.runtest#call:self.runner.run {lead}
Type ignored because we change the type of `out` from what
doctest expects.

## DoctestItem._disable_output_capturing_for_darwin {doc}
Disable output capturing. Otherwise, stdout is lost to doctest (#985).

## DoctestItem.repr_failure {lead}
TODO: Type ignored -- breaks Liskov Substitution.

## DoctestItem.repr_failure#for:failure in failures/assign:reprlocation {lead}
TODO: ReprFileLocation doesn't expect a None lineno.

## DoctestItem.repr_failure#for:failure in failures/if:lineno is not None/assert:test.lineno is not None {lead}
add line numbers to the left of the error message

## DoctestItem.repr_failure#for:failure in failures/if:lineno is not None/assign:lines~3 {lead}
trim docstring error lines to 10

## _get_continue_on_failure#if:continue_on_failure/if:config.getvalue("usepdb") {lead}
We need to turn off this if we use pdb since we should stop at
the first failure.

## DoctestTextfile.collect#assign:encoding {lead}
Inspired by doctest.testfile; ideally we would use it directly,
but it doesn't support passing a custom checker.

## _check_all_skipped {doc}
Raise pytest.skip() if all examples in the given DocTest have the SKIP
    option set.

## _is_mocked {doc}
Return if an object is possibly a mock object by checking the
    existence of a highly improbable attribute.

## _patch_unwrap_mock_aware {doc}
Context manager which replaces ``inspect.unwrap`` with a version
    that's aware of mock objects and doesn't recurse into them.

## DoctestModule.collect.MockAwareDocTestFinder {doc}
A hackish doctest finder that overrides stdlib internals to fix a stdlib bug.

            https://github.com/pytest-dev/pytest/issues/3456
            https://bugs.python.org/issue25532
            

## DoctestModule.collect.MockAwareDocTestFinder._find_lineno {doc}
Doctest code does not take into account `@property`, this
                is a hackish way to fix it. https://bugs.python.org/issue17446

                Wrapped Doctests will need to be unwrapped so the correct
                line number is returned. This will be reported upstream. #8796
                

## DoctestModule.collect.MockAwareDocTestFinder._find_lineno#if:hasattr(obj, "__wrapped__")/assign:obj {lead}
Get the main obj in case of it being wrapped

## DoctestModule.collect.MockAwareDocTestFinder._find_lineno#return {lead}
Type ignored because this is a private function.

## DoctestModule.collect.MockAwareDocTestFinder._find#with:_patch_unwrap_mock_aware()/call:super()._find {lead}
Type ignored because this is a private function.

## DoctestModule.collect#assign:finder {lead}
Uses internal doctest module parsing mechanism.

## DoctestModule.collect#for:test in finder.find(module, module.__name__)/if:test.examples {trail}
skip empty doctests

## _setup_fixtures {doc}
Used by DoctestTextfile and DoctestItem to setup fixture information.

## _init_checker_class.LiteralsOutputChecker._unicode_literal_re {lead}
Based on doctest_nose_plugin.py from the nltk project
(https://github.com/nltk/nltk) and on the "numtest" doctest extension
by Sebastien Boisgerault (https://github.com/boisgera/numtest).

## _init_checker_class.LiteralsOutputChecker._remove_unwanted_precision#for:w, g in zip(wants, gots)/if:float(w.group()) == approx(float(g.group()), abs=10**-precision)/assign:got {lead}
They're close enough. Replace the text we actually
got with the text we want, so that it will match when we
check the string literally.

## _get_checker {doc}
Return a doctest.OutputChecker subclass that supports some
    additional options:

    * ALLOW_UNICODE and ALLOW_BYTES options to ignore u'' and b''
      prefixes (respectively) in string literals. Useful when the same
      doctest should run in Python 2 and Python 3.

    * NUMBER to ignore floating-point differences smaller than the
      precision of the literal number in the doctest.

    An inner class is used to avoid importing "doctest" at the module
    level.
    

## _get_allow_unicode_flag {doc}
Register and return the ALLOW_UNICODE flag.

## _get_allow_bytes_flag {doc}
Register and return the ALLOW_BYTES flag.

## _get_number_flag {doc}
Register and return the NUMBER flag.

## _get_report_choice {doc}
Return the actual `doctest` module flag value.

    We want to do it as late as possible to avoid importing `doctest` and all
    its dependencies when parsing options, as it adds overhead and breaks tests.
    

## doctest_namespace {doc}
Fixture that returns a :py:class:`dict` that will be injected into the
    namespace of doctests.

    Usually this fixture is used in conjunction with another ``autouse`` fixture:

    .. code-block:: python

        @pytest.fixture(autouse=True)
        def add_np(doctest_namespace):
            doctest_namespace["np"] = numpy

    For more details: :ref:`doctest_namespace`.
    
