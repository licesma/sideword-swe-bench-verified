---
style: plain
---

## GEOSContextHandle {doc}

    Python object representing a GEOS context handle.
    

## GEOSContextHandle.ptr {lead}
Initializing the context handler for this thread with
the notice and error handler.

## GEOSContext {lead}
Defining a thread-local object and creating an instance
to hold a reference to GEOSContextHandle for this thread.

## GEOSFunc {doc}

    Class that serves as a wrapper for GEOS C Functions, and will
    use thread-safe function variants when available.
    

## GEOSFunc.cfunc {lead}
GEOS thread-safe function signatures end with '_r', and
take an additional context handle parameter.

## GEOSFunc.thread_context {lead}
Create a reference here to thread_context so it's not
garbage-collected before an attempt to call this object.

## GEOSFunc.__init__#try/except:AttributeError/assign:self.cfunc {lead}
Otherwise, use usual function.

## GEOSFunc.__call__#if:self.threaded/if:not self.thread_context.handle {lead}
If a context handle does not exist for this thread, initialize one.

## GEOSFunc.__call__#if:self.threaded/return {lead}
Call the threaded GEOS routine with pointer of the context handle
as the first argument.

## GEOSFunc._get_argtypes {lead}
argtypes property

## GEOSFunc._get_restype {lead}
restype property

## GEOSFunc._get_errcheck {lead}
errcheck property
