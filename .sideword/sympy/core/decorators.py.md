---
style: plain
---

## <module> {doc}

SymPy core decorators.

The purpose of this module is to expose decorators without any other
dependencies, so that they can be easily imported anywhere in sympy/core.


## deprecated {doc}
This is a decorator which can be used to mark functions
    as deprecated. It will result in a warning being emitted
    when the function is used.

## deprecated.deprecated_decorator#if:hasattr(wrapped, '__mro__') {trail}
wrapped is actually a class

## _sympifyit {doc}

    decorator to smartly _sympify function arguments

    Explanation
    ===========

    @_sympifyit('other', NotImplemented)
    def add(self, other):
        ...

    In add, other can be thought of as already being a SymPy object.

    If it is not, the code is likely to catch an exception, then other will
    be explicitly _sympified, and the whole code restarted.

    if _sympify(arg) fails, NotImplemented will be returned

    See also
    ========

    __sympifyit
    

## __sympifyit {doc}
decorator to _sympify `arg` argument for function `func`

       don't use directly -- use _sympifyit instead
    

## __sympifyit#if:not func.__code__.co_argcount {lead}
we support f(a,b) only

## __sympifyit#assert:func.__code__.co_varnames[1] == arg {lead}
only b is _sympified

## __sympifyit.__sympifyit_wrapper~2#try/if:not hasattr(b, '_op_priority') {lead}
If an external class has _op_priority, it knows how to deal
with sympy objects. Otherwise, it must be converted.

## call_highest_priority {doc}
A decorator for binary special methods to handle _op_priority.

    Explanation
    ===========

    Binary special methods in Expr and its subclasses use a special attribute
    '_op_priority' to determine whose special method will be called to
    handle the operation. In general, the object having the highest value of
    '_op_priority' will handle the operation. Expr and subclasses that define
    custom binary special methods (__mul__, etc.) should decorate those
    methods with this decorator to add the priority logic.

    The ``method_name`` argument is the name of the method of the other class
    that will be called.  Use this decorator in the following manner::

        # Call other.__rmul__ if other._op_priority > self._op_priority
        @call_highest_priority('__rmul__')
        def __mul__(self, other):
            ...

        # Call other.__mul__ if other._op_priority > self._op_priority
        @call_highest_priority('__mul__')
        def __rmul__(self, other):
        ...
    

## sympify_method_args#for:attrname, obj in cls.__dict__.items() {lead}
Extract the wrapped methods from each of the wrapper objects created by
the sympify_return decorator. Doing this here allows us to provide the
cls argument which is used for forward string referencing.

## sympify_return {doc}
Function/method decorator to sympify arguments automatically

    See the docstring of sympify_method_args for explanation.
    

## sympify_return.wrapper {lead}
Store a wrapper object for the decorated method

## _SympifyWrapper {doc}
Internal class used by sympify_return and sympify_method_args

## _SympifyWrapper.make_wrapped#assign:[(parameter, expectedcls)] {lead}
XXX: Handle more than one parameter?

## _SympifyWrapper.make_wrapped#if:expectedcls == cls.__name__ {lead}
Handle forward references to the current class using strings

## _SympifyWrapper.make_wrapped#assign:nargs {lead}
Raise RuntimeError since this is a failure at import time and should
not be recoverable.

## _SympifyWrapper.make_wrapped#if:nargs != 2 {lead}
we support f(a, b) only

## _SympifyWrapper.make_wrapped#if:func.__code__.co_varnames[1] != parameter {lead}
only b is _sympified

## _SympifyWrapper.make_wrapped._func#if:not hasattr(other, '_op_priority') {lead}
XXX: The check for _op_priority here should be removed. It is
needed to stop mutable matrices from being sympified to
immutable matrices which breaks things in quantum...
