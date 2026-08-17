---
style: plain
---

## SessionStore.load {doc}

        We load the data from the key itself instead of fetching from
        some external data store. Opposite of _get_session_key(),
        raises BadSignature if signature fails.
        

## SessionStore.load#try/return/arg:max_age {lead}
This doesn't handle non-default expiry dates, see #19201

## SessionStore.load#try/except:Exception/call:self.create {lead}
BadSignature, ValueError, or unpickling exceptions. If any of
these happen, reset the session.

## SessionStore.create {doc}

        To create a new key, we simply make sure that the modified flag is set
        so that the cookie is set on the client for the current request.
        

## SessionStore.save {doc}

        To save, we get the session key as a securely signed string and then
        set the modified flag so that the cookie is set on the client for the
        current request.
        

## SessionStore.exists {doc}

        This method makes sense when you're talking to a shared resource, but
        it doesn't matter when you're storing the information in the client's
        cookie.
        

## SessionStore.delete {doc}

        To delete, we clear the session key and the underlying data structure
        and set the modified flag so that the cookie is set on the client for
        the current request.
        

## SessionStore.cycle_key {doc}

        Keeps the same data but with a new key.  To do this, we just have to
        call ``save()`` and it will automatically save a cookie with a new key
        at the end of the request.
        

## SessionStore._get_session_key {doc}

        Most session backends don't need to override this method, but we do,
        because instead of generating a random string, we want to actually
        generate a secure url-safe Base64-encoded string of data as our
        session key.
        
