---
style: plain
---

## <module> {doc}

Backend for test environment.


## EmailBackend {doc}

    An email backend for use during test sessions.

    The test connection stores email messages in a dummy outbox,
    rather than sending them out on the wire.

    The dummy outbox is accessible through the outbox instance attribute.
    

## EmailBackend.send_messages {doc}
Redirect messages to the dummy outbox

## EmailBackend.send_messages#for:message in messages {trail}
.message() triggers header validation
