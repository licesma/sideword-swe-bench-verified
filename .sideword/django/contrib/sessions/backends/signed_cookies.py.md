---
style: plain
---

## SessionStore.load {doc}

        Load the data from the key itself instead of fetching from some
        external data store. Opposite of _get_session_key(), raise BadSignature
        if signature fails.
        

## SessionStore.load#try/return/arg:max_age {lead}
This doesn't handle non-default expiry dates, see #19201

## SessionStore.load#try/except:Exception/call:self.create {lead}
BadSignature, ValueError, or unpickling exceptions. If any of
these happen, reset the session.

## SessionStore.create {doc}

        To create a new key, set the modified flag so that the cookie is set
        on the client for the current request.
        

## SessionStore.save {doc}

        To save, get the session key as a securely signed string and then set
        the modified flag so that the cookie is set on the client for the
        current request.
        

## SessionStore.exists {doc}

        This method makes sense when you're talking to a shared resource, but
        it doesn't matter when you're storing the information in the client's
        cookie.
        

## SessionStore.delete {doc}

        To delete, clear the session key and the underlying data structure
        and set the modified flag so that the cookie is set on the client for
        the current request.
        

## SessionStore.cycle_key {doc}

        Keep the same data but with a new key. Call save() and it will
        automatically save a cookie with a new key at the end of the request.
        

## SessionStore._get_session_key {doc}

        Instead of generating a random string, generate a secure url-safe
        base64-encoded string of data as our session key.
        
