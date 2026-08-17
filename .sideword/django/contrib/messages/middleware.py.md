---
style: plain
---

## MessageMiddleware {doc}

    Middleware that handles temporary messages.
    

## MessageMiddleware.process_response {doc}

        Updates the storage backend (i.e., saves the messages).

        If not all messages could not be stored and ``DEBUG`` is ``True``, a
        ``ValueError`` is raised.
        

## MessageMiddleware.process_response#if:hasattr(request, '_messages') {lead}
A higher middleware layer may return a request which does not contain
messages storage, so make no assumption that it will be there.
