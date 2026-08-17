---
style: sphinx
---

## <module> {doc}

requests.adapters
~~~~~~~~~~~~~~~~~

This module contains the transport adapters that Requests uses to define
and maintain connections.


## BaseAdapter {doc}
The Base Transport Adapter

## HTTPAdapter.__setstate__#assign:self.proxy_manager {lead}
Can't handle by adding 'proxy_manager' to self.__attrs__ because
self.poolmanager uses a lambda function, which isn't pickleable.

## HTTPAdapter.init_poolmanager {doc}
Initializes a urllib3 PoolManager.

        This method should not be called from user code, and is only
        exposed for use when subclassing the
        :class:`HTTPAdapter <requests.adapters.HTTPAdapter>`.

        :param connections: The number of urllib3 connection pools to cache.
        :param maxsize: The maximum number of connections to save in the pool.
        :param block: Block when no free connections are available.
        :param pool_kwargs: Extra keyword arguments used to initialize the Pool Manager.
        

## HTTPAdapter.init_poolmanager#assign:self._pool_connections {lead}
save these values for pickling

## HTTPAdapter.proxy_manager_for {doc}
Return urllib3 ProxyManager for the given proxy.

        This method should not be called from user code, and is only
        exposed for use when subclassing the
        :class:`HTTPAdapter <requests.adapters.HTTPAdapter>`.

        :param proxy: The proxy to return a urllib3 ProxyManager for.
        :param proxy_kwargs: Extra keyword arguments used to configure the Proxy Manager.
        :returns: ProxyManager
        

## HTTPAdapter.cert_verify {doc}
Verify a SSL certificate. This method should not be called from user
        code, and is only exposed for use when subclassing the
        :class:`HTTPAdapter <requests.adapters.HTTPAdapter>`.

        :param conn: The urllib3 connection object associated with the cert.
        :param url: The requested URL.
        :param verify: Whether we should actually verify the certificate.
        :param cert: The SSL certificate to verify.
        

## HTTPAdapter.cert_verify#if:url.lower().startswith('https') and verify/if:verify is not True {lead}
Allow self-specified cert location.

## HTTPAdapter.build_response {doc}
Builds a :class:`Response <requests.Response>` object from a urllib3
        response. This should not be called from user code, and is only exposed
        for use when subclassing the
        :class:`HTTPAdapter <requests.adapters.HTTPAdapter>`

        :param req: The :class:`PreparedRequest <PreparedRequest>` used to generate the response.
        :param resp: The urllib3 response object.
        

## HTTPAdapter.build_response#assign:response.status_code {lead}
Fallback to None if there's no status_code, for whatever reason.

## HTTPAdapter.build_response#assign:response.headers {lead}
Make headers case-insensitive.

## HTTPAdapter.build_response#assign:response.encoding {lead}
Set encoding.

## HTTPAdapter.build_response#call:extract_cookies_to_jar {lead}
Add new cookies from the server.

## HTTPAdapter.build_response#assign:response.request {lead}
Give the Response some context.

## HTTPAdapter.get_connection {doc}
Returns a urllib3 connection for the given URL. This should not be
        called from user code, and is only exposed for use when subclassing the
        :class:`HTTPAdapter <requests.adapters.HTTPAdapter>`.

        :param url: The URL to connect to.
        :param proxies: (optional) A Requests-style dictionary of proxies used on this request.
        

## HTTPAdapter.get_connection#if:proxy/else/assign:parsed {lead}
Only scheme should be lower case

## HTTPAdapter.close {doc}
Disposes of any internal state.

        Currently, this just closes the PoolManager, which closes pooled
        connections.
        

## HTTPAdapter.request_url {doc}
Obtain the url to use when making the final request.

        If the message is being sent through a HTTP proxy, the full URL has to
        be used. Otherwise, we should only use the path portion of the URL.

        This should not be called from user code, and is only exposed for use
        when subclassing the
        :class:`HTTPAdapter <requests.adapters.HTTPAdapter>`.

        :param request: The :class:`PreparedRequest <PreparedRequest>` being sent.
        :param proxies: A dictionary of schemes or schemes and hosts to proxy URLs.
        

## HTTPAdapter.add_headers {doc}
Add any headers needed by the connection. As of v2.0 this does
        nothing by default, but is left for overriding by users that subclass
        the :class:`HTTPAdapter <requests.adapters.HTTPAdapter>`.

        This should not be called from user code, and is only exposed for use
        when subclassing the
        :class:`HTTPAdapter <requests.adapters.HTTPAdapter>`.

        :param request: The :class:`PreparedRequest <PreparedRequest>` to add headers to.
        :param kwargs: The keyword arguments from the call to send().
        

## HTTPAdapter.proxy_headers {doc}
Returns a dictionary of the headers to add to any request sent
        through a proxy. This works with urllib3 magic to ensure that they are
        correctly sent to the proxy, rather than in a tunnelled request if
        CONNECT is being used.

        This should not be called from user code, and is only exposed for use
        when subclassing the
        :class:`HTTPAdapter <requests.adapters.HTTPAdapter>`.

        :param proxies: The url of the proxy being used for this request.
        

## HTTPAdapter.send {doc}
Sends PreparedRequest object. Returns Response object.

        :param request: The :class:`PreparedRequest <PreparedRequest>` being sent.
        :param stream: (optional) Whether to stream the request content.
        :param timeout: (optional) How long to wait for the server to send
            data before giving up, as a float, or a :ref:`(connect timeout,
            read timeout) <timeouts>` tuple.
        :type timeout: float or tuple
        :param verify: (optional) Whether to verify SSL certificates.
        :param cert: (optional) Any user-provided SSL certificate to be trusted.
        :param proxies: (optional) The proxies dictionary to apply to the request.
        

## HTTPAdapter.send#if:isinstance(timeout, tuple)/try/except:ValueError/assign:err {lead}
this may raise a string formatting error.

## HTTPAdapter.send#try/if:not chunked/else {lead}
Send the request.

## HTTPAdapter.send#try/if:not chunked/else/try/try {lead}
Receive the response from the server

## HTTPAdapter.send#try/if:not chunked/else/try/try/assign:r {lead}
For Python 2.7+ versions, use buffering of HTTP
responses

## HTTPAdapter.send#try/if:not chunked/else/try/try/except:TypeError/assign:r {lead}
For compatibility with Python 2.6 versions and back

## HTTPAdapter.send#try/if:not chunked/else/try/except:*/call:low_conn.close {lead}
If we hit any problems here, clean up the connection.
Then, reraise so that we can handle the actual exception.

## HTTPAdapter.send#try/except:MaxRetryError/if:isinstance(e.reason, ConnectTimeoutError)/if:not isinstance(e.reason, NewConnectionError) {lead}
TODO: Remove this in 3.0.0: see #2811
