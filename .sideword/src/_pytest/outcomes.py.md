---
style: sphinx
---

## <module> {doc}
Exception classes and constants handling test outcomes as well as
functions creating them.

## TYPE_CHECKING {trail}
Avoid circular import through compat.

## <module>#if:TYPE_CHECKING/else/import:typing {lead}
typing.Protocol is only available starting from Python 3.8. It is also
available from typing_extensions, but we don't want a runtime dependency
on that. So use a dummy runtime implementation.

## OutcomeException {doc}
OutcomeException and its subclass instances indicate and contain info
    about test and collection outcomes.

## Skipped.__module__ {lead}
XXX hackish: on 3k we fake to live in the builtins
in order to have Skipped exception printing shorter/nicer

## Skipped._use_item_location {lead}
If true, the skip location is reported as the item's location,
instead of the place that raises the exception/calls skip().

## Failed {doc}
Raised from an explicit call to pytest.fail().

## Exit {doc}
Raised for immediate program exits (no tracebacks/summaries).

## _F {lead}
Elaborate hack to work around https://github.com/python/mypy/issues/2087.
Ideally would just be `exit.Exception = Exit` etc.

## exit#decorator:_with_exception {lead}
Exposed helper methods.

## exit {doc}
Exit testing process.

    :param reason:
        The message to show as the reason for exiting pytest.  reason has a default value
        only because `msg` is deprecated.

    :param returncode:
        Return code to be used when exiting pytest.

    :param msg:
        Same as ``reason``, but deprecated. Will be removed in a future version, use ``reason`` instead.
    

## skip {doc}
Skip an executing test with the given message.

    This function should be called only during testing (setup, call or teardown) or
    during collection by using the ``allow_module_level`` flag.  This function can
    be called in doctests as well.

    :param reason:
        The message to show the user as reason for the skip.

    :param allow_module_level:
        Allows this function to be called at module level, skipping the rest
        of the module. Defaults to False.

    :param msg:
        Same as ``reason``, but deprecated. Will be removed in a future version, use ``reason`` instead.

    .. note::
        It is better to use the :ref:`pytest.mark.skipif ref` marker when
        possible to declare a test to be skipped under certain conditions
        like mismatching platforms or dependencies.
        Similarly, use the ``# doctest: +SKIP`` directive (see :py:data:`doctest.SKIP`)
        to skip a doctest statically.
    

## fail {doc}
Explicitly fail an executing test with the given message.

    :param reason:
        The message to show the user as reason for the failure.

    :param pytrace:
        If False, msg represents the full failure information and no
        python traceback will be reported.

    :param msg:
        Same as ``reason``, but deprecated. Will be removed in a future version, use ``reason`` instead.
    

## _resolve_msg_to_reason {doc}

    Handles converting the deprecated msg parameter if provided into
    reason, raising a deprecation warning.  This function will be removed
    when the optional msg argument is removed from here in future.

    :param str func_name:
        The name of the offending function, this is formatted into the deprecation message.

    :param str reason:
        The reason= passed into either pytest.fail() or pytest.skip()

    :param str msg:
        The msg= passed into either pytest.fail() or pytest.skip().  This will
        be converted into reason if it is provided to allow pytest.skip(msg=) or
        pytest.fail(msg=) to continue working in the interim period.

    :returns:
        The value to use as reason.

    

## XFailed {doc}
Raised from an explicit call to pytest.xfail().

## xfail {doc}
Imperatively xfail an executing test or setup function with the given reason.

    This function should be called only during testing (setup, call or teardown).

    .. note::
        It is better to use the :ref:`pytest.mark.xfail ref` marker when
        possible to declare a test to be xfailed under certain conditions
        like known bugs or missing features.
    

## importorskip {doc}
Import and return the requested module ``modname``, or skip the
    current test if the module cannot be imported.

    :param str modname:
        The name of the module to import.
    :param str minversion:
        If given, the imported module's ``__version__`` attribute must be at
        least this minimal version, otherwise the test is still skipped.
    :param str reason:
        If given, this reason is shown as the message when the module cannot
        be imported.

    :returns:
        The imported module. This should be assigned to its canonical name.

    Example::

        docutils = pytest.importorskip("docutils")
    

## importorskip#call:compile/arg:modname {trail}
to catch syntaxerrors

## importorskip#with:warnings.catch_warnings()/call:warnings.simplefilter {lead}
Make sure to ignore ImportWarnings that might happen because
of existing directories with the same name we're trying to
import but without a __init__.py file.

## importorskip#if:minversion is not None/import:packaging.version {lead}
Imported lazily to improve start-up time.
