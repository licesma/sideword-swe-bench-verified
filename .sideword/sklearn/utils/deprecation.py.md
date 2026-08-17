---
style: numpy
---

## deprecated.__init__ {lead}
Adapted from https://wiki.python.org/moin/PythonDecoratorLibrary,
but with many changes.

## deprecated.__call__ {doc}
Call method

        Parameters
        ----------
        obj : object
        

## deprecated.__call__#if:isinstance(obj, type)/elif:isinstance(obj, property)/return {lead}
Note that this is only triggered properly if the `property`
decorator comes before the `deprecated` decorator, like so:

@deprecated(msg)
@property
def deprecated_attribute_(self):
    ...

## deprecated._decorate_class#assign:init {lead}
FIXME: we should probably reset __new__ for full generality

## deprecated._decorate_fun {doc}
Decorate function fun

## deprecated._decorate_fun#assign:wrapped.__wrapped__ {lead}
Add a reference to the wrapped function so that we can introspect
on function arguments in Python 2 (already works in Python 3)

## _is_deprecated {doc}
Helper to check if func is wraped by our deprecated decorator

## _raise_dep_warning_if_not_pytest#assign:message {lead~1}
Raise a deprecation warning with standardized deprecation message.
Useful because we are now deprecating # anything that isn't explicitly
in an __init__ file.
We don't want to raise a dep warning if we are in a pytest session else
the CIs with -Werror::DeprecationWarning would fail. The deprecations are
still properly tested in sklearn/tests/test_import_deprecations.py

## _raise_dep_warning_if_not_pytest#assign:message {lead~2}
TODO: remove in 0.24 since this shouldn't be needed anymore.
