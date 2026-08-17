---
style: sphinx
---

## <module>#try~1 {trail}
Python 3

## <module>#try~2 {trail}
Compiled with SSL?

## <module>#try~2/except:(ImportError, AttributeError) {trail}
Platform-specific: No SSL.

## <module>#try~3 {trail}
Python 3:

## <module>#try~3/assign:ConnectionError {lead}
Not a no-op, we're adding this to the namespace so it can be imported.

## <module>#try~3/except:NameError {trail}
Python 2:

## DummyConnection {doc}
Used to detect a failed ConnectionCls import.

## HTTPConnection {doc}

    Based on httplib.HTTPConnection but provides an extra constructor
    backwards-compatibility layer between older and newer Pythons.

    Additional keyword parameters are used to configure attributes of the connection.
    Accepted parameters include:

      - ``strict``: See the documentation on :class:`urllib3.connectionpool.HTTPConnectionPool`
      - ``source_address``: Set the source address for the current connection.

        .. note:: This is ignored for Python 2.6. It is only applied for 2.7 and 3.x

      - ``socket_options``: Set specific options on the underlying socket. If not specified, then
        defaults are loaded from ``HTTPConnection.default_socket_options`` which includes disabling
        Nagle's algorithm (sets TCP_NODELAY to 1) unless the connection is behind a proxy.

        For example, if you wish to enable TCP Keep Alive in addition to the defaults,
        you might pass::

            HTTPConnection.default_socket_options + [
                (socket.SOL_SOCKET, socket.SO_KEEPALIVE, 1),
            ]

        Or you may want to disable the defaults by passing an empty list (e.g., ``[]``).
    

## HTTPConnection.default_socket_options {lead}
: Disable Nagle's algorithm by default.
: ``[(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)]``

## HTTPConnection.is_verified {lead}
: Whether this connection verifies the host's certificate.

## HTTPConnection.__init__#if:six.PY3 {trail}
Python 3

## HTTPConnection.source_address {lead}
Pre-set source_address in case we have an older Python like 2.6.

## HTTPConnection.__init__#if:sys.version_info < (2, 7) {trail}
Python 2.6

## HTTPConnection.__init__#if:sys.version_info < (2, 7)/call:kw.pop {lead}
_HTTPConnection on Python 2.6 will balk at this keyword arg, but
not newer versions. We can still use it when creating a
connection though, so we pop it *after* we have saved it as
self.source_address.

## HTTPConnection.socket_options {lead}
: The socket options provided by the user. If no options are
: provided, we use the default options.

## HTTPConnection.__init__#call:_HTTPConnection.__init__ {lead}
Superclass also sets self.source_address in Python 2.7+.

## HTTPConnection._new_conn {doc}
 Establish a socket connection and set nodelay settings on it.

        :return: New socket connection.
        

## HTTPConnection._prepare_conn#if:getattr(self, '_tunnel_host', None) {lead}
the _tunnel_host attribute was added in python 2.6.3 (via
http://hg.python.org/cpython/rev/0f57b30a152f) so pythons 2.6(0-2) do
not have them.

## HTTPConnection._prepare_conn#if:getattr(self, '_tunnel_host', None)/call:self._tunnel {lead}
TODO: Fix tunnel so it doesn't depend on self.sock state.

## HTTPConnection.auto_open {lead}
Mark this connection as not reusable

## HTTPSConnection._protocol {lead}
Required property for Google AppEngine 1.9.0 which otherwise causes
HTTPS requests to go out as HTTP. (See Issue #356)

## VerifiedHTTPSConnection {doc}

    Based on httplib.HTTPSConnection but wraps the socket with
    SSL certification.
    

## VerifiedHTTPSConnection.connect#assign:conn {lead}
Add certificate verification

## VerifiedHTTPSConnection.connect#assign:hostname {post}
_tunnel_host was added in Python 2.6.3
(See: http://hg.python.org/cpython/rev/0f57b30a152f)

## VerifiedHTTPSConnection.connect#if:getattr(self, '_tunnel_host', None)/call:self._tunnel {lead}
Calls self._set_hostport(), so self.host is
self._tunnel_host below.

## VerifiedHTTPSConnection.auto_open {lead}
Mark this connection as not reusable

## VerifiedHTTPSConnection.connect#if:getattr(self, '_tunnel_host', None)/assign:hostname {lead}
Override the host with the one we're requesting data from.

## VerifiedHTTPSConnection.connect#assign:self.sock {lead}
Wrap socket using verification with the root certs in
trusted_root_certs

## UnverifiedHTTPSConnection {lead}
Make a copy for testing.
