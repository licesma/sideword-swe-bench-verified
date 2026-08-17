---
style: plain
---

## SessionAuthenticationMiddleware {doc}

    Formerly, a middleware for invalidating a user's sessions that don't
    correspond to the user's current session authentication hash. However, it
    caused the "Vary: Cookie" header on all responses.

    It's now a shim to allow a single settings file to more easily support
    multiple versions of Django. Will be RemovedInDjango20Warning.
    

## RemoteUserMiddleware {doc}

    Middleware for utilizing Web-server-provided authentication.

    If request.user is not authenticated, then this middleware attempts to
    authenticate the username passed in the ``REMOTE_USER`` request header.
    If authentication is successful, the user is automatically logged in to
    persist the user in the session.

    The header used is configurable and defaults to ``REMOTE_USER``.  Subclass
    this class and change the ``header`` attribute if you need to use a
    different header.
    

## RemoteUserMiddleware.header {lead}
Name of request header to grab username from.  This will be the key as
used in the request.META dictionary, i.e. the normalization of headers to
all uppercase and the addition of "HTTP_" prefix apply.

## RemoteUserMiddleware.process_request#if:not hasattr(request, 'user') {lead}
AuthenticationMiddleware is required so that request.user exists.

## RemoteUserMiddleware.process_request#try/except:KeyError/if:self.force_logout_if_no_header and request.user.is_authenticated {lead}
If specified header doesn't exist then remove any existing
authenticated remote-user, or return (leaving request.user set to
AnonymousUser by the AuthenticationMiddleware).

## RemoteUserMiddleware.process_request#if:request.user.is_authenticated {lead}
If the user is already authenticated and that user is the user we are
getting passed in the headers, then the correct user is already
persisted in the session and we don't need to continue.

## RemoteUserMiddleware.process_request#if:request.user.is_authenticated/if:request.user.get_username() == self.clean_username(username, request)/else/call:self._remove_invalid_user {lead}
An authenticated user is associated with the request, but
it does not match the authorized user in the header.

## RemoteUserMiddleware.process_request#assign:user {lead}
We are seeing this user for the first time in this session, attempt
to authenticate the user.

## RemoteUserMiddleware.process_request#if:user/assign:request.user {lead}
User is valid.  Set request.user and persist user in the session
by logging the user in.

## RemoteUserMiddleware.clean_username {doc}

        Allows the backend to clean the username, if the backend defines a
        clean_username method.
        

## RemoteUserMiddleware.clean_username#try/except:AttributeError {trail}
Backend has no clean_username method.

## RemoteUserMiddleware._remove_invalid_user {doc}

        Removes the current authenticated user in the request which is invalid
        but only if the user is authenticated via the RemoteUserBackend.
        

## RemoteUserMiddleware._remove_invalid_user#try/except:ImportError/call:auth.logout {lead}
backend failed to load

## PersistentRemoteUserMiddleware {doc}

    Middleware for Web-server provided authentication on logon pages.

    Like RemoteUserMiddleware but keeps the user authenticated even if
    the header (``REMOTE_USER``) is not found in the request. Useful
    for setups when the external authentication via ``REMOTE_USER``
    is only expected to happen on some "logon" URL and the rest of
    the application wants to use Django's authentication mechanism.
    
