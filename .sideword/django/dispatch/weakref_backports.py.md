---
style: plain
---

## <module> {doc}

weakref_backports is a partial backport of the weakref module for python
versions below 3.4.

Copyright (C) 2013 Python Software Foundation, see LICENSE.python for details.

The following changes were made to the original sources during backporting:

 * Added `self` to `super` calls.
 * Removed `from None` when raising exceptions.



## WeakMethod {doc}

    A custom `weakref.ref` subclass which simulates a weak reference to
    a bound method, working around the lifetime problem of bound methods.
    

## WeakMethod.__new__._cb#assign:self {lead}
The self-weakref trick is needed to avoid creating a reference
cycle.
