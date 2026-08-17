---
style: sphinx
---

## ParameterSet.extract_from {doc}
Extract from an object or objects.

        :param parameterset:
            A legacy style parameterset that may or may not be a tuple,
            and may or may not be wrapped into a mess of mark objects.

        :param force_tuple:
            Enforce tuple wrapping so single argument tuple values
            don't get decomposed and break tests.
        

## ParameterSet.extract_from#if:force_tuple/else/return {lead}
TODO: Refactor to fix this type-ignore. Currently the following
passes type-checking but crashes:

  @pytest.mark.parametrize(('x', 'y'), [1, 2])
  def test_foo(x, y): pass

## ParameterSet._for_parametrize#if:parameters/for:param in parameters {lead}
Check all parameter sets have the correct number of values.

## ParameterSet._for_parametrize#if:parameters/else/assign:mark {lead}
Empty parameter set (likely computed at runtime): create a single
parameter set with NOTSET values, with the "empty parameter set" mark applied to it.

## Mark.name {lead}
: Name of the mark.

## Mark.args {lead}
: Positional arguments of the mark decorator.

## Mark.kwargs {lead}
: Keyword arguments of the mark decorator.

## Mark._param_ids_from {lead}
: Source Mark for ids with parametrize Marks.

## Mark._param_ids_generated {lead}
: Resolved/generated ids with parametrize Marks.

## Mark.__init__ {doc}
:meta private:

## Mark.__init__#call:object.__setattr__~1 {lead}
Weirdness to bypass frozen=True.

## Mark.combined_with {doc}
Return a new Mark which is a combination of this
        Mark and another Mark.

        Combines by appending args and merging kwargs.

        :param Mark other: The mark to combine with.
        :rtype: Mark
        

## Mark.combined_with#assign:param_ids_from {lead}
Remember source of ids with parametrize Marks.

## Markable {lead}
A generic parameter designating an object to which a Mark may
be applied -- a test function (callable) or class.
Note: a lambda is not allowed, but this can't be represented.

## MarkDecorator {doc}
A decorator for applying a mark on test functions and classes.

    ``MarkDecorators`` are created with ``pytest.mark``::

        mark1 = pytest.mark.NAME              # Simple MarkDecorator
        mark2 = pytest.mark.NAME(name1=value) # Parametrized MarkDecorator

    and can then be applied as decorators to test functions::

        @mark2
        def test_function():
            pass

    When a ``MarkDecorator`` is called, it does the following:

    1. If called with a single class as its only positional argument and no
       additional keyword arguments, it attaches the mark to the class so it
       gets applied automatically to all test cases found in that class.

    2. If called with a single function as its only positional argument and
       no additional keyword arguments, it attaches the mark to the function,
       containing all the arguments already stored internally in the
       ``MarkDecorator``.

    3. When called in any other case, it returns a new ``MarkDecorator``
       instance with the original ``MarkDecorator``'s content updated with
       the arguments passed to this call.

    Note: The rules above prevent a ``MarkDecorator`` from storing only a
    single function or class reference as its positional argument with no
    additional keyword or positional arguments. You can work around this by
    using `with_args()`.
    

## MarkDecorator.__init__ {doc}
:meta private:

## MarkDecorator.name {doc}
Alias for mark.name.

## MarkDecorator.args {doc}
Alias for mark.args.

## MarkDecorator.kwargs {doc}
Alias for mark.kwargs.

## MarkDecorator.markname {doc}
:meta private:

## MarkDecorator.markname#return {trail}
for backward-compat (2.4.1 had this attr)

## MarkDecorator.with_args {doc}
Return a MarkDecorator with extra arguments added.

        Unlike calling the MarkDecorator, with_args() can be used even
        if the sole argument is a callable/class.
        

## MarkDecorator.__call__~1#decorator:overload {lead}
Type ignored because the overloads overlap with an incompatible
return type. Not much we can do about that. Thankfully mypy picks
the first match so it works out even if we break the rules.

## MarkDecorator.__call__~3 {doc}
Call the MarkDecorator.

## get_unpacked_marks {doc}
Obtain the unpacked marks that are stored on an object.

## normalize_mark_list {doc}

    Normalize an iterable of Mark or MarkDecorator objects into a list of marks
    by retrieving the `mark` attribute on MarkDecorator instances.

    :param mark_list: marks to normalize
    :returns: A new list of the extracted Mark objects
    

## store_mark {doc}
Store a Mark on an object.

    This is used to implement the Mark declarations/decorators correctly.
    

## store_mark#assign:obj.pytestmark {lead}
Always reassign name to avoid updating pytestmark in a reference that
was only borrowed.

## <module>#if:TYPE_CHECKING~2 {lead}
Typing for builtin pytest marks. This is cheating; it gives builtin marks
special privilege, and breaks modularity. But practicality beats purity...

## MarkGenerator {doc}
Factory for :class:`MarkDecorator` objects - exposed as
    a ``pytest.mark`` singleton instance.

    Example::

         import pytest

         @pytest.mark.slowtest
         def test_function():
            pass

    applies a 'slowtest' :class:`Mark` on ``test_function``.
    

## MarkGenerator#if:TYPE_CHECKING {lead}
See TYPE_CHECKING above.

## MarkGenerator.__getattr__ {doc}
Generate a new :class:`MarkDecorator` with the given name.

## MarkGenerator.__getattr__#if:self._config is not None/if:name not in self._markers~1 {lead}
We store a set of markers as a performance optimisation - if a mark
name is in the set we definitely know it, but a mark may be known and
not in the set.  We therefore start by updating the set!

## MarkGenerator.__getattr__#if:self._config is not None/if:name not in self._markers~1/for:line in self._config.getini("markers")/assign:marker {lead}
example lines: "skipif(condition): skip the given test if..."
or "hypothesis: tests which use Hypothesis", so to get the
marker name we split on both `:` and `(`.

## MarkGenerator.__getattr__#if:self._config is not None/if:name not in self._markers~2 {lead}
If the name is not in the set of known marks after updating,
then it really is time to issue a warning or an error.

## MarkGenerator.__getattr__#if:self._config is not None/if:name not in self._markers~2/if:name in ["parameterize", "parametrise", "parameterise"] {lead}
Raise a specific error for common misspellings of "parametrize".

## NodeKeywords.__contains__ {lead}
Note: we could've avoided explicitly implementing some of the methods
below and use the collections.abc fallback, but that would be slow.

## NodeKeywords.__iter__#yield {lead}
Doesn't need to be fast.

## NodeKeywords.__iter__#if:self.parent is not None/for:keyword in self.parent.keywords/if:keyword not in self._markers {lead}
self._marks and self.parent.keywords can have duplicates.

## NodeKeywords.__len__#return {lead}
Doesn't need to be fast.
