---
style: plain
---

## <module> {doc}

Exceptions


## <module>#import:._compat {lead}
Author: Gael Varoquaux < gael dot varoquaux at normalesup dot org >
Copyright: 2010, Gael Varoquaux
License: BSD 3 clause

## JoblibException {doc}
A simple exception with an error message that you can get to.

## JoblibException.__init__#call:Exception.__init__ {lead}
We need to implement __init__ so that it is picked in the
multiple heritance hierarchy in the class created in
_mk_exception. Note: in Python 2, if you implement __init__
in your exception class you need to set .args correctly,
otherwise you can dump an exception instance with pickle but
not load it (at load time an empty .args will be passed to
the constructor). Also we want to be explicit and not use
'super' here. Using 'super' can cause a sibling class method
to be called and we have no control the sibling class method
constructor signature in the exception returned by
_mk_exception.

## TransportableException {doc}
An exception containing all the info to wrap an original
        exception and recreate it.
    

## TransportableException.__init__#call:JoblibException.__init__ {lead}
The next line set the .args correctly. This is needed to
make the exception loadable with pickle

## TransportableException.unwrap#assign:exception_type {lead}
Unwrap the exception to a JoblibException

## WorkerInterrupt {doc}
 An exception that is not KeyboardInterrupt to allow subprocesses
        to be interrupted.
    

## _mk_exception#if:issubclass(exception, JoblibException)/return {lead}
No need to wrap recursively JoblibException

## _mk_exception#if:name is None {lead}
Create an exception inheriting from both JoblibException
and that exception

## _mk_exception#if:this_name in _exception_mapping/assign:this_exception {lead}
Avoid creating twice the same exception

## _mk_exception#if:this_name in _exception_mapping/else/if:exception is Exception/return {lead}
JoblibException is already a subclass of Exception. No
need to use multiple inheritance

## _mk_exception#if:this_name in _exception_mapping/else/try/except:TypeError/assign:this_exception {lead}
This happens if "Cannot create a consistent method
resolution order", e.g. because 'exception' is a
subclass of JoblibException or 'exception' is not an
acceptable base class

## <module>#call:locals().update {lead}
Updating module locals so that the exceptions pickle right. AFAIK this
works only at module-creation time
