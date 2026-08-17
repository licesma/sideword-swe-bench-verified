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
Helper to check if func is wrapped by our deprecated decorator
