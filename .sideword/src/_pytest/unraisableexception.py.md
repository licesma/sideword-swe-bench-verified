---
style: plain
---

## catch_unraisable_exception {lead}
Copied from cpython/Lib/test/support/__init__.py, with modifications.

## catch_unraisable_exception {doc}
Context manager catching unraisable exception using sys.unraisablehook.

    Storing the exception value (cm.unraisable.exc_value) creates a reference
    cycle. The reference cycle is broken explicitly when the context manager
    exits.

    Storing the object (cm.unraisable.object) can resurrect it if it is set to
    an object which is being finalized. Exiting the context manager clears the
    stored object.

    Usage:
        with catch_unraisable_exception() as cm:
            # code creating an "unraisable exception"
            ...
            # check the unraisable exception: use cm.unraisable
            ...
        # cm.unraisable attribute no longer exists at this point
        # (to break a reference cycle)
    

## catch_unraisable_exception._hook#assign:self.unraisable {lead}
Storing unraisable.object can resurrect an object which is being
finalized. Storing unraisable.exc_value creates a reference cycle.
