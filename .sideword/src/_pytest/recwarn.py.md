---
style: plain
---

## <module> {doc}
Record warnings during test function execution.

## recwarn {doc}
Return a :class:`WarningsRecorder` instance that records all warnings emitted by test functions.

    See https://docs.python.org/library/how-to/capture-warnings.html for information
    on warning categories.
    

## WarningsRecorder {doc}
A context manager to record raised warnings.

    Each recorded warning is an instance of :class:`warnings.WarningMessage`.

    Adapted from `warnings.catch_warnings`.

    .. note::
        ``DeprecationWarning`` and ``PendingDeprecationWarning`` are treated
        differently; see :ref:`ensuring_function_triggers`.

    

## WarningsRecorder.__init__#call:super().__init__ {lead}
Type ignored due to the way typeshed handles warnings.catch_warnings.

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

## WarningsRecorder.__enter__ {lead}
Type ignored because it doesn't exactly warnings.catch_warnings.__enter__
-- it returns a List but we only emulate one.

## WarningsRecorder.__enter__#assert:_list is not None {lead}
record=True means it's None.

## WarningsRecorder.__exit__#assign:self._entered {lead}
Built-in catch_warnings does not reset entered state so we do it
manually here for this context manager to become reusable.

## WarningsChecker.__exit__#if:exc_type is None and exc_val is None and exc_tb is None {lead}
only check if we're not currently handling an exception
