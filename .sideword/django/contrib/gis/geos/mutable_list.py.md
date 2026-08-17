---
style: plain
---

## <module>#import:functools {lead}
Copyright (c) 2008-2009 Aryeh Leib Taurog, all rights reserved.
Released under the New BSD license.

## <module> {doc}

This module contains a base type which provides list-style mutations
without specific data storage methods.

See also http://static.aryehleib.com/oldsite/MutableLists.html

Author: Aryeh Leib Taurog.


## ListMixin {doc}

    A base class which provides complete list interface.
    Derived classes must call ListMixin's __init__() function
    and implement the following:

    function _get_single_external(self, i):
        Return single item with index i for general use.
        The index i will always satisfy 0 <= i < len(self).

    function _get_single_internal(self, i):
        Same as above, but for use within the class [Optional]
        Note that if _get_single_internal and _get_single_internal return
        different types of objects, _set_list must distinguish
        between the two and handle each appropriately.

    function _set_list(self, length, items):
        Recreate the entire object.

        NOTE: items may be a generator which calls _get_single_internal.
        Therefore, it is necessary to cache the values in a temporary:
            temp = list(items)
        before clobbering the original storage.

    function _set_single(self, i, value):
        Set the single item at index i to value [Optional]
        If left undefined, all mutations will result in rebuilding
        the object using _set_list.

    function __len__(self):
        Return the length

    int _minlength:
        The minimum legal length [Optional]

    int _maxlength:
        The maximum legal length [Optional]

    type or tuple _allowed:
        A type or tuple of allowed item types [Optional]
    

## ListMixin.__init__ {lead}
\### Python initialization and special list interface methods ###

## ListMixin.__getitem__ {doc}
Get the item(s) at the specified index/slice.

## ListMixin.__delitem__ {doc}
Delete the item(s) at the specified index/slice.

## ListMixin.__delitem__#assign:origLen {lead}
calculate new length and dimensions

## ListMixin.__setitem__ {doc}
Set the item(s) at the specified index/slice.

## ListMixin.__add__ {lead}
\### Special methods for arithmetic operations ###

## ListMixin.__add__ {doc}
add another list-like object

## ListMixin.__radd__ {doc}
add to another list-like object

## ListMixin.__iadd__ {doc}
add another list-like object to self

## ListMixin.__mul__ {doc}
multiply

## ListMixin.__rmul__ {doc}
multiply

## ListMixin.__imul__ {doc}
multiply

## ListMixin.__eq__#for:i in range(olen)/try/except:IndexError/return {lead}
self must be shorter

## ListMixin.__lt__#for:i in range(olen)/try/except:IndexError/return {lead}
self must be shorter

## ListMixin.count {lead}
\### Public list interface Methods ###
\## Non-mutating ##

## ListMixin.count {doc}
Standard list count method

## ListMixin.index {doc}
Standard list index method

## ListMixin.append {lead}
\## Mutating ##

## ListMixin.append {doc}
Standard list append method

## ListMixin.extend {doc}
Standard list extend method

## ListMixin.insert {doc}
Standard list insert method

## ListMixin.pop {doc}
Standard list pop method

## ListMixin.remove {doc}
Standard list remove method

## ListMixin.reverse {doc}
Standard list reverse method

## ListMixin.sort {doc}
Standard list sort method

## ListMixin._rebuild {lead}
\### Private routines ###

## ListMixin._set_slice {doc}
Assign values to a slice of the object

## ListMixin._set_slice#if:index.step is None {lead}
CAREFUL: index.step and step are not the same!
step will never be None

## ListMixin._assign_extended_slice_rebuild {doc}
Assign an extended slice by rebuilding entire list

## ListMixin._assign_extended_slice_rebuild#if:len(valueList) != len(indexList) {lead}
extended slice, only allow assigning slice of same size

## ListMixin._assign_extended_slice_rebuild#assign:newLen {lead}
we're not changing the length of the sequence

## ListMixin._assign_extended_slice {doc}
Assign an extended slice by re-assigning individual items

## ListMixin._assign_extended_slice#if:len(valueList) != len(indexList) {lead}
extended slice, only allow assigning slice of same size

## ListMixin._assign_simple_slice {doc}
Assign a simple slice; Can assign slice of any length
