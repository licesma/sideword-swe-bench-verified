---
style: sphinx
---

## <module>#import:__future__/item:absolute_import {post}
Base Exceptions

## HTTPError {doc}
Base exception used by this module.

## HTTPWarning {doc}
Base warning used by this module.

## PoolError {doc}
Base exception for errors caused within a pool.

## PoolError.__reduce__#return {lead}
For pickling purposes.

## RequestError {doc}
Base exception for PoolErrors that have associated URLs.

## RequestError.__reduce__#return {lead}
For pickling purposes.

## SSLError {doc}
Raised when SSL certificate fails in an HTTPS connection.

## ProxyError {doc}
Raised when the connection to a proxy fails.

## DecodeError {doc}
Raised when automatic decoding based on Content-Type fails.

## ProtocolError {doc}
Raised when something unexpected happens mid-request/response.

## ConnectionError {lead}
: Renamed to ProtocolError but aliased for backwards compatibility.

## MaxRetryError {lead}
Leaf Exceptions

## MaxRetryError {doc}
Raised when the maximum number of retries is exceeded.

    :param pool: The connection pool
    :type pool: :class:`~urllib3.connectionpool.HTTPConnectionPool`
    :param string url: The requested Url
    :param exceptions.Exception reason: The underlying error

    

## HostChangedError {doc}
Raised when an existing pool gets a request for a foreign host.

## TimeoutStateError {doc}
 Raised when passing an invalid state to a timeout 

## TimeoutError {doc}
 Raised when a socket timeout error occurs.

    Catching this error will catch both :exc:`ReadTimeoutErrors
    <ReadTimeoutError>` and :exc:`ConnectTimeoutErrors <ConnectTimeoutError>`.
    

## ReadTimeoutError {doc}
Raised when a socket timeout occurs while receiving data from a server

## ConnectTimeoutError {lead}
This timeout error does not have a URL attached and needs to inherit from the
base HTTPError

## ConnectTimeoutError {doc}
Raised when a socket timeout occurs while connecting to a server

## NewConnectionError {doc}
Raised when we fail to establish a new connection. Usually ECONNREFUSED.

## EmptyPoolError {doc}
Raised when a pool runs out of connections and no more are allowed.

## ClosedPoolError {doc}
Raised when a request enters a pool after the pool has been closed.

## LocationValueError {doc}
Raised when there is something wrong with a given URL input.

## LocationParseError {doc}
Raised when get_host or similar fails to parse the URL input.

## ResponseError {doc}
Used as a container for an error reason supplied in a MaxRetryError.

## SecurityWarning {doc}
Warned when perfoming security reducing actions

## SubjectAltNameWarning {doc}
Warned when connecting to a host with a certificate missing a SAN.

## InsecureRequestWarning {doc}
Warned when making an unverified HTTPS request.

## SystemTimeWarning {doc}
Warned when system time is suspected to be wrong

## InsecurePlatformWarning {doc}
Warned when certain SSL configuration is not available on a platform.

## SNIMissingWarning {doc}
Warned when making a HTTPS request without SNI available.

## ResponseNotChunked {doc}
Response needs to be chunked in order to read it as chunks.

## ProxySchemeUnknown {doc}
ProxyManager does not support the supplied scheme

## ProxySchemeUnknown.__init__ {lead}
TODO(t-8ch): Stop inheriting from AssertionError in v2.0.

## HeaderParsingError {doc}
Raised by assert_header_parsing, but we convert it to a log.warning statement.
