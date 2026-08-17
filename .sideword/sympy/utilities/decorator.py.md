---
style: plain
---

## <module> {doc}
Useful utility decorators. 

## threaded_factory {doc}
A factory for ``threaded`` decorators. 

## threaded {doc}
Apply ``func`` to sub--elements of an object, including :class:`~.Add`.

    This decorator is intended to make it uniformly possible to apply a
    function to all elements of composite objects, e.g. matrices, lists, tuples
    and other iterable containers, or just expressions.

    This version of :func:`threaded` decorator allows threading over
    elements of :class:`~.Add` class. If this behavior is not desirable
    use :func:`xthreaded` decorator.

    Functions using this decorator must have the following signature::

      @threaded
      def function(expr, *args, **kwargs):

    

## xthreaded {doc}
Apply ``func`` to sub--elements of an object, excluding :class:`~.Add`.

    This decorator is intended to make it uniformly possible to apply a
    function to all elements of composite objects, e.g. matrices, lists, tuples
    and other iterable containers, or just expressions.

    This version of :func:`threaded` decorator disallows threading over
    elements of :class:`~.Add` class. If this behavior is not desirable
    use :func:`threaded` decorator.

    Functions using this decorator must have the following signature::

      @xthreaded
      def function(expr, *args, **kwargs):

    

## conserve_mpmath_dps {doc}
After the function finishes, resets the value of mpmath.mp.dps to
    the value it had before the function was run.

## doctest_depends_on {doc}

    Adds metadata about the dependencies which need to be met for doctesting
    the docstrings of the decorated objects.

    exe should be a list of executables

    modules should be a list of modules

    disable_viewers should be a list of viewers for preview() to disable

    python_version should be the minimum Python version required, as a tuple
    (like (3, 0))
    

## doctest_depends_on.skiptests#try/except:DependencyError/return {trail}
Skip doctests

## doctest_depends_on.skiptests#try/else/return {trail}
Run doctests

## memoize_property {doc}
Property decorator that caches the value of potentially expensive
    `propfunc` after the first evaluation. The cached value is stored in
    the corresponding property name with an attached underscore.

## deprecated {doc}
This is a decorator which can be used to mark functions
    as deprecated. It will result in a warning being emitted
    when the function is used.

## deprecated.deprecated_decorator#if:hasattr(wrapped, '__mro__') {trail}
wrapped is actually a class
