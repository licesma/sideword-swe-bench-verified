---
style: numpy
---

## MDNotImplementedError {doc}
 A NotImplementedError for multiple dispatch 

## ambiguity_warn {lead}
\## Functions for on_ambiguity

## ambiguity_warn {doc}
 Raise warning when ambiguity is detected

    Parameters
    ----------
    dispatcher : Dispatcher
        The dispatcher on which the ambiguity was detected
    ambiguities : set
        Set of type signature pairs that are ambiguous within this dispatcher

    See Also:
        Dispatcher.add
        warning_text
    

## RaiseNotImplementedError {doc}
Raise ``NotImplementedError`` when called.

## ambiguity_register_error_ignore_dup {doc}

    If super signature for ambiguous types is duplicate types, ignore it.
    Else, register instance of ``RaiseNotImplementedError`` for ambiguous types.

    Parameters
    ----------
    dispatcher : Dispatcher
        The dispatcher on which the ambiguity was detected
    ambiguities : set
        Set of type signature pairs that are ambiguous within this dispatcher

    See Also:
        Dispatcher.add
        ambiguity_warn
    

## _unresolved_dispatchers {lead}
\##

## Dispatcher.get_func_annotations {doc}
 Get annotations of function positional parameters
        

## Dispatcher.add#if:not signature {lead}
Handle annotations

## Dispatcher.add#if:any(isinstance(typ, tuple) for typ in signature) {lead}
Handle union types

## Dispatcher.__call__#try~2/except:MDNotImplementedError/call:next/arg:funcs {trail}
burn first

## Dispatcher.resolve {doc}
 Deterimine appropriate implementation for this type signature

        .. deprecated:: 0.4.4
            Use ``dispatch(*types)`` instead
        

## Dispatcher.help {doc}
 Print docstring for the function corresponding to inputs 

## Dispatcher.source {doc}
 Print source code for the function corresponding to inputs 

## MethodDispatcher {doc}
 Dispatch methods based on type signature

    See Also:
        Dispatcher
    

## warning_text {doc}
 The text for ambiguity warnings 
