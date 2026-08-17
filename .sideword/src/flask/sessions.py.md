---
style: plain
---

## SessionMixin {doc}
Expands a basic dictionary with session attributes.

## SessionMixin.permanent~1 {doc}
This reflects the ``'_permanent'`` key in the dict.

## SessionMixin.new {lead}
: Some implementations can detect whether a session is newly
: created, but that is not guaranteed. Use with caution. The mixin
default is hard-coded ``False``.

## SessionMixin.modified {lead}
: Some implementations can detect changes to the session and set
: this when that happens. The mixin default is hard coded to
: ``True``.

## SessionMixin.accessed {lead}
: Some implementations can detect when session data is read or
: written and set this when that happens. The mixin default is hard
: coded to ``True``.

## SecureCookieSession {doc}
Base class for sessions based on signed cookies.

    This session backend will set the :attr:`modified` and
    :attr:`accessed` attributes. It cannot reliably track whether a
    session is new (vs. empty), so :attr:`new` remains hard coded to
    ``False``.
    

## SecureCookieSession.modified {lead}
: When data is changed, this is set to ``True``. Only the session
: dictionary itself is tracked; if the session contains mutable
: data (for example a nested dict) then this must be set to
: ``True`` manually when modifying that data. The session cookie
: will only be written to the response if this is ``True``.

## SecureCookieSession.accessed {lead}
: When data is read or written, this is set to ``True``. Used by
:class:`.SecureCookieSessionInterface` to add a ``Vary: Cookie``
: header, which allows caching proxies to cache different pages for
: different users.

## NullSession {doc}
Class used to generate nicer error messages if sessions are not
    available.  Will still allow read-only access to the empty session
    but fail on setting.
    

## SessionInterface {doc}
The basic interface you have to implement in order to replace the
    default session interface which uses werkzeug's securecookie
    implementation.  The only methods you have to implement are
    :meth:`open_session` and :meth:`save_session`, the others have
    useful defaults which you don't need to change.

    The session object returned by the :meth:`open_session` method has to
    provide a dictionary like interface plus the properties and methods
    from the :class:`SessionMixin`.  We recommend just subclassing a dict
    and adding that mixin::

        class Session(dict, SessionMixin):
            pass

    If :meth:`open_session` returns ``None`` Flask will call into
    :meth:`make_null_session` to create a session that acts as replacement
    if the session support cannot work because some requirement is not
    fulfilled.  The default :class:`NullSession` class that is created
    will complain that the secret key was not set.

    To replace the session interface on an application all you have to do
    is to assign :attr:`flask.Flask.session_interface`::

        app = Flask(__name__)
        app.session_interface = MySessionInterface()

    Multiple requests with the same session may be sent and handled
    concurrently. When implementing a new session interface, consider
    whether reads or writes to the backing store must be synchronized.
    There is no guarantee on the order in which the session for each
    request is opened or saved, it will occur in the order that requests
    begin and end processing.

    .. versionadded:: 0.8
    

## SessionInterface.null_session_class {lead}
: :meth:`make_null_session` will look here for the class that should
: be created when a null session is requested.  Likewise the
: :meth:`is_null_session` method will perform a typecheck against
: this type.

## SessionInterface.pickle_based {lead}
: A flag that indicates if the session interface is pickle based.
: This can be used by Flask extensions to make a decision in regards
: to how to deal with the session object.
:
: .. versionadded:: 0.10

## SessionInterface.make_null_session {doc}
Creates a null session which acts as a replacement object if the
        real session support could not be loaded due to a configuration
        error.  This mainly aids the user experience because the job of the
        null session is to still support lookup without complaining but
        modifications are answered with a helpful error message of what
        failed.

        This creates an instance of :attr:`null_session_class` by default.
        

## SessionInterface.is_null_session {doc}
Checks if a given object is a null session.  Null sessions are
        not asked to be saved.

        This checks if the object is an instance of :attr:`null_session_class`
        by default.
        

## SessionInterface.get_cookie_name {doc}
The name of the session cookie. Uses``app.config["SESSION_COOKIE_NAME"]``.

## SessionInterface.get_cookie_domain {doc}
Returns the domain that should be set for the session cookie.

        Uses ``SESSION_COOKIE_DOMAIN`` if it is configured, otherwise
        falls back to detecting the domain based on ``SERVER_NAME``.

        Once detected (or if not set at all), ``SESSION_COOKIE_DOMAIN`` is
        updated to avoid re-running the logic.
        

## SessionInterface.get_cookie_domain#if:rv is not None {lead}
set explicitly, or cached from SERVER_NAME detection
if False, return None

## SessionInterface.get_cookie_domain#if:not rv {lead}
server name not set, cache False to return none next time

## SessionInterface.get_cookie_domain#assign:rv~3 {lead}
chop off the port which is usually not supported by browsers
remove any leading '.' since we'll add that later

## SessionInterface.get_cookie_domain#if:"." not in rv/call:warnings.warn {lead}
Chrome doesn't allow names without a '.'. This should only
come up with localhost. Hack around this by not setting
the name, and show a warning.

## SessionInterface.get_cookie_domain#if:self.get_cookie_path(app) == "/" and not ip {lead}
if this is not an ip and app is mounted at the root, allow subdomain
matching by adding a '.' prefix

## SessionInterface.get_cookie_path {doc}
Returns the path for which the cookie should be valid.  The
        default implementation uses the value from the ``SESSION_COOKIE_PATH``
        config var if it's set, and falls back to ``APPLICATION_ROOT`` or
        uses ``/`` if it's ``None``.
        

## SessionInterface.get_cookie_httponly {doc}
Returns True if the session cookie should be httponly.  This
        currently just returns the value of the ``SESSION_COOKIE_HTTPONLY``
        config var.
        

## SessionInterface.get_cookie_secure {doc}
Returns True if the cookie should be secure.  This currently
        just returns the value of the ``SESSION_COOKIE_SECURE`` setting.
        

## SessionInterface.get_cookie_samesite {doc}
Return ``'Strict'`` or ``'Lax'`` if the cookie should use the
        ``SameSite`` attribute. This currently just returns the value of
        the :data:`SESSION_COOKIE_SAMESITE` setting.
        

## SessionInterface.get_expiration_time {doc}
A helper method that returns an expiration date for the session
        or ``None`` if the session is linked to the browser session.  The
        default implementation returns now + the permanent session
        lifetime configured on the application.
        

## SessionInterface.should_set_cookie {doc}
Used by session backends to determine if a ``Set-Cookie`` header
        should be set for this session cookie for this response. If the session
        has been modified, the cookie is set. If the session is permanent and
        the ``SESSION_REFRESH_EACH_REQUEST`` config is true, the cookie is
        always set.

        This check is usually skipped if the session was deleted.

        .. versionadded:: 0.11
        

## SessionInterface.open_session {doc}
This is called at the beginning of each request, after
        pushing the request context, before matching the URL.

        This must return an object which implements a dictionary-like
        interface as well as the :class:`SessionMixin` interface.

        This will return ``None`` to indicate that loading failed in
        some way that is not immediately an error. The request
        context will fall back to using :meth:`make_null_session`
        in this case.
        

## SessionInterface.save_session {doc}
This is called at the end of each request, after generating
        a response, before removing the request context. It is skipped
        if :meth:`is_null_session` returns ``True``.
        

## SecureCookieSessionInterface {doc}
The default session interface that stores sessions in signed cookies
    through the :mod:`itsdangerous` module.
    

## SecureCookieSessionInterface.salt {lead}
: the salt that should be applied on top of the secret key for the
: signing of cookie based sessions.

## SecureCookieSessionInterface.digest_method {lead}
: the hash function to use for the signature.  The default is sha1

## SecureCookieSessionInterface.key_derivation {lead}
: the name of the itsdangerous supported key derivation.  The default
: is hmac.

## SecureCookieSessionInterface.serializer {lead}
: A python serializer for the payload.  The default is a compact
: JSON derived serializer with support for some extra Python types
: such as datetime objects or tuples.

## SecureCookieSessionInterface.save_session#if:not session {lead}
If the session is modified to be empty, remove the cookie.
If the session is empty, return without setting the cookie.

## SecureCookieSessionInterface.save_session#if:session.accessed {lead}
Add a "Vary: Cookie" header if the session was accessed at all.
