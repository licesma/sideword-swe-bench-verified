---
style: plain
---

## PytestWarning {doc}
Base class for all warnings emitted by pytest.

## PytestAssertRewriteWarning {doc}
Warning emitted by the pytest assert rewrite module.

## PytestCacheWarning {doc}
Warning emitted by the cache plugin in various situations.

## PytestConfigWarning {doc}
Warning emitted for configuration issues.

## PytestCollectionWarning {doc}
Warning emitted when pytest is not able to collect a file or symbol in a module.

## PytestDeprecationWarning {doc}
Warning class for features that will be removed in a future version.

## PytestRemovedIn8Warning {doc}
Warning class for features that will be removed in pytest 8.

## PytestReturnNotNoneWarning {doc}
Warning emitted when a test function is returning value other than None.

## PytestExperimentalApiWarning {doc}
Warning category used to denote experiments in pytest.

    Use sparingly as the API might change or even be removed completely in a
    future version.
    

## PytestUnhandledCoroutineWarning {doc}
Warning emitted for an unhandled coroutine.

    A coroutine was encountered when collecting test functions, but was not
    handled by any async-aware plugin.
    Coroutine test functions are not natively supported.
    

## PytestUnknownMarkWarning {doc}
Warning emitted on use of unknown markers.

    See :ref:`mark` for details.
    

## PytestUnraisableExceptionWarning {doc}
An unraisable exception was reported.

    Unraisable exceptions are exceptions raised in :meth:`__del__ <object.__del__>`
    implementations and similar situations when the exception cannot be raised
    as normal.
    

## PytestUnhandledThreadExceptionWarning {doc}
An unhandled exception occurred in a :class:`~threading.Thread`.

    Such exceptions don't propagate normally.
    

## UnformattedWarning {doc}
A warning meant to be formatted during runtime.

    This is used to hold warnings that need to format their message at runtime,
    as opposed to a direct message.
    

## UnformattedWarning.format {doc}
Return an instance of the warning category, formatted with given kwargs.
