---
style: sphinx
---

## <module>#try/except:ImportError {trail}
`poll` doesn't exist on OSX and other platforms

## <module>#try/except:ImportError/try/except:ImportError {trail}
`select` doesn't exist on AppEngine.

## is_connection_dropped {trail}
Platform-specific

## is_connection_dropped {doc}

    Returns True if the connection is dropped and should be closed.

    :param conn:
        :class:`httplib.HTTPConnection` object.

    Note: For platforms like AppEngine, this will always return ``False`` to
    let the platform handle connection recycling transparently for us.
    

## is_connection_dropped#if:sock is False {trail}
Platform-specific: AppEngine

## is_connection_dropped#if:sock is None {trail}
Connection already closed (such as by httplib).

## is_connection_dropped#if:not poll/if:not select {trail}
Platform-specific: AppEngine

## is_connection_dropped#assign:p {lead}
This version is better on platforms that support it.

## is_connection_dropped#for:(fno, ev) in p.poll(0.0)/if:fno == sock.fileno()/return {lead}
Either data is buffered (bad), or the connection is dropped.

## create_connection {lead}
This function is copied from socket.py in the Python 2.7 standard
library test suite. Added to its signature is only `socket_options`.

## create_connection {doc}
Connect to *address* and return the socket object.

    Convenience function.  Connect to *address* (a 2-tuple ``(host,
    port)``) and return the socket object.  Passing the optional
    *timeout* parameter will set the timeout on the socket instance
    before attempting to connect.  If no *timeout* is supplied, the
    global default timeout setting returned by :func:`getdefaulttimeout`
    is used.  If *source_address* is set it must be a tuple of (host, port)
    for the socket to bind as a source address before making the connection.
    An host of '' or port 0 tells the OS to use the default.
    

## create_connection#for:res in socket.getaddrinfo(host, port, 0, socket.SOCK_STREAM)/try/call:_set_socket_options {lead}
If provided, set socket level options before connecting.
This is the only addition urllib3 makes to this function.
