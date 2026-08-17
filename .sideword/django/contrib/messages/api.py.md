---
style: plain
---

## add_message {doc}

    Attempts to add a message to the request using the 'messages' app.
    

## get_messages {doc}

    Returns the message storage on the request if it exists, otherwise returns
    an empty list.
    

## get_level {doc}

    Returns the minimum level of messages to be recorded.

    The default level is the ``MESSAGE_LEVEL`` setting. If this is not found,
    the ``INFO`` level is used.
    

## set_level {doc}

    Sets the minimum level of messages to be recorded, returning ``True`` if
    the level was recorded successfully.

    If set to ``None``, the default level will be used (see the ``get_level``
    method).
    

## debug {doc}

    Adds a message with the ``DEBUG`` level.
    

## info {doc}

    Adds a message with the ``INFO`` level.
    

## success {doc}

    Adds a message with the ``SUCCESS`` level.
    

## warning {doc}

    Adds a message with the ``WARNING`` level.
    

## error {doc}

    Adds a message with the ``ERROR`` level.
    
