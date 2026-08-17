---
style: numpy
---

## deprecated.__init__ {lead}
Adapted from http://wiki.python.org/moin/PythonDecoratorLibrary,
but with many changes.

## deprecated.__call__ {doc}
Call method

        Parameters
        ----------
        obj : object
        

## deprecated._decorate_class#assign:init {lead}
FIXME: we should probably reset __new__ for full generality

## deprecated._decorate_fun {doc}
Decorate function fun

## _is_deprecated {doc}
Helper to check if func is wraped by our deprecated decorator

## DeprecationDict {doc}
A dict which raises a warning when some keys are looked up

    Note, this does not raise a warning for __contains__ and iteration.

    It also will raise a warning even after the key has been manually set by
    the user.
    

## DeprecationDict.get#try {lead}
dict does not implement it like this, hence it needs to be overridden

## DeprecationDict.add_warning {doc}
Add a warning to be triggered when the specified key is read
