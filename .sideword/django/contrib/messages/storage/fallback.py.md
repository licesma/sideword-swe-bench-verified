---
style: plain
---

## FallbackStorage {doc}

    Tries to store all messages in the first backend, storing any unstored
    messages in each subsequent backend backend.
    

## FallbackStorage._get {doc}

        Gets a single list of messages from all storage backends.
        

## FallbackStorage._get#for:storage in self.storages/if:messages is None {lead}
If the backend hasn't been used, no more retrieval is necessary.

## FallbackStorage._get#for:storage in self.storages/if:all_retrieved {lead}
If this storage class contained all the messages, no further
retrieval is necessary

## FallbackStorage._store {doc}

        Stores the messages, returning any unstored messages after trying all
        backends.

        For each storage backend, any messages not stored are passed on to the
        next backend.
        

## FallbackStorage._store#for:storage in self.storages/if:messages/elif:storage in self._used_storages {lead}
Even if there are no more messages, continue iterating to ensure
storages which contained messages are flushed.
