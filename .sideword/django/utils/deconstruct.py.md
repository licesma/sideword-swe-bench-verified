---
style: plain
---

## deconstructible {doc}

    Class decorator that allows the decorated class to be serialized
    by the migrations subsystem.

    The `path` kwarg specifies the import path.
    

## deconstructible.decorator.__new__#assign:obj {lead}
We capture the arguments to make returning them trivial

## deconstructible.decorator.deconstruct {doc}

            Return a 3-tuple of class import path, positional arguments,
            and keyword arguments.
            

## deconstructible.decorator.deconstruct#if:path {lead}
Fallback version

## deconstructible.decorator.deconstruct#assign:module {lead}
Make sure it's actually there and not an inner class
