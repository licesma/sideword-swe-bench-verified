---
style: plain
---

## _call_and_format_exception#try/return {lead}
Try the vanilla repr and make sure that the result is a string

## SafeRepr {doc}
subclass of repr.Repr that limits the resulting size of repr()
    and includes information on exceptions raised during the call.
    

## SafeRepr.repr_unicode.repr {lead}
Strictly speaking wrong on narrow builds

## safeformat {doc}
return a pretty printed string for the given object.
    Failing __repr__ functions of user instances will be represented
    with a short exception info.
    

## saferepr {doc}
return a size-limited safe repr-string for the given object.
    Failing __repr__ functions of user instances will be represented
    with a short exception info and 'saferepr' generally takes
    care to never raise exceptions itself.  This function is a wrapper
    around the Repr/reprlib functionality of the standard 2.6 lib.
    

## saferepr#assign:srepr {lead}
review exception handling
