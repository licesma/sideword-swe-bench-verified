---
style: plain
---

## MessageEncoder {doc}

    Compactly serializes instances of the ``Message`` class as JSON.
    

## MessageEncoder.default#if:isinstance(obj, Message)/assign:is_safedata {lead}
Using 0/1 here instead of False/True to produce more compact json

## MessageDecoder {doc}

    Decodes JSON that includes serialized ``Message`` instances.
    

## MessageDecoder.process_messages#if:isinstance(obj, list) and obj/if:obj[0] == MessageEncoder.message_key/if:len(obj) == 3/return {lead}
Compatibility with previously-encoded messages

## CookieStorage {doc}

    Stores messages in a cookie.
    

## CookieStorage.max_cookie_size {lead}
uwsgi's default configuration enforces a maximum size of 4kb for all the
HTTP headers. In order to leave some room for other cookies and headers,
restrict the session cookie to 1/2 of 4kb. See #18781.

## CookieStorage._get {doc}

        Retrieves a list of messages from the messages cookie.  If the
        not_finished sentinel value is found at the end of the message list,
        remove it and return a result indicating that not all messages were
        retrieved by this storage.
        

## CookieStorage._get#if:messages and not all_retrieved/call:messages.pop {lead}
remove the sentinel value

## CookieStorage._update_cookie {doc}

        Either sets the cookie with the encoded data if there is any data to
        store, or deletes the cookie.
        

## CookieStorage._store {doc}

        Stores the messages to a cookie, returning a list of any messages which
        could not be stored.

        If the encoded data is larger than ``max_cookie_size``, removes
        messages until the data fits (these are the messages which are
        returned), and add the not_finished sentinel value to indicate as much.
        

## CookieStorage._store#if:self.max_cookie_size/assign:cookie {lead}
data is going to be stored eventually by SimpleCookie, which
adds its own overhead, which we must account for.

## CookieStorage._store#if:self.max_cookie_size/assign:cookie {trail}
create outside the loop

## CookieStorage._hash {doc}

        Creates an HMAC/SHA1 hash based on the value and the project setting's
        SECRET_KEY, modified to make it unique for the present purpose.
        

## CookieStorage._encode {doc}

        Returns an encoded version of the messages list which can be stored as
        plain text.

        Since the data will be retrieved from the client-side, the encoded data
        also contains a hash to ensure that the data was not tampered with.
        

## CookieStorage._decode {doc}

        Safely decodes an encoded text stream back into a list of messages.

        If the encoded text stream contained an invalid hash or was in an
        invalid format, ``None`` is returned.
        

## CookieStorage._decode#if:len(bits) == 2/if:constant_time_compare(hash, self._hash(value))/try/return {lead}
If we get here (and the JSON decode works), everything is
good. In any other case, drop back and return None.

## CookieStorage.used {lead}
Mark the data as used (so it gets removed) since something was wrong
with the data.
