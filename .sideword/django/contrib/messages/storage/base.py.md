---
style: plain
---

## Message {doc}

    Represents an actual message that can be stored in any of the supported
    storage classes (typically session- or cookie-based) and rendered in a view
    or template.
    

## Message._prepare {doc}

        Prepares the message for serialization by forcing the ``message``
        and ``extra_tags`` to unicode in case they are lazy translations.

        Known "safe" types (None, int, etc.) are not converted (see Django's
        ``force_text`` implementation for details).
        

## BaseStorage {doc}

    This is the base backend for temporary message storage.

    This is not a complete class; to be a usable storage backend, it must be
    subclassed and the two methods ``_get`` and ``_store`` overridden.
    

## BaseStorage._loaded_messages {doc}

        Returns a list of loaded messages, retrieving them first if they have
        not been loaded yet.
        

## BaseStorage._get {doc}

        Retrieves a list of stored messages. Returns a tuple of the messages
        and a flag indicating whether or not all the messages originally
        intended to be stored in this storage were, in fact, stored and
        retrieved; e.g., ``(messages, all_retrieved)``.

        **This method must be implemented by a subclass.**

        If it is possible to tell if the backend was not used (as opposed to
        just containing no messages) then ``None`` should be returned in
        place of ``messages``.
        

## BaseStorage._store {doc}

        Stores a list of messages, returning a list of any messages which could
        not be stored.

        One type of object must be able to be stored, ``Message``.

        **This method must be implemented by a subclass.**
        

## BaseStorage._prepare_messages {doc}

        Prepares a list of messages for storage.
        

## BaseStorage.update {doc}

        Stores all unread messages.

        If the backend has yet to be iterated, previously stored messages will
        be stored again. Otherwise, only messages added after the last
        iteration will be stored.
        

## BaseStorage.add {doc}

        Queues a message to be stored.

        The message is only queued if it contained something and its level is
        not less than the recording level (``self.level``).
        

## BaseStorage.add#assign:level {lead}
Check that the message level is not less than the recording level.

## BaseStorage.add#assign:self.added_new {lead}
Add the message.

## BaseStorage._get_level {doc}

        Returns the minimum recorded level.

        The default level is the ``MESSAGE_LEVEL`` setting. If this is
        not found, the ``INFO`` level is used.
        

## BaseStorage._set_level {doc}

        Sets a custom minimum recorded level.

        If set to ``None``, the default level will be used (see the
        ``_get_level`` method).
        
