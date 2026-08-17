---
style: sphinx
---

## <module>#try {trail}
Python 3

## <module>#try/except:ImportError/import:Queue~2 {lead}
Queue is imported for side effects on MS Windows

## ConnectionPool {lead}
Pool objects

## ConnectionPool {doc}

    Base class for all connection pools, such as
    :class:`.HTTPConnectionPool` and :class:`.HTTPSConnectionPool`.
    

## ConnectionPool.__exit__#return {lead}
Return False to re-raise any potential exceptions

## ConnectionPool.close {doc}

        Close all pooled connections and disable the pool.
        

## _blocking_errnos {lead}
This is taken from http://hg.python.org/cpython/file/7aaba721ebc0/Lib/socket.py#l252

## HTTPConnectionPool {doc}

    Thread-safe connection pool for one host.

    :param host:
        Host used for this HTTP Connection (e.g. "localhost"), passed into
        :class:`httplib.HTTPConnection`.

    :param port:
        Port used for this HTTP Connection (None is equivalent to 80), passed
        into :class:`httplib.HTTPConnection`.

    :param strict:
        Causes BadStatusLine to be raised if the status line can't be parsed
        as a valid HTTP/1.0 or 1.1 status line, passed into
        :class:`httplib.HTTPConnection`.

        .. note::
           Only works in Python 2. This parameter is ignored in Python 3.

    :param timeout:
        Socket timeout in seconds for each individual connection. This can
        be a float or integer, which sets the timeout for the HTTP request,
        or an instance of :class:`urllib3.util.Timeout` which gives you more
        fine-grained control over request timeouts. After the constructor has
        been parsed, this is always a `urllib3.util.Timeout` object.

    :param maxsize:
        Number of connections to save that can be reused. More than 1 is useful
        in multithreaded situations. If ``block`` is set to False, more
        connections will be created but they will not be saved once they've
        been used.

    :param block:
        If set to True, no more than ``maxsize`` connections will be used at
        a time. When no free connections are available, the call will block
        until a connection has been released. This is a useful side effect for
        particular multithreaded situations where one does not want to use more
        than maxsize connections per host to prevent flooding.

    :param headers:
        Headers to include with all requests, unless other headers are given
        explicitly.

    :param retries:
        Retry configuration to use by default with requests in this pool.

    :param _proxy:
        Parsed proxy URL, should not be used directly, instead, see
        :class:`urllib3.connectionpool.ProxyManager`"

    :param _proxy_headers:
        A dictionary with proxy headers, should not be used directly,
        instead, see :class:`urllib3.connectionpool.ProxyManager`"

    :param \**conn_kw:
        Additional parameters are used to create fresh :class:`urllib3.connection.HTTPConnection`,
        :class:`urllib3.connection.HTTPSConnection` instances.
    

## HTTPConnectionPool.__init__#for:_ in xrange(maxsize) {lead}
Fill the queue up so that doing get() on it will block properly

## HTTPConnectionPool.num_connections {lead}
These are mostly for testing and debugging purposes.

## HTTPConnectionPool.__init__#if:self.proxy/call:self.conn_kw.setdefault {lead}
Enable Nagle's algorithm for proxies, to avoid packet fragmentation.
We cannot know if the user has added default socket options, so we cannot replace the
list.

## HTTPConnectionPool._new_conn {doc}

        Return a fresh :class:`HTTPConnection`.
        

## HTTPConnectionPool._get_conn {doc}

        Get a connection. Will return a pooled connection if one is available.

        If no connections are available and :prop:`.block` is ``False``, then a
        fresh connection is returned.

        :param timeout:
            Seconds to wait before giving up and raising
            :class:`urllib3.exceptions.EmptyPoolError` if the pool is empty and
            :prop:`.block` is ``True``.
        

## HTTPConnectionPool._get_conn#try/except:AttributeError {trail}
self.pool is None

## HTTPConnectionPool._get_conn#try/except:Empty/pass {trail}
Oh well, we'll create a new connection then

## HTTPConnectionPool._get_conn#if:conn and is_connection_dropped(conn) {lead}
If this is a persistent connection, check if it got disconnected

## HTTPConnectionPool._get_conn#if:conn and is_connection_dropped(conn)/if:getattr(conn, 'auto_open', 1) == 0/assign:conn {lead}
This is a proxied connection that has been mutated by
httplib._tunnel() and cannot be reused (since it would
attempt to bypass the proxy)

## HTTPConnectionPool._put_conn {doc}

        Put a connection back into the pool.

        :param conn:
            Connection object for the current host and port as returned by
            :meth:`._new_conn` or :meth:`._get_conn`.

        If the pool is already full, the connection is closed and discarded
        because we exceeded maxsize. If connections are discarded frequently,
        then maxsize should be increased.

        If the pool is closed, then the connection will be closed and discarded.
        

## HTTPConnectionPool._put_conn#try/return {trail}
Everything is dandy, done.

## HTTPConnectionPool._put_conn#try/except:AttributeError/pass {lead}
self.pool is None.

## HTTPConnectionPool._put_conn#try/except:Full/call:log.warning {lead}
This should never happen if self.block == True

## HTTPConnectionPool._put_conn#if:conn {lead}
Connection never got put back into the pool, close it.

## HTTPConnectionPool._validate_conn {doc}

        Called right before a request is made, after the socket is created.
        

## HTTPConnectionPool._prepare_proxy#pass {lead}
Nothing to do for HTTP connections.

## HTTPConnectionPool._get_timeout {doc}
 Helper that always returns a :class:`urllib3.util.Timeout` 

## HTTPConnectionPool._get_timeout#if:isinstance(timeout, Timeout)/else/return {lead}
User passed us an int/float. This is for backwards compatibility,
can be removed later

## HTTPConnectionPool._raise_timeout {doc}
Is the error actually a timeout? Will raise a ReadTimeout or pass

## HTTPConnectionPool._raise_timeout#if:hasattr(err, 'errno') and err.errno in _blocking_errnos {lead}
See the above comment about EAGAIN in Python 3. In Python 2 we have
to specifically catch it and throw the timeout error

## HTTPConnectionPool._raise_timeout#if:'timed out' in str(err) or 'did not complete (read)' in str(err) {lead}
Catch possible read timeouts thrown as SSL errors. If not the
case, rethrow the original. We need to do this because of:
http://bugs.python.org/issue10272

## HTTPConnectionPool._raise_timeout#if:'timed out' in str(err) or 'did not complete (read)' in str(err) {trail}
Python 2.6

## HTTPConnectionPool._make_request {doc}

        Perform a request on a given urllib connection object taken from our
        pool.

        :param conn:
            a connection from one of our connection pools

        :param timeout:
            Socket timeout in seconds for the request. This can be a
            float or integer, which will set the same timeout value for
            the socket connect and the socket read, or an instance of
            :class:`urllib3.util.Timeout`, which gives you more fine-grained
            control over your timeouts.
        

## HTTPConnectionPool._make_request#try~1 {lead}
Trigger any extra validation we need to do.

## HTTPConnectionPool._make_request#try~1/except:(SocketTimeout, BaseSSLError)/call:self._raise_timeout {lead}
Py2 raises this as a BaseSSLError, Py3 raises it as socket timeout.

## HTTPConnectionPool._make_request#call:conn.request {lead}
conn.request() calls httplib.*.request, not the method in
urllib3.request. It also calls makefile (recv) on the socket.

## HTTPConnectionPool._make_request#assign:read_timeout {lead}
Reset the timeout for the recv() on the socket

## HTTPConnectionPool._make_request#if:getattr(conn, 'sock', None) {lead}
App Engine doesn't have a sock attr

## HTTPConnectionPool._make_request#if:getattr(conn, 'sock', None)/if:read_timeout == 0 {lead}
In Python 3 socket.py will catch EAGAIN and return None when you
try and read into the file pointer created by http.client, which
instead raises a BadStatusLine exception. Instead of catching
the exception and assuming all BadStatusLine exceptions are read
timeouts, check for a zero timeout before making the request.

## HTTPConnectionPool._make_request#if:getattr(conn, 'sock', None)/if:read_timeout is Timeout.DEFAULT_TIMEOUT/else {trail}
None or a value

## HTTPConnectionPool._make_request#try~2 {lead}
Receive the response from the server

## HTTPConnectionPool._make_request#try~2/try {trail}
Python 2.7, use buffering of HTTP responses

## HTTPConnectionPool._make_request#try~2/try/except:TypeError {trail}
Python 2.6 and older

## HTTPConnectionPool._make_request#assign:http_version {lead}
AppEngine doesn't have a version attr.

## HTTPConnectionPool._make_request#try~3/except:HeaderParsingError {trail}
Platform-specific: Python 3

## HTTPConnectionPool.close {doc}

        Close all pooled connections and disable the pool.
        

## HTTPConnectionPool.close#assign:old_pool, self.pool {lead}
Disable access to the pool

## HTTPConnectionPool.close#try/except:Empty/pass {trail}
Done.

## HTTPConnectionPool.is_same_host {doc}

        Check if the given ``url`` is a member of the same host as this
        connection pool.
        

## HTTPConnectionPool.is_same_host#assign:scheme, host, port {lead}
TODO: Add optional support for socket.gethostbyname checking.

## HTTPConnectionPool.is_same_host#if:self.port and not port {lead}
Use explicit default port for comparison when none is given

## HTTPConnectionPool.urlopen {doc}

        Get a connection from the pool and perform an HTTP request. This is the
        lowest level call for making a request, so you'll need to specify all
        the raw details.

        .. note::

           More commonly, it's appropriate to use a convenience method provided
           by :class:`.RequestMethods`, such as :meth:`request`.

        .. note::

           `release_conn` will only behave as expected if
           `preload_content=False` because we want to make
           `preload_content=False` the default behaviour someday soon without
           breaking backwards compatibility.

        :param method:
            HTTP request method (such as GET, POST, PUT, etc.)

        :param body:
            Data to send in the request body (useful for creating
            POST requests, see HTTPConnectionPool.post_url for
            more convenience).

        :param headers:
            Dictionary of custom headers to send, such as User-Agent,
            If-None-Match, etc. If None, pool headers are used. If provided,
            these headers completely replace any pool-specific headers.

        :param retries:
            Configure the number of retries to allow before raising a
            :class:`~urllib3.exceptions.MaxRetryError` exception.

            Pass ``None`` to retry until you receive a response. Pass a
            :class:`~urllib3.util.retry.Retry` object for fine-grained control
            over different types of retries.
            Pass an integer number to retry connection errors that many times,
            but no other types of errors. Pass zero to never retry.

            If ``False``, then retries are disabled and any exception is raised
            immediately. Also, instead of raising a MaxRetryError on redirects,
            the redirect response will be returned.

        :type retries: :class:`~urllib3.util.retry.Retry`, False, or an int.

        :param redirect:
            If True, automatically handle redirects (status codes 301, 302,
            303, 307, 308). Each redirect counts as a retry. Disabling retries
            will disable redirect, too.

        :param assert_same_host:
            If ``True``, will make sure that the host of the pool requests is
            consistent else will raise HostChangedError. When False, you can
            use the pool on an HTTP proxy and request foreign hosts.

        :param timeout:
            If specified, overrides the default timeout for this one
            request. It may be a float (in seconds) or an instance of
            :class:`urllib3.util.Timeout`.

        :param pool_timeout:
            If set and the pool is set to block=True, then this method will
            block for ``pool_timeout`` seconds and raise EmptyPoolError if no
            connection is available within the time period.

        :param release_conn:
            If False, then the urlopen call will not release the connection
            back into the pool once a response is received (but will release if
            you read the entire contents of the response such as when
            `preload_content=True`). This is useful if you're not preloading
            the response's content immediately. You will need to call
            ``r.release_conn()`` on the response ``r`` to return the connection
            back into the pool. If None, it takes the value of
            ``response_kw.get('preload_content', True)``.

        :param \**response_kw:
            Additional parameters are passed to
            :meth:`urllib3.response.HTTPResponse.from_httplib`
        

## HTTPConnectionPool.urlopen#if:assert_same_host and not self.is_same_host(url) {lead}
Check host

## HTTPConnectionPool.urlopen#if:self.scheme == 'http' {lead}
Merge the proxy headers. Only do this in HTTP. We have to copy the
headers dict so we can safely change it without those changes being
reflected in anyone else's copy.

## HTTPConnectionPool.urlopen#assign:err {lead}
Must keep the exception bound to a separate variable or else Python 3
complains about UnboundLocalError.

## HTTPConnectionPool.urlopen#try/assign:timeout_obj {lead}
Request a connection from the queue.

## HTTPConnectionPool.urlopen#try/assign:httplib_response {lead}
Make the request on the httplib connection object.

## HTTPConnectionPool.urlopen#try/assign:response_conn {lead}
If we're going to release the connection in ``finally:``, then
the request doesn't need to know about the connection. Otherwise
it will also try to release it and we'll have a double-release
mess.

## HTTPConnectionPool.urlopen#try/assign:response {lead}
Import httplib's response into our own wrapper object

## HTTPConnectionPool.urlopen#try/assign:response {post}
else:
    The connection will be put back into the pool when
    ``response.release_conn()`` is called (implicitly by
    ``response.read()``)

## HTTPConnectionPool.urlopen#try/except:Empty/raise:EmptyPoolError {lead}
Timed out by queue.

## HTTPConnectionPool.urlopen#try/except:(BaseSSLError, CertificateError)/assign:conn {lead}
Close the connection. If a connection is reused on which there
was a Certificate error, the next request will certainly raise
another Certificate error.

## HTTPConnectionPool.urlopen#try/except:SSLError/assign:conn {lead}
Treat SSLError separately from BaseSSLError to preserve
traceback.

## HTTPConnectionPool.urlopen#try/except:(TimeoutError, HTTPException, SocketError, ProtocolError)/assign:conn {lead}
Discard the connection for these exceptions. It will be
be replaced during the next _get_conn() call.

## HTTPConnectionPool.urlopen#try/except:(TimeoutError, HTTPException, SocketError, ProtocolError)/assign:err {lead}
Keep track of the error for the retry warning.

## HTTPConnectionPool.urlopen#try/finally/if:release_conn/call:self._put_conn {lead}
Put the connection back to be reused. If the connection is
expired then it will be None, which will get replaced with a
fresh connection during _get_conn.

## HTTPConnectionPool.urlopen#if:not conn/call:log.warning {lead}
Try again

## HTTPConnectionPool.urlopen#assign:redirect_location {lead}
Handle redirect?

## HTTPConnectionPool.urlopen#if:redirect_location/try/except:MaxRetryError/if:retries.raise_on_redirect/call:response.release_conn {lead}
Release the connection for this response, since we're not
returning it to be released manually.

## HTTPConnectionPool.urlopen#if:retries.is_forced_retry(method, status_code=response.status) {lead}
Check if we should retry the HTTP response.

## HTTPSConnectionPool {doc}

    Same as :class:`.HTTPConnectionPool`, but HTTPS.

    When Python is compiled with the :mod:`ssl` module, then
    :class:`.VerifiedHTTPSConnection` is used, which *can* verify certificates,
    instead of :class:`.HTTPSConnection`.

    :class:`.VerifiedHTTPSConnection` uses one of ``assert_fingerprint``,
    ``assert_hostname`` and ``host`` in this order to verify connections.
    If ``assert_hostname`` is False, no verification is done.

    The ``key_file``, ``cert_file``, ``cert_reqs``, ``ca_certs``,
    ``ca_cert_dir``, and ``ssl_version`` are only used if :mod:`ssl` is
    available and are fed into :meth:`urllib3.util.ssl_wrap_socket` to upgrade
    the connection socket into an SSL socket.
    

## HTTPSConnectionPool._prepare_conn {doc}

        Prepare the ``connection`` for :meth:`urllib3.util.ssl_wrap_socket`
        and establish the tunnel if proxy is used.
        

## HTTPSConnectionPool._prepare_proxy {doc}

        Establish tunnel connection early, because otherwise httplib
        would improperly set Host: header to proxy's IP:port.
        

## HTTPSConnectionPool._prepare_proxy#try {lead}
Python 2.7+

## HTTPSConnectionPool._prepare_proxy#try/except:AttributeError {trail}
Platform-specific: Python 2.6

## HTTPSConnectionPool._prepare_proxy#if:sys.version_info <= (2, 6, 4) and not self.proxy_headers {trail}
Python 2.6.4 and older

## HTTPSConnectionPool._new_conn {doc}

        Return a fresh :class:`httplib.HTTPSConnection`.
        

## HTTPSConnectionPool._validate_conn {doc}

        Called right before a request is made, after the socket is created.
        

## HTTPSConnectionPool._validate_conn#if:not getattr(conn, 'sock', None) {lead}
Force connect early to allow us to validate the connection.

## HTTPSConnectionPool._validate_conn#if:not getattr(conn, 'sock', None) {trail}
AppEngine might not have  `.sock`
