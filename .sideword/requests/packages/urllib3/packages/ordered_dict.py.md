---
style: plain
---

## <module>#try~1 {lead}
Backport of OrderedDict() class that runs on Python 2.4, 2.5, 2.6, 2.7 and pypy.
Passes Python2.7's test suite and incorporates all the latest updates.
Copyright 2009 Raymond Hettinger, released under the MIT License.
http://code.activestate.com/recipes/576693/

## OrderedDict {doc}
Dictionary that remembers insertion order

## OrderedDict.__init__ {lead~1}
An inherited dict maps keys to values.
The inherited dict provides __getitem__, __len__, __contains__, and get.
The remaining methods are order-aware.
Big-O running times for all methods are the same as for regular dictionaries.

## OrderedDict.__init__ {lead~2}
The internal self.__map dictionary maps keys to links in a doubly linked list.
The circular doubly linked list starts and ends with a sentinel element.
The sentinel element never gets deleted (this simplifies the algorithm).
Each link is stored as a list of length three:  [PREV, NEXT, KEY].

## OrderedDict.__init__ {doc}
Initialize an ordered dictionary.  Signature is the same as for
        regular dictionaries, but keyword arguments are not recommended
        because their insertion order is arbitrary.

        

## OrderedDict.__init__#try/except:AttributeError/assign:self.__root {trail}
sentinel node

## OrderedDict.__setitem__ {doc}
od.__setitem__(i, y) <==> od[i]=y

## OrderedDict.__setitem__#if:key not in self {lead}
Setting a new item creates a new link which goes at the end of the linked
list, and the inherited dictionary is updated with the new key/value pair.

## OrderedDict.__delitem__ {doc}
od.__delitem__(y) <==> del od[y]

## OrderedDict.__delitem__#call:dict_delitem {lead}
Deleting an existing item uses self.__map to find the link which is
then removed by updating the links in the predecessor and successor nodes.

## OrderedDict.__iter__ {doc}
od.__iter__() <==> iter(od)

## OrderedDict.__reversed__ {doc}
od.__reversed__() <==> reversed(od)

## OrderedDict.clear {doc}
od.clear() -> None.  Remove all items from od.

## OrderedDict.popitem {doc}
od.popitem() -> (k, v), return and remove a (key, value) pair.
        Pairs are returned in LIFO order if last is true or FIFO order if false.

        

## OrderedDict.keys {lead}
-- the following methods do not depend on the internal structure --

## OrderedDict.keys {doc}
od.keys() -> list of keys in od

## OrderedDict.values {doc}
od.values() -> list of values in od

## OrderedDict.items {doc}
od.items() -> list of (key, value) pairs in od

## OrderedDict.iterkeys {doc}
od.iterkeys() -> an iterator over the keys in od

## OrderedDict.itervalues {doc}
od.itervalues -> an iterator over the values in od

## OrderedDict.iteritems {doc}
od.iteritems -> an iterator over the (key, value) items in od

## OrderedDict.update {doc}
od.update(E, **F) -> None.  Update od from dict/iterable E and F.

        If E is a dict instance, does:           for k in E: od[k] = E[k]
        If E has a .keys() method, does:         for k in E.keys(): od[k] = E[k]
        Or if E is an iterable of items, does:   for k, v in E: od[k] = v
        In either case, this is followed by:     for k, v in F.items(): od[k] = v

        

## OrderedDict.update#assign:other {lead}
Make progressively weaker assumptions about "other"

## OrderedDict.__update {trail}
let subclasses override update without breaking __init__

## OrderedDict.pop {doc}
od.pop(k[,d]) -> v, remove specified key and return the corresponding value.
        If key is not found, d is returned if given, otherwise KeyError is raised.

        

## OrderedDict.setdefault {doc}
od.setdefault(k[,d]) -> od.get(k,d), also set od[k]=d if k not in od

## OrderedDict.__repr__ {doc}
od.__repr__() <==> repr(od)

## OrderedDict.__reduce__ {doc}
Return state information for pickling

## OrderedDict.copy {doc}
od.copy() -> a shallow copy of od

## OrderedDict.fromkeys {doc}
OD.fromkeys(S[, v]) -> New ordered dictionary with keys from S
        and values equal to v (which defaults to None).

        

## OrderedDict.__eq__ {doc}
od.__eq__(y) <==> od==y.  Comparison to another OD is order-sensitive
        while comparison to a regular mapping is order-insensitive.

        

## OrderedDict.viewkeys {lead}
-- the following methods are only used in Python 2.7 --

## OrderedDict.viewkeys {doc}
od.viewkeys() -> a set-like object providing a view on od's keys

## OrderedDict.viewvalues {doc}
od.viewvalues() -> an object providing a view on od's values

## OrderedDict.viewitems {doc}
od.viewitems() -> a set-like object providing a view on od's items
