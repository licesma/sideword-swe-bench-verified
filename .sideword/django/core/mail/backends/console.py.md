---
style: plain
---

## <module> {doc}

Email backend that writes messages to console instead of sending them.


## EmailBackend.send_messages {doc}
Write all messages to the stream in a thread-safe way.

## EmailBackend.send_messages#with:self._lock/try/for:message in email_messages/call:self.stream.flush {trail}
flush after each message
