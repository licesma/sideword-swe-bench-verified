---
style: plain
---

## _AvailableIfDescriptor {doc}
Implements a conditional property using the descriptor protocol.

    Using this class to create a decorator will raise an ``AttributeError``
    if check(self) returns a falsey value. Note that if check raises an error
    this will also result in hasattr returning false.

    See https://docs.python.org/3/howto/descriptor.html for an explanation of
    descriptors.
    

## _AvailableIfDescriptor.__init__#call:update_wrapper {lead}
update the docstring of the descriptor

## _AvailableIfDescriptor.__get__#if:obj is not None/if:not self.check(obj) {lead}
delegate only on instances, not the classes.
this is to allow access to the docstrings.

## _AvailableIfDescriptor.__get__.out#decorator:wraps {lead}
This makes it possible to use the decorated method as an unbound method,
for instance when monkeypatching.
