---
style: plain
---

## <module> {doc}
Singleton mechanism

## SingletonRegistry.__call__ {lead}
Also allow things like S(5)

## SingletonRegistry._classes_to_install {post}
Dict of classes that have been registered, but that have not have been
installed as an attribute of this SingletonRegistry.
Installation automatically happens at the first attempt to access the
attribute.
The purpose of this is to allow registration during class
initialization during import, but not trigger object creation until
actual use (which should not happen until after all imports are
finished).

## SingletonRegistry.register#if:hasattr(self, cls.__name__) {lead}
Make sure a duplicate class overwrites the old one

## SingletonRegistry.__getattr__ {doc}
Python calls __getattr__ if no attribute of that name was installed
        yet.

        Explanation
        ===========

        This __getattr__ checks whether a class with the requested name was
        already registered but not installed; if no, raises an AttributeError.
        Otherwise, retrieves the class, calculates its singleton value, installs
        it as an attribute of the given name, and unregisters the class.

## Singleton.__call__#if:self not in Singleton._instances {lead}
Called when application code says SomeClass(), where SomeClass is a
class of which Singleton is the metaclas.
__call__ is invoked first, before __new__() and __init__().

## Singleton.__call__#if:self not in Singleton._instances/assign:Singleton._instances[self]/arg:*args {post}
Invokes the standard constructor of SomeClass.

## Singleton.__call__.__getnewargs__ {lead}
Inject pickling support.
