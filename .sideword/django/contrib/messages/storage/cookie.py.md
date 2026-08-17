---
style: plain
---

## MessageEncoder {doc}

    Compactly serialize instances of the ``Message`` class as JSON.
    

## MessageEncoder.default#if:isinstance(obj, Message)/assign:is_safedata {lead}
Using 0/1 here instead of False/True to produce more compact json

## MessageDecoder {doc}

    Decode JSON that includes serialized ``Message`` instances.
    

## CookieStorage {doc}

    Store messages in a cookie.
    

## CookieStorage.max_cookie_size {lead}
uwsgi's default configuration enforces a maximum size of 4kb for all the
HTTP headers. In order to leave some room for other cookies and headers,
restrict the session cookie to 1/2 of 4kb. See #18781.

## CookieStorage._get {doc}

        Retrieve a list of messages from the messages cookie. If the
        not_finished sentinel value is found at the end of the message list,
        remove it and return a result indicating that not all messages were
        retrieved by this storage.
        

## CookieStorage._get#if:messages and not all_retrieved/call:messages.pop {lead}
remove the sentinel value

## CookieStorage._update_cookie {doc}

        Either set the cookie with the encoded data if there is any data to
        store, or delete the cookie.
        

## CookieStorage._store {doc}

        Store the messages to a cookie and return a list of any messages which
        could not be stored.

        If the encoded data is larger than ``max_cookie_size``, remove
        messages until the data fits (these are the messages which are
        returned), and add the not_finished sentinel value to indicate as much.
        

## CookieStorage._store#if:self.max_cookie_size/assign:cookie {lead}
data is going to be stored eventually by SimpleCookie, which
adds its own overhead, which we must account for.

## CookieStorage._store#if:self.max_cookie_size/assign:cookie {trail}
create outside the loop

## CookieStorage._encode {doc}

        Return an encoded version of the messages list which can be stored as
        plain text.

        Since the data will be retrieved from the client-side, the encoded data
        also contains a hash to ensure that the data was not tampered with.
        

## CookieStorage._decode {doc}

        Safely decode an encoded text stream back into a list of messages.

        If the encoded text stream contained an invalid hash or was in an
        invalid format, return None.
        

## CookieStorage._decode#try/except:signing.BadSignature {lead}
RemovedInDjango41Warning: when the deprecation ends, replace with:

except (signing.BadSignature, json.JSONDecodeError):
    pass

## CookieStorage._decode#if:decoded/try {lead}
RemovedInDjango41Warning.

## CookieStorage.used {lead}
Mark the data as used (so it gets removed) since something was wrong
with the data.
