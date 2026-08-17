---
style: plain
---

## <module>#try {trail}
Python 3

## PoolManager.__exit__#return {lead}
Return False to re-raise any potential exceptions

## PoolManager._new_pool {doc}

        Create a new :class:`ConnectionPool` based on host, port and scheme.

        This method is used to actually create the connection pools handed out
        by :meth:`connection_from_url` and companion methods. It is intended
        to be overridden for customization.
        

## PoolManager.clear {doc}

        Empty our store of pools and direct them all to close.

        This will not affect in-flight connections, but they will not be
        re-used after completion.
        

## PoolManager.connection_from_host {doc}

        Get a :class:`ConnectionPool` based on the host, port, and scheme.

        If ``port`` isn't given, it will be derived from the ``scheme`` using
        ``urllib3.connectionpool.port_by_scheme``.
        

## PoolManager.connection_from_host#with:self.pools.lock/assign:pool~1 {lead}
If the scheme, host, or port doesn't match existing open
connections, open a new ConnectionPool.

## PoolManager.connection_from_host#with:self.pools.lock/assign:pool~2 {lead}
Make a fresh ConnectionPool of the desired type

## PoolManager.connection_from_url {doc}

        Similar to :func:`urllib3.connectionpool.connection_from_url` but
        doesn't pass any additional parameters to the
        :class:`urllib3.connectionpool.ConnectionPool` constructor.

        Additional parameters are taken from the :class:`.PoolManager`
        constructor.
        

## PoolManager.urlopen {doc}

        Same as :meth:`urllib3.connectionpool.HTTPConnectionPool.urlopen`
        with custom cross-host redirect logic and only sends the request-uri
        portion of the ``url``.

        The given ``url`` parameter must be absolute, such that an appropriate
        :class:`urllib3.connectionpool.ConnectionPool` can be chosen for it.
        

## PoolManager.urlopen#assign:redirect_location~2 {lead}
Support relative URLs for redirecting.

## PoolManager.urlopen#if:response.status == 303 {lead}
RFC 7231, Section 6.4.4

## ProxyManager._set_proxy_headers {doc}

        Sets headers needed by proxies: specifically, the Accept and Host
        headers. Only sets headers not provided by the user.
        

## ProxyManager.urlopen {doc}
Same as HTTP(S)ConnectionPool.urlopen, ``url`` must be absolute.

## ProxyManager.urlopen#if:u.scheme == "http"/assign:headers {lead}
For proxied HTTPS requests, httplib sets the necessary headers
on the CONNECT to the proxy. For HTTP, we'll definitely
need to set 'Host' at the very least.
