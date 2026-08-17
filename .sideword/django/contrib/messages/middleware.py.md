---
style: plain
---

## MessageMiddleware {doc}

    Middleware that handles temporary messages.
    

## MessageMiddleware.process_response {doc}

        Update the storage backend (i.e., save the messages).

        Raise ValueError if not all messages could be stored and DEBUG is True.
        

## MessageMiddleware.process_response#if:hasattr(request, '_messages') {lead}
A higher middleware layer may return a request which does not contain
messages storage, so make no assumption that it will be there.
