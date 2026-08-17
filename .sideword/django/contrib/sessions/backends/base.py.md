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
Returns the given session dictionary serialized and encoded as a string.

## SessionBase.decode#try/assign:hash, serialized {lead}
could produce ValueError if there is no ':'

## SessionBase.decode#try/except:Exception/if:isinstance(e, SuspiciousOperation) {lead}
ValueError, SuspiciousOperation, unpickling exceptions. If any of
these happen, just return an empty dictionary (an empty session).

## SessionBase._session_cache {lead}
To avoid unnecessary persistent storage accesses, we set up the
internals directly (loading data wastes time, since we are going to
set it to an empty dict anyway).

## SessionBase.is_empty {doc}
Returns True when there is no session_key and the session is empty

## SessionBase._get_new_session_key {doc}
Returns session key that isn't being used.

## SessionBase._validate_session_key {doc}

        Key must be truthy and at least 8 characters long. 8 characters is an
        arbitrary lower bound for some minimal key security.
        

## SessionBase._set_session_key {doc}

        Validate session key on assignment. Invalid values will set to None.
        

## SessionBase._get_session {doc}

        Lazily loads session from storage (unless "no_load" is True, when only
        an empty dict is stored) and stores it in the current instance.
        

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

## SessionBase.get_expiry_date#if:not expiry {trail}
Checks both None and 0 cases

## SessionBase.set_expiry {doc}

        Sets a custom expiration for the session. ``value`` can be an integer,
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

        Returns ``True`` if the session is set to expire when the browser
        closes, and ``False`` if there's an expiry date. Use
        ``get_expiry_date()`` or ``get_expiry_age()`` to find the actual expiry
        date/age, if there is one.
        

## SessionBase.flush {doc}

        Removes the current session data from the database and regenerates the
        key.
        

## SessionBase.cycle_key {doc}

        Creates a new session key, while retaining the current session data.
        

## SessionBase.exists {lead}
Methods that child classes must implement.

## SessionBase.exists {doc}

        Returns True if the given session_key already exists.
        

## SessionBase.create {doc}

        Creates a new session instance. Guaranteed to create a new object with
        a unique key and will have saved the result once (with empty data)
        before the method returns.
        

## SessionBase.save {doc}

        Saves the session data. If 'must_create' is True, a new session object
        is created (otherwise a CreateError exception is raised). Otherwise,
        save() only updates an existing object and does not create one
        (an UpdateError is raised).
        

## SessionBase.delete {doc}

        Deletes the session data under this key. If the key is None, the
        current session key value is used.
        

## SessionBase.load {doc}

        Loads the session data and returns a dictionary.
        

## SessionBase.clear_expired {doc}

        Remove expired sessions from the session store.

        If this operation isn't possible on a given backend, it should raise
        NotImplementedError. If it isn't necessary, because the backend has
        a built-in expiration mechanism, it should be a no-op.
        
