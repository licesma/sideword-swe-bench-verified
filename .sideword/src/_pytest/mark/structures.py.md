---
style: sphinx
---

## ParameterSet.extract_from {doc}

        :param parameterset:
            a legacy style parameterset that may or may not be a tuple,
            and may or may not be wrapped into a mess of mark objects

        :param force_tuple:
            enforce tuple wrapping so single argument tuple values
            don't get decomposed and break tests
        

## ParameterSet._for_parametrize#if:parameters/for:param in parameters {lead}
check all parameter sets have the correct number of values

## ParameterSet._for_parametrize#if:parameters/else/assign:mark {lead}
empty parameter set (likely computed at runtime): create a single
parameter set with NOTSET values, with the "empty parameter set" mark applied to it

## Mark.name {lead}
: name of the mark

## Mark.args {lead}
: positional arguments of the mark decorator

## Mark.args {trail}
List[object]

## Mark.kwargs {lead}
: keyword arguments of the mark decorator

## Mark.kwargs {trail}
Dict[str, object]

## Mark.combined_with {doc}

        :param other: the mark to combine with
        :type other: Mark
        :rtype: Mark

        combines by appending args and merging the mappings
        

## MarkDecorator {doc}
 A decorator for test functions and test classes.  When applied
    it will create :class:`MarkInfo` objects which may be
    :ref:`retrieved by hooks as item keywords <excontrolskip>`.
    MarkDecorator instances are often created like this::

        mark1 = pytest.mark.NAME              # simple MarkDecorator
        mark2 = pytest.mark.NAME(name1=value) # parametrized MarkDecorator

    and can then be applied as decorators to test functions::

        @mark2
        def test_function():
            pass

    When a MarkDecorator instance is called it does the following:
      1. If called with a single class as its only positional argument and no
         additional keyword arguments, it attaches itself to the class so it
         gets applied automatically to all test cases found in that class.
      2. If called with a single function as its only positional argument and
         no additional keyword arguments, it attaches a MarkInfo object to the
         function, containing all the arguments already stored internally in
         the MarkDecorator.
      3. When called in any other case, it performs a 'fake construction' call,
         i.e. it returns a new MarkDecorator instance with the original
         MarkDecorator's content updated with the arguments passed to this
         call.

    Note: The rules above prevent MarkDecorator objects from storing only a
    single function or class reference as their positional argument with no
    additional keyword or positional arguments.

    

## MarkDecorator.markname#return {trail}
for backward-compat (2.4.1 had this attr)

## MarkDecorator.with_args {doc}
 return a MarkDecorator with extra arguments added

        unlike call this can be used even if the sole argument is a callable/class

        :return: MarkDecorator
        

## MarkDecorator.__call__ {doc}
 if passed a single callable argument: decorate it with mark info.
            otherwise add *args/**kwargs in-place to mark information. 

## get_unpacked_marks {doc}

    obtain the unpacked marks that are stored on an object
    

## normalize_mark_list {doc}

    normalizes marker decorating helpers to mark objects

    :type mark_list: List[Union[Mark, Markdecorator]]
    :rtype: List[Mark]
    

## normalize_mark_list#assign:extracted {trail}
unpack MarkDecorator

## store_mark {doc}
store a Mark on an object
    this is used to implement the Mark declarations/decorators correctly
    

## store_mark#assign:obj.pytestmark {lead}
always reassign name to avoid updating pytestmark
in a reference that was only borrowed

## MarkGenerator {doc}
 Factory for :class:`MarkDecorator` objects - exposed as
    a ``pytest.mark`` singleton instance.  Example::

         import pytest
         @pytest.mark.slowtest
         def test_function():
            pass

    will set a 'slowtest' :class:`MarkInfo` object
    on the ``test_function`` object. 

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

## NodeMarkers {doc}

    internal structure for storing marks belonging to a node

    ..warning::

        unstable api

    

## NodeMarkers.update {doc}
update the own markers
        

## NodeMarkers.find {doc}

        find markers in own nodes or parent nodes
        needs a better place
        
