---
style: plain
---

## <module> {doc}
Useful utility decorators. 

## threaded_factory {doc}
A factory for ``threaded`` decorators. 

## threaded {doc}
Apply ``func`` to sub--elements of an object, including :class:`Add`.

    This decorator is intended to make it uniformly possible to apply a
    function to all elements of composite objects, e.g. matrices, lists, tuples
    and other iterable containers, or just expressions.

    This version of :func:`threaded` decorator allows threading over
    elements of :class:`Add` class. If this behavior is not desirable
    use :func:`xthreaded` decorator.

    Functions using this decorator must have the following signature::

      @threaded
      def function(expr, *args, **kwargs):

    

## xthreaded {doc}
Apply ``func`` to sub--elements of an object, excluding :class:`Add`.

    This decorator is intended to make it uniformly possible to apply a
    function to all elements of composite objects, e.g. matrices, lists, tuples
    and other iterable containers, or just expressions.

    This version of :func:`threaded` decorator disallows threading over
    elements of :class:`Add` class. If this behavior is not desirable
    use :func:`threaded` decorator.

    Functions using this decorator must have the following signature::

      @xthreaded
      def function(expr, *args, **kwargs):

    

## conserve_mpmath_dps {doc}
After the function finishes, resets the value of mpmath.mp.dps to
    the value it had before the function was run.

## doctest_depends_on {doc}
Adds metadata about the depenencies which need to be met for doctesting
    the docstrings of the decorated objects.

## doctest_depends_on.depends_on_deco#if:inspect.isclass(fn) {lead}
once we drop py2.5 support and use class decorators this evaluates
to True

## memoize_property {doc}
Create a property, where the lookup is stored in ``storage``
