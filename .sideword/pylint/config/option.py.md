---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## _validate {doc}
Return a validated value for an option according to its type.

    optional argument name is only used for error message formatting
    

## Option.__init__#call:warnings.warn {lead}
TODO: 3.0: Remove deprecated class

## Option.process#assign:value {lead}
First, convert the value(s) to the right type.  Howl if any
value(s) are bogus.

## Option.process#return {lead}
And then take whatever action is expected of us.
This is a separate method to make life easier for
subclasses to add new actions.
