---
style: plain
---

## <module> {doc}
Module for SymPy containers

    (SymPy objects that store other SymPy objects)

    The containers implemented in this module are subclassed to Basic.
    They are supposed to work seamlessly within the SymPy framework.


## Tuple.tuple_count {lead}
XXX: Basic defines count() as something different, so we can't
redefine it here. Originally this lead to cse() test failure.

## Tuple.tuple_count {doc}
T.count(value) -> integer -- return number of occurrences of value

## Tuple.index {doc}
Searches and returns the first index of the value.

## Tuple.index#param:self {post}
XXX: One would expect:

return self.args.index(value, start, stop)

here. Any trouble with that? Yes:

>>> (1,).index(1, None, None)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: slice indices must be integers or None or have an __index__ method

See: http://bugs.python.org/issue13340

## Dict.__new__#assign:obj._dict/arg:items {trail}
In case Tuple decides it wants to sympify

## Dict.__getitem__ {doc}
x.__getitem__(y) <==> x[y]

## Dict.args {doc}
Returns a tuple of arguments of 'self'.

        See Also
        ========

        sympy.core.basic.Basic.args
        

## Dict.items {doc}
Returns a set-like object providing a view on dict's items.
        

## Dict.keys {doc}
Returns the list of the dict's keys.

## Dict.values {doc}
Returns the list of the dict's values.

## Dict.__iter__ {doc}
x.__iter__() <==> iter(x)

## Dict.__len__ {doc}
x.__len__() <==> len(x)

## Dict.get {doc}
Returns the value for key if the key is in the dictionary.

## Dict.__contains__ {doc}
D.__contains__(k) -> True if D has a key k, else False

## <module>#assign:converter[dict] {lead}
this handles dict, defaultdict, OrderedDict
