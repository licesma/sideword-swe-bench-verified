---
style: plain
---

## GEOSContextHandle {doc}
Represent a GEOS context handle.

## GEOSContextHandle.ptr {lead}
Initializing the context handler for this thread with
the notice and error handler.

## GEOSContext {lead}
Defining a thread-local object and creating an instance
to hold a reference to GEOSContextHandle for this thread.

## GEOSFunc {doc}

    Serve as a wrapper for GEOS C Functions. Use thread-safe function
    variants when available.
    

## GEOSFunc.cfunc {lead}
GEOS thread-safe function signatures end with '_r' and take an
additional context handle parameter.

## GEOSFunc.thread_context {lead}
Create a reference to thread_context so it's not garbage-collected
before an attempt to call this object.

## GEOSFunc.__call__#assign:self.thread_context.handle {lead}
Create a context handle if one doesn't exist for this thread.

## GEOSFunc.__call__#return {lead}
Call the threaded GEOS routine with the pointer of the context handle
as the first argument.

## GEOSFunc._get_argtypes {lead}
argtypes property

## GEOSFunc._get_restype {lead}
restype property

## GEOSFunc._get_errcheck {lead}
errcheck property
