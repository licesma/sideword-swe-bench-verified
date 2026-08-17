---
style: plain
---

## <module> {doc}
 The core's core. 

## ordering_of_classes {lead}
used for canonical ordering of symbolic sequences
via __cmp__ method:
FIXME this is *so* irrelevant and outdated!

## ordering_of_classes#item:'One' {lead}
singleton numbers

## ordering_of_classes#item:'Float' {lead}
numbers

## ordering_of_classes#item:'Pi' {lead}
singleton symbols

## ordering_of_classes#item:'Wild' {lead}
symbols

## ordering_of_classes#item:'Pow' {lead}
arithmetic operations

## ordering_of_classes#item:'Integral' {lead}
function values

## ordering_of_classes#item:'Abs' {lead}
defined singleton functions

## ordering_of_classes#item:'Chebyshev' {lead}
special polynomials

## ordering_of_classes#item:'Function' {lead}
undefined functions

## ordering_of_classes#item:'Lambda' {lead}
anonymous functions

## ordering_of_classes#item:'Order' {lead}
Landau O symbol

## ordering_of_classes#item:'Equality' {lead}
relational operations

## Registry {doc}

    Base class for registry objects.

    Registries map a name to an object using attribute notation. Registry
    classes behave singletonically: all their instances share the same state,
    which is stored in the class object.

    All subclasses should set `__slots__ = ()`.
    

## all_classes {lead}
A set containing all sympy class objects

## BasicMeta.__cmp__#if:not isinstance(other, BasicMeta) {lead}
If the other object is not a Basic subclass, then we are not equal to
it.
