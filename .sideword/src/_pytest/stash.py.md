---
style: plain
---

## StashKey {doc}
``StashKey`` is an object used as a key to a :class:`Stash`.

    A ``StashKey`` is associated with the type ``T`` of the value of the key.

    A ``StashKey`` is unique and cannot conflict with another key.
    

## Stash {doc}
``Stash`` is a type-safe heterogeneous mutable mapping that
    allows keys and value types to be defined separately from
    where it (the ``Stash``) is created.

    Usually you will be given an object which has a ``Stash``, for example
    :class:`~pytest.Config` or a :class:`~_pytest.nodes.Node`:

    .. code-block:: python

        stash: Stash = some_object.stash

    If a module or plugin wants to store data in this ``Stash``, it creates
    :class:`StashKey`\s for its keys (at the module level):

    .. code-block:: python

        # At the top-level of the module
        some_str_key = StashKey[str]()
        some_bool_key = StashKey[bool]()

    To store information:

    .. code-block:: python

        # Value type must match the key.
        stash[some_str_key] = "value"
        stash[some_bool_key] = True

    To retrieve the information:

    .. code-block:: python

        # The static type of some_str is str.
        some_str = stash[some_str_key]
        # The static type of some_bool is bool.
        some_bool = stash[some_bool_key]
    

## Stash.__setitem__ {doc}
Set a value for key.

## Stash.__getitem__ {doc}
Get the value for key.

        Raises ``KeyError`` if the key wasn't set before.
        

## Stash.get {doc}
Get the value for key, or return default if the key wasn't set
        before.

## Stash.setdefault {doc}
Return the value of key if already set, otherwise set the value
        of key to default and return default.

## Stash.__delitem__ {doc}
Delete the value for key.

        Raises ``KeyError`` if the key wasn't set before.
        

## Stash.__contains__ {doc}
Return whether key was set.

## Stash.__len__ {doc}
Return how many items exist in the stash.
