---
style: plain
---

## <module> {doc}
 discover and run doctests in modules and test files.

## RUNNER_CLASS {lead}
Lazy definition of runner class

## ReprFailDoctest.reprlocation_lines {lead}
List of (reprlocation, lines) tuples

## _init_runner_class.PytestDoctestRunner {doc}

        Runner to collect failures.  Note that the out variable in this case is
        a list instead of a stdout-like object
        

## _get_runner#global:RUNNER_CLASS {lead}
We need this in order to do a lazy import on doctest

## DoctestItem._disable_output_capturing_for_darwin {doc}

        Disable output capturing. Otherwise, stdout is lost to doctest (#985)
        

## DoctestItem.repr_failure#if:failures is not None/for:failure in failures/if:lineno is not None/assign:lines~2 {lead}
add line numbers to the left of the error message

## DoctestItem.repr_failure#if:failures is not None/for:failure in failures/if:lineno is not None/assign:lines~3 {lead}
trim docstring error lines to 10

## _get_continue_on_failure#if:continue_on_failure/if:config.getvalue("usepdb") {lead}
We need to turn off this if we use pdb since we should stop at
the first failure

## DoctestTextfile.collect#assign:encoding {lead}
inspired by doctest.testfile; ideally we would use it directly,
but it doesn't support passing a custom checker

## _check_all_skipped {doc}
raises pytest.skip() if all examples in the given DocTest have the SKIP
    option set.
    

## _is_mocked {doc}

    returns if a object is possibly a mock object by checking the existence of a highly improbable attribute
    

## _patch_unwrap_mock_aware {doc}

    contextmanager which replaces ``inspect.unwrap`` with a version
    that's aware of mock objects and doesn't recurse on them
    

## DoctestModule.collect.MockAwareDocTestFinder {doc}

            a hackish doctest finder that overrides stdlib internals to fix a stdlib bug

            https://github.com/pytest-dev/pytest/issues/3456
            https://bugs.python.org/issue25532
            

## DoctestModule.collect#assign:finder {lead}
uses internal doctest module parsing mechanism

## DoctestModule.collect#for:test in finder.find(module, module.__name__)/if:test.examples {trail}
skip empty doctests

## _setup_fixtures {doc}

    Used by DoctestTextfile and DoctestItem to setup fixture information.
    

## _get_checker {doc}

    Returns a doctest.OutputChecker subclass that takes in account the
    ALLOW_UNICODE option to ignore u'' prefixes in strings and ALLOW_BYTES
    to strip b'' prefixes.
    Useful when the same doctest should run in Python 2 and Python 3.

    An inner class is used to avoid importing "doctest" at the module
    level.
    

## _get_checker.LiteralsOutputChecker {doc}

        Copied from doctest_nose_plugin.py from the nltk project:
            https://github.com/nltk/nltk

        Further extended to also support byte literals.
        

## _get_allow_unicode_flag {doc}

    Registers and returns the ALLOW_UNICODE flag.
    

## _get_allow_bytes_flag {doc}

    Registers and returns the ALLOW_BYTES flag.
    

## _get_report_choice {doc}

    This function returns the actual `doctest` module flag value, we want to do it as late as possible to avoid
    importing `doctest` and all its dependencies when parsing options, as it adds overhead and breaks tests.
    

## _fix_spoof_python2 {doc}

    Installs a "SpoofOut" into the given DebugRunner so it properly deals with unicode output. This
    should patch only doctests for text files because they don't have a way to declare their
    encoding. Doctests in docstrings from Python modules don't have the same problem given that
    Python already decoded the strings.

    This fixes the problem related in issue #2434.
    

## doctest_namespace {doc}

    Fixture that returns a :py:class:`dict` that will be injected into the namespace of doctests.
    
