---
style: plain
---

## <module> {doc}

General SymPy exceptions and warnings.


## SymPyDeprecationWarning {doc}

    A warning for deprecated features of SymPy.

    See the :ref:`deprecation-policy` document for details on when and how
    things should be deprecated in SymPy.

    Note that simply constructing this class will not cause a warning to be
    issued. To do that, you must call the :func`sympy_deprecation_warning`
    function. For this reason, it is not recommended to ever construct this
    class directly.

    Explanation
    ===========

    The ``SymPyDeprecationWarning`` class is a subclass of
    ``DeprecationWarning`` that is used for all deprecations in SymPy. A
    special subclass is used so that we can automatically augment the warning
    message with additional metadata about the version the deprecation was
    introduced in and a link to the documentation. This also allows users to
    explicitly filter deprecation warnings from SymPy using ``warnings``
    filters (see :ref:`silencing-sympy-deprecation-warnings`).

    Additionally, ``SymPyDeprecationWarning`` is enabled to be shown by
    default, unlike normal ``DeprecationWarning``\s, which are only shown by
    default in interactive sessions. This ensures that deprecation warnings in
    SymPy will actually be seen by users.

    See the documentation of :func:`sympy_deprecation_warning` for a
    description of the parameters to this function.

    To mark a function as deprecated, you can use the :func:`@deprecated
    <sympy.utilities.decorator.deprecated>` decorator.

    See Also
    ========
    sympy.utilities.exceptions.sympy_deprecation_warning
    sympy.utilities.exceptions.ignore_warnings
    sympy.utilities.decorator.deprecated
    sympy.testing.pytest.warns_deprecated_sympy

    

## SymPyDeprecationWarning._new#decorator:classmethod {lead}
Make pickling work. The by default, it tries to recreate the expression
from its args, but this doesn't work because of our keyword-only
arguments.

## <module>#call:warnings.simplefilter {lead}
Python by default hides DeprecationWarnings, which we do not want.

## ignore_warnings#with:warnings.catch_warnings(record=True) {lead}
Absorbs all warnings in warnrec

## ignore_warnings#with:warnings.catch_warnings(record=True)/call:warnings.simplefilter {lead}
Make sure our warning doesn't get filtered

## ignore_warnings#with:warnings.catch_warnings(record=True)/yield {lead}
Now run the test

## ignore_warnings#for:w in warnrec {lead}
Reissue any warnings that we aren't testing for
