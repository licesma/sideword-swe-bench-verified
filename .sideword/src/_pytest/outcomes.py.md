---
style: sphinx
---

## <module> {doc}

exception classes and constants handling test outcomes
as well as functions creating them


## OutcomeException {doc}
 OutcomeException and its subclass instances indicate and
        contain info about test and collection outcomes.
    

## Skipped.__module__ {lead}
XXX hackish: on 3k we fake to live in the builtins
in order to have Skipped exception printing shorter/nicer

## Failed {doc}
 raised from an explicit call to pytest.fail() 

## Exit {doc}
 raised for immediate program exits (no tracebacks/summaries)

## exit {lead}
exposed helper methods

## exit {doc}

    Exit testing process.

    :param str msg: message to display upon exit.
    :param int returncode: return code to be used when exiting pytest.
    

## skip {doc}

    Skip an executing test with the given message.

    This function should be called only during testing (setup, call or teardown) or
    during collection by using the ``allow_module_level`` flag.  This function can
    be called in doctests as well.

    :kwarg bool allow_module_level: allows this function to be called at
        module level, skipping the rest of the module. Default to False.

    .. note::
        It is better to use the :ref:`pytest.mark.skipif ref` marker when possible to declare a test to be
        skipped under certain conditions like mismatching platforms or
        dependencies.
        Similarly, use the ``# doctest: +SKIP`` directive (see `doctest.SKIP
        <https://docs.python.org/3/library/doctest.html#doctest.SKIP>`_)
        to skip a doctest statically.
    

## fail {doc}

    Explicitly fail an executing test with the given message.

    :param str msg: the message to show the user as reason for the failure.
    :param bool pytrace: if false the msg represents the full failure information and no
        python traceback will be reported.
    

## XFailed {doc}
 raised from an explicit call to pytest.xfail() 

## xfail {doc}

    Imperatively xfail an executing test or setup functions with the given reason.

    This function should be called only during testing (setup, call or teardown).

    .. note::
        It is better to use the :ref:`pytest.mark.xfail ref` marker when possible to declare a test to be
        xfailed under certain conditions like known bugs or missing features.
    

## importorskip {doc}
Imports and returns the requested module ``modname``, or skip the current test
    if the module cannot be imported.

    :param str modname: the name of the module to import
    :param str minversion: if given, the imported module ``__version__`` attribute must be
        at least this minimal version, otherwise the test is still skipped.
    :param str reason: if given, this reason is shown as the message when the module
        cannot be imported.
    

## importorskip#call:compile/arg:modname {trail}
to catch syntaxerrors

## importorskip#with:warnings.catch_warnings()/call:warnings.simplefilter {lead}
make sure to ignore ImportWarnings that might happen because
of existing directories with the same name we're trying to
import but without a __init__.py file

## importorskip#with:warnings.catch_warnings()/try/except:ImportError/assign:should_skip {lead}
Do not raise chained exception here(#1485)
