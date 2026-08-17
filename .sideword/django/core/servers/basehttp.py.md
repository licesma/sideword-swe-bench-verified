---
style: plain
---

## <module> {doc}

HTTP server that implements the Python WSGI protocol (PEP 333, rev 1.21).

Based on wsgiref.simple_server which is part of the standard library since 2.5.

This is a simple server for use in testing or debugging Django apps. It hasn't
been reviewed for security issues. DON'T USE IT FOR PRODUCTION USE!


## get_internal_wsgi_application {doc}

    Load and return the WSGI application as configured by the user in
    ``settings.WSGI_APPLICATION``. With the default ``startproject`` layout,
    this will be the ``application`` object in ``projectname/wsgi.py``.

    This function, and the ``WSGI_APPLICATION`` setting itself, are only useful
    for Django's internal server (runserver); external WSGI servers should just
    be configured to point to the correct application object directly.

    If settings.WSGI_APPLICATION is not set (is ``None``), return
    whatever ``django.core.wsgi.get_wsgi_application`` returns.
    

## WSGIServer {doc}
BaseHTTPServer that implements the Python WSGI protocol

## ThreadedWSGIServer {doc}
A threaded version of the WSGIServer

## ThreadedWSGIServer.process_request_thread {lead}
socketserver.ThreadingMixIn.process_request() passes this method as
the target to a new Thread object.

## ThreadedWSGIServer.process_request_thread#if:self.connections_override/for:alias, conn in self.connections_override.items() {lead}
Override this thread's database connections with the ones
provided by the parent thread.

## ThreadedWSGIServer._close_connections#call:connections.close_all {lead}
Used for mocking in tests.

## ServerHandler.__init__ {doc}

        Use a LimitedStream so that unread request data will be ignored at
        the end of the request. WSGIRequest uses a LimitedStream but it
        shouldn't discard the data since the upstream servers usually do this.
        This fix applies only for testserver/runserver.
        

## ServerHandler.cleanup_headers#if:'Content-Length' not in self.headers {lead}
HTTP/1.1 requires support for persistent connections. Send 'close' if
the content length is unknown to prevent clients from reusing the
connection.

## ServerHandler.cleanup_headers#if:'Content-Length' not in self.headers/elif:not isinstance(self.request_handler.server, socketserver.ThreadingMixIn) {lead}
Persistent connections require threading server.

## ServerHandler.cleanup_headers#if:self.headers.get('Connection') == 'close' {lead}
Mark the connection for closing if it's set as such above or if the
application sent the header.

## WSGIRequestHandler.address_string#return {lead}
Short-circuit parent method to not call socket.getfqdn

## WSGIRequestHandler.log_message#if:args[1][0] == '4'/if:args[0].startswith('\x16\x03') {lead}
0x16 = Handshake, 0x03 = SSL 3.0 or TLS 1.x

## WSGIRequestHandler.get_environ#for:k in self.headers {lead}
Strip all headers with underscores in the name before constructing
the WSGI environ. This prevents header-spoofing based on ambiguity
between underscores and dashes both normalized to underscores in WSGI
env vars. Nginx and Apache 2.4+ both do this as well.

## WSGIRequestHandler.handle_one_request {doc}
Copy of WSGIRequestHandler.handle() but with different ServerHandler

## WSGIRequestHandler.handle_one_request#if:not self.parse_request() {trail}
An error code has been sent, just exit

## WSGIRequestHandler.handle_one_request#assign:handler.request_handler {trail}
backpointer for logging & connection closing

## run#if:threading~2/assign:httpd.daemon_threads {lead}
ThreadingMixIn.daemon_threads indicates how threads will behave on an
abrupt shutdown; like quitting the server by the user or restarting
by the auto-reloader. True means the server will not wait for thread
termination before it quits. This will make auto-reloader faster
and will prevent the need to kill the server manually if a thread
isn't terminating correctly.
