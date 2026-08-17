---
style: plain
---

## <module> {doc}
 recording warnings during test function execution. 

## recwarn {doc}
Return a :class:`WarningsRecorder` instance that records all warnings emitted by test functions.

    See http://docs.python.org/library/warnings.html for information
    on warning categories.
    

## WarningsRecorder {doc}
A context manager to record raised warnings.

    Adapted from `warnings.catch_warnings`.
    

## WarningsRecorder.list {doc}
The list of recorded warnings.

## WarningsRecorder.__getitem__ {doc}
Get a recorded warning by index.

## WarningsRecorder.__iter__ {doc}
Iterate through the recorded warnings.

## WarningsRecorder.__len__ {doc}
The number of recorded warnings.

## WarningsRecorder.pop {doc}
Pop the first recorded warning, raise exception if not exists.

## WarningsRecorder.clear {doc}
Clear the list of recorded warnings.

## WarningsRecorder.__enter__#if:six.PY2 {lead}
python3 keeps track of a "filter version", when the filters are
updated previously seen warnings can be re-warned.  python2 has no
concept of this so we must reset the warnings registry manually.
trivial patching of `warnings.warn` seems to be enough somehow?

## WarningsRecorder.__enter__.warn#if:isinstance(message, Warning) {lead}
duplicate the stdlib logic due to
bad handing in the c version of warnings

## WarningsRecorder.__enter__.warn#if:category is None {lead}
Check category argument

## WarningsRecorder.__enter__.warn#assign:f_globals {lead}
emulate resetting the warn registry

## WarningsRecorder.__exit__#if:six.PY2 {lead}
see above where `self._saved_warn` is assigned

## WarningsRecorder.__exit__#assign:self._entered {lead}
Built-in catch_warnings does not reset entered state so we do it
manually here for this context manager to become reusable.

## WarningsChecker.__exit__#if:all(a is None for a in exc_info) {lead}
only check if we're not currently handling an exception
