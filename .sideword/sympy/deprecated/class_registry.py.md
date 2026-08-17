---
style: plain
---

## ClassRegistry {doc}

    Namespace for SymPy classes

    This is needed to avoid problems with cyclic imports.
    To get a SymPy class, use `C.<class_name>` e.g. `C.Rational`, `C.Add`.

    For performance reasons, this is coupled with a set `all_classes` holding
    the classes, which should not be modified directly.
    

## ClassRegistry.__delattr__#if:cls not in self.__class__.__dict__.itervalues() {lead}
The same class could have different names, so make sure
it's really gone from C before removing it from all_classes.

## ClassRegistry._sympy_#raise:NameError {lead}
until C is deprecated, any sympification of an expression
with C when C has not been defined can raise this error
since the user is trying to use C like a symbol -- and if
we get here, it hasn't been defined as a symbol
