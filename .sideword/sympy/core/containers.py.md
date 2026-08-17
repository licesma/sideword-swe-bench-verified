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
T.index(value, [start, [stop]]) -> integer -- return first index of value.
           Raises ValueError if the value is not present.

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

## Dict.items {doc}
D.items() -> list of D's (key, value) pairs, as 2-tuples

## Dict.keys {doc}
D.keys() -> list of D's keys

## Dict.values {doc}
D.values() -> list of D's values

## Dict.__iter__ {doc}
x.__iter__() <==> iter(x)

## Dict.__len__ {doc}
x.__len__() <==> len(x)

## Dict.get {doc}
D.get(k[,d]) -> D[k] if k in D, else d.  d defaults to None.

## Dict.__contains__ {doc}
D.__contains__(k) -> True if D has a key k, else False
