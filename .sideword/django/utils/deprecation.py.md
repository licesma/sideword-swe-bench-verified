---
style: plain
---

## RenameMethodsBase {doc}

    Handles the deprecation paths when renaming a method.

    It does the following:
        1) Define the new method if missing and complain about it.
        2) Define the old method if missing.
        3) Complain whenever an old method is called.

    See #15363 for more details.
    

## RenameMethodsBase.__new__#for:base in inspect.getmro(new_class)/for:renamed_method in cls.renamed_methods/if:not new_method and old_method {lead}
Define the new method if missing and complain about it

## RenameMethodsBase.__new__#for:base in inspect.getmro(new_class)/for:renamed_method in cls.renamed_methods/if:not old_method and new_method {lead}
Define the old method as a wrapped call to the new method.

## CallableBool {doc}

    An boolean-like object that is also callable for backwards compatibility.
    

## CallableBool.__nonzero__ {trail}
Python 2 compatibility
