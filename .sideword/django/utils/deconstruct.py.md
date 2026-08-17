---
style: plain
---

## deconstructible {doc}

    Class decorator that allow the decorated class to be serialized
    by the migrations subsystem.

    Accepts an optional kwarg `path` to specify the import path.
    

## deconstructible.decorator.__new__#assign:obj {lead}
We capture the arguments to make returning them trivial

## deconstructible.decorator.deconstruct {doc}

            Returns a 3-tuple of class import path, positional arguments,
            and keyword arguments.
            

## deconstructible.decorator.deconstruct#if:path {lead}
Python 2/fallback version

## deconstructible.decorator.deconstruct#assign:module {lead}
Make sure it's actually there and not an inner class
