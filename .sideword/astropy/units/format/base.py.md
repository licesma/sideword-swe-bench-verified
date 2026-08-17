---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## Base {doc}

    The abstract base class of all unit formats.
    

## Base.__new__#return {lead}
This __new__ is to make it clear that there is no reason to
instantiate a Formatter--if you try to you'll just get back the
class

## Base.__init_subclass__#if:'name' not in cls.__dict__ {lead}
Keep a registry of all formats.  Key by the class name unless a name
is explicitly set (i.e., one *not* inherited from a superclass).

## Base.parse {doc}

        Convert a string to a unit object.
        

## Base.to_string {doc}

        Convert a unit object to a string.
        
