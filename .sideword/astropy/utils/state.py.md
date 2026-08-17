---
style: plain
---

## <module> {doc}

A simple class to manage a piece of global science state.  See
:ref:`astropy:config-developer` for more details.


## _ScienceStateContext.__repr__#assign:value_repr, lb, _ {lead}
Ensure we have a single-line repr, just in case our
value is not something simple like a string.

## ScienceState {doc}

    Science state subclasses are used to manage global items that can
    affect science results.  Subclasses will generally override
    `validate` to convert from any of the acceptable inputs (such as
    strings) to the appropriate internal objects, and set an initial
    value to the ``_value`` member so it has a default.

    Examples
    --------

    ::

        class MyState(ScienceState):
            @classmethod
            def validate(cls, value):
                if value not in ('A', 'B', 'C'):
                    raise ValueError("Must be one of A, B, C")
                return value
    

## ScienceState.get {doc}

        Get the current science state value.
        

## ScienceState.set {doc}
Set the current science state value.

## ScienceState.set#assign:ctx {lead}
Create context with current value

## ScienceState.set#assign:value {lead}
Set new value

## ScienceState.set#return {lead}
Return context manager

## ScienceState.validate {doc}

        Validate the value and convert it to its native type, if
        necessary.
        
