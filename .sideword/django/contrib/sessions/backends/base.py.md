---
style: plain
---

## VALID_KEY_CHARS {lead}
session_key should not be case sensitive because some backends can store it
on case insensitive file systems.

## CreateError {doc}

    Used internally as a consistent exception type to catch from save (see the
    docstring for SessionBase.save() for details).
    

## UpdateError {doc}

    Occurs if Django tries to update a session that was deleted.
    

## SessionBase {doc}

    Base class for all Session classes.
    

## SessionBase.encode {doc}
Return the given session dictionary serialized and encoded as a string.

## SessionBase.decode#try/except:Exception/pass {lead}
ValueError, unpickling exceptions. If any of these happen, just
return an empty dictionary (an empty session).

## SessionBase._session_cache {lead}
To avoid unnecessary persistent storage accesses, we set up the
internals directly (loading data wastes time, since we are going to
set it to an empty dict anyway).

## SessionBase.is_empty {doc}
Return True when there is no session_key and the session is empty.

## SessionBase._get_new_session_key {doc}
Return session key that isn't being used.

## SessionBase._validate_session_key {doc}

        Key must be truthy and at least 8 characters long. 8 characters is an
        arbitrary lower bound for some minimal key security.
        

## SessionBase._set_session_key {doc}

        Validate session key on assignment. Invalid values will set to None.
        

## SessionBase._get_session {doc}

        Lazily load session from storage (unless "no_load" is True, when only
        an empty dict is stored) and store it in the current instance.
        

## SessionBase.get_expiry_age {doc}
Get the number of seconds until the session expires.

        Optionally, this function accepts `modification` and `expiry` keyword
        arguments specifying the modification and expiry of the session.
        

## SessionBase.get_expiry_age#try~2 {lead}
Make the difference between "expiry=None passed in kwargs" and
"expiry not passed in kwargs", in order to guarantee not to trigger
self.load() when expiry is provided.

## SessionBase.get_expiry_age#if:not expiry {trail}
Checks both None and 0 cases

## SessionBase.get_expiry_date {doc}
Get session the expiry date (as a datetime object).

        Optionally, this function accepts `modification` and `expiry` keyword
        arguments specifying the modification and expiry of the session.
        

## SessionBase.get_expiry_date#try~2 {lead}
Same comment as in get_expiry_age

## SessionBase.set_expiry {doc}

        Set a custom expiration for the session. ``value`` can be an integer,
        a Python ``datetime`` or ``timedelta`` object or ``None``.

        If ``value`` is an integer, the session will expire after that many
        seconds of inactivity. If set to ``0`` then the session will expire on
        browser close.

        If ``value`` is a ``datetime`` or ``timedelta`` object, the session
        will expire at that specific future time.

        If ``value`` is ``None``, the session uses the global session expiry
        policy.
        

## SessionBase.set_expiry#if:value is None/try {lead}
Remove any custom expiration for this session.

## SessionBase.get_expire_at_browser_close {doc}

        Return ``True`` if the session is set to expire when the browser
        closes, and ``False`` if there's an expiry date. Use
        ``get_expiry_date()`` or ``get_expiry_age()`` to find the actual expiry
        date/age, if there is one.
        

## SessionBase.flush {doc}

        Remove the current session data from the database and regenerate the
        key.
        

## SessionBase.cycle_key {doc}

        Create a new session key, while retaining the current session data.
        

## SessionBase.exists {lead}
Methods that child classes must implement.

## SessionBase.exists {doc}

        Return True if the given session_key already exists.
        

## SessionBase.create {doc}

        Create a new session instance. Guaranteed to create a new object with
        a unique key and will have saved the result once (with empty data)
        before the method returns.
        

## SessionBase.save {doc}

        Save the session data. If 'must_create' is True, create a new session
        object (or raise CreateError). Otherwise, only update an existing
        object and don't create one (raise UpdateError if needed).
        

## SessionBase.delete {doc}

        Delete the session data under this key. If the key is None, use the
        current session key value.
        

## SessionBase.load {doc}

        Load the session data and return a dictionary.
        

## SessionBase.clear_expired {doc}

        Remove expired sessions from the session store.

        If this operation isn't possible on a given backend, it should raise
        NotImplementedError. If it isn't necessary, because the backend has
        a built-in expiration mechanism, it should be a no-op.
        
