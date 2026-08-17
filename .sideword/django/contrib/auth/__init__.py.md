---
style: plain
---

## _clean_credentials {doc}

    Clean a dictionary of credentials of potentially sensitive info before
    sending to less secure functions.

    Not comprehensive - intended for user_login_failed signal
    

## _get_user_session_key#return {lead}
This value in the session is always serialized to a string, so we need
to convert it back to Python whenever we access it.

## authenticate {doc}

    If the given credentials are valid, return a User object.
    

## authenticate#for:backend, backend_path in _get_backends(return_tuples=True)/try~1/except:TypeError/continue {lead}
This backend doesn't accept these credentials as arguments. Try the next one.

## authenticate#for:backend, backend_path in _get_backends(return_tuples=True)/try~2/except:PermissionDenied/break {lead}
This backend says to stop in our tracks - this user should not be allowed in at all.

## authenticate#for:backend, backend_path in _get_backends(return_tuples=True)/assign:user.backend {lead}
Annotate the user object with the path of the backend.

## authenticate#call:user_login_failed.send {lead}
The credentials supplied are invalid to all backends, fire signal

## login {doc}

    Persist a user id and a backend in the request. This way a user doesn't
    have to reauthenticate on every request. Note that data set during
    the anonymous session is retained when the user logs in.
    

## login#if:SESSION_KEY in request.session/if:_get_user_session_key(request) != user.pk or ( session_auth_hash and not constant_time_compare(request.session.get(HASH_SESSION_KEY, ''), session_auth_hash))/call:request.session.flush {lead}
To avoid reusing another user's session, create a new, empty
session if the existing session corresponds to a different
authenticated user.

## logout {doc}

    Remove the authenticated user's ID from the request and flush their session
    data.
    

## logout#assign:user {lead}
Dispatch the signal before the user is logged out so the receivers have a
chance to find out *who* logged out.

## get_user_model {doc}

    Return the User model that is active in this project.
    

## get_user {doc}

    Return the user model instance associated with the given request session.
    If no user is retrieved, return an instance of `AnonymousUser`.
    

## get_user#try/else/if:backend_path in settings.AUTHENTICATION_BACKENDS/if:hasattr(user, 'get_session_auth_hash') {lead}
Verify the session

## get_permission_codename {doc}

    Return the codename of the permission for the specified action.
    

## update_session_auth_hash {doc}

    Updating a user's password logs out all sessions for the user.

    Take the current request and the updated user object from which the new
    session hash will be derived and update the session hash appropriately to
    prevent a password change from logging out the session from which the
    password was changed.
    
