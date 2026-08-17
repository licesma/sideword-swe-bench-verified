---
style: plain
---

## <module> {doc}

Reimplementations of constructs introduced in later versions of Python than
we support. Also some functions that are needed SymPy-wide and are located
here for easy import.


## unicode {lead}
String / unicode compatibility

## get_function_code {lead}
Moved definitions

## with_metaclass.metaclass {lead}
This requires a bit of explanation: the basic idea is to make a dummy
metaclass for one level of class instantiation that replaces itself with
the actual metaclass.
Code copied from the 'six' library.

## NotIterable {lead}
These are in here because telling if something is an iterable just by calling
hasattr(obj, "__iter__") behaves differently in Python 2 and Python 3.  In
particular, hasattr(str, "__iter__") is False in Python 2 and True in Python 3.
I think putting them here also makes it easier to use them in the core.

## NotIterable {doc}

    Use this as mixin when creating a class which is not supposed to
    return true when iterable() is called on its instances because
    calling list() on the instance, for example, would result in
    an infinite loop.
    

## default_sort_key#if:iterable(item, exclude=str)/if:isinstance(item, dict)/else/assign:args {lead}
e.g. tuple, list

## default_sort_key#if:iterable(item, exclude=str)/if:unordered/assign:args {lead}
e.g. dict, set

## default_sort_key#if:iterable(item, exclude=str)/else/if:not isinstance(item, str)/try/except:SympifyError/pass {lead}
e.g. lambda x: x

## default_sort_key#if:iterable(item, exclude=str)/else/if:not isinstance(item, str)/try/else/if:isinstance(item, Basic)/return {lead}
e.g int -> Integer

## default_sort_key#if:iterable(item, exclude=str)/else/if:not isinstance(item, str)/try/else/if:isinstance(item, Basic) {post}
e.g. UndefinedFunction

## default_sort_key#if:iterable(item, exclude=str)/else/assign:cls_index, args {lead}
e.g. str

## _nodes {doc}

    A helper for ordered() which returns the node count of ``e`` which
    for Basic objects is the number of Basic nodes in the expression tree
    but for other objects is 1 (unless the object is an iterable or dict
    for which the sum of nodes is returned).
    

## _getenv {lead~1}
If HAS_GMPY is 0, no supported version of gmpy is available. Otherwise,
HAS_GMPY contains the major version number of gmpy; i.e. 1 for gmpy, and
2 for gmpy2.

## _getenv {lead~2}
Versions of gmpy prior to 1.03 do not work correctly with int(largempz)
For example, int(gmpy.mpz(2**256)) would raise OverflowError.
See issue 4980.

## _getenv {lead~3}
Minimum version of gmpy changed to 1.13 to allow a single code base to also
work with gmpy2.

## <module>#if:GROUND_TYPES != 'python'/if:GROUND_TYPES != 'gmpy1' {lead}
Don't try to import gmpy2 if ground types is set to gmpy1. This is
primarily intended for testing.

## SYMPY_INTS {lead}
SYMPY_INTS is a tuple containing the base types for valid integer types.
