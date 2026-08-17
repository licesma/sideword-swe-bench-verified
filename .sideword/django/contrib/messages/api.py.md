---
style: plain
---

## add_message {doc}

    Attempt to add a message to the request using the 'messages' app.
    

## get_messages {doc}

    Return the message storage on the request if it exists, otherwise return
    an empty list.
    

## get_level {doc}

    Return the minimum level of messages to be recorded.

    The default level is the ``MESSAGE_LEVEL`` setting. If this is not found,
    use the ``INFO`` level.
    

## set_level {doc}

    Set the minimum level of messages to be recorded, and return ``True`` if
    the level was recorded successfully.

    If set to ``None``, use the default level (see the get_level() function).
    

## debug {doc}
Add a message with the ``DEBUG`` level.

## info {doc}
Add a message with the ``INFO`` level.

## success {doc}
Add a message with the ``SUCCESS`` level.

## warning {doc}
Add a message with the ``WARNING`` level.

## error {doc}
Add a message with the ``ERROR`` level.
