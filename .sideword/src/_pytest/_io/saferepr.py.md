---
style: sphinx
---

## SafeRepr {doc}

    repr.Repr that limits the resulting size of repr() and includes
    information on exceptions raised during the call.
    

## SafeRepr.__init__ {doc}

        :param maxsize:
            If not None, will truncate the resulting repr to that specific size, using ellipsis
            somewhere in the middle to hide the extra text.
            If None, will not impose any size limits on the returning repr.
        

## SafeRepr.maxstring {lead}
``maxstring`` is used by the superclass, and needs to be an int; using a
very large number in case maxsize is None, meaning we want to disable
truncation.

## safeformat {doc}
Return a pretty printed string for the given object.

    Failing __repr__ functions of user instances will be represented
    with a short exception info.
    

## DEFAULT_REPR_MAX_SIZE {lead}
Maximum size of overall repr of objects to display during assertion errors.

## saferepr {doc}
Return a size-limited safe repr-string for the given object.

    Failing __repr__ functions of user instances will be represented
    with a short exception info and 'saferepr' generally takes
    care to never raise exceptions itself.

    This function is a wrapper around the Repr/reprlib functionality of the
    stdlib.
    

## saferepr_unlimited {doc}
Return an unlimited-size safe repr-string for the given object.

    As with saferepr, failing __repr__ functions of user instances
    will be represented with a short exception info.

    This function is a wrapper around simple repr.

    Note: a cleaner solution would be to alter ``saferepr``this way
    when maxsize=None, but that might affect some other code.
    

## AlwaysDispatchingPrettyPrinter {doc}
PrettyPrinter that always dispatches (regardless of width).

## AlwaysDispatchingPrettyPrinter._format#assign:p {lead}
Type ignored because _dispatch is private.

## AlwaysDispatchingPrettyPrinter._format#if:objid in context or p is None/call:super()._format {lead}
Type ignored because _format is private.
