---
style: plain
---

## PytestWarning {doc}

    Bases: :class:`UserWarning`.

    Base class for all warnings emitted by pytest.
    

## PytestAssertRewriteWarning {doc}

    Bases: :class:`PytestWarning`.

    Warning emitted by the pytest assert rewrite module.
    

## PytestCacheWarning {doc}

    Bases: :class:`PytestWarning`.

    Warning emitted by the cache plugin in various situations.
    

## PytestConfigWarning {doc}

    Bases: :class:`PytestWarning`.

    Warning emitted for configuration issues.
    

## PytestCollectionWarning {doc}

    Bases: :class:`PytestWarning`.

    Warning emitted when pytest is not able to collect a file or symbol in a module.
    

## PytestDeprecationWarning {doc}

    Bases: :class:`pytest.PytestWarning`, :class:`DeprecationWarning`.

    Warning class for features that will be removed in a future version.
    

## PytestExperimentalApiWarning {doc}

    Bases: :class:`pytest.PytestWarning`, :class:`FutureWarning`.

    Warning category used to denote experiments in pytest. Use sparingly as the API might change or even be
    removed completely in future version
    

## PytestUnhandledCoroutineWarning {doc}

    Bases: :class:`PytestWarning`.

    Warning emitted when pytest encounters a test function which is a coroutine,
    but it was not handled by any async-aware plugin. Coroutine test functions
    are not natively supported.
    

## PytestUnknownMarkWarning {doc}

    Bases: :class:`PytestWarning`.

    Warning emitted on use of unknown markers.
    See https://docs.pytest.org/en/latest/mark.html for details.
    

## RemovedInPytest4Warning {doc}

    Bases: :class:`pytest.PytestDeprecationWarning`.

    Warning class for features scheduled to be removed in pytest 4.0.
    

## UnformattedWarning {doc}
Used to hold warnings that need to format their message at runtime, as opposed to a direct message.

    Using this class avoids to keep all the warning types and messages in this module, avoiding misuse.
    

## UnformattedWarning.format {doc}
Returns an instance of the warning category, formatted with given kwargs
