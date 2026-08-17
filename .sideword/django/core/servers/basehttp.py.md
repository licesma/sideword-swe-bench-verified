---
style: plain
---

## <module> {doc}

HTTP server that implements the Python WSGI protocol (PEP 333, rev 1.21).

Based on wsgiref.simple_server which is part of the standard library since 2.5.

This is a simple server for use in testing or debugging Django apps. It hasn't
been reviewed for security issues. DON'T USE IT FOR PRODUCTION USE!


## get_internal_wsgi_application {doc}

    Loads and returns the WSGI application as configured by the user in
    ``settings.WSGI_APPLICATION``. With the default ``startproject`` layout,
    this will be the ``application`` object in ``projectname/wsgi.py``.

    This function, and the ``WSGI_APPLICATION`` setting itself, are only useful
    for Django's internal server (runserver); external WSGI servers should just
    be configured to point to the correct application object directly.

    If settings.WSGI_APPLICATION is not set (is ``None``), we just return
    whatever ``django.core.wsgi.get_wsgi_application`` returns.
    

## WSGIServer {doc}
BaseHTTPServer that implements the Python WSGI protocol

## WSGIServer.server_bind {doc}
Override server_bind to store the server name.

## ServerHandler {lead}
Inheriting from object required on Python 2.

## ServerHandler.handle_error#if:not is_broken_pipe_error() {lead}
Ignore broken pipe errors, otherwise pass on

## WSGIRequestHandler.address_string#return {lead}
Short-circuit parent method to not call socket.getfqdn

## WSGIRequestHandler.log_message#if:args[1][0] == '4'/if:args[0].startswith(str('\x16\x03')) {lead}
0x16 = Handshake, 0x03 = SSL 3.0 or TLS 1.x

## WSGIRequestHandler.get_environ#for:k, v in self.headers.items() {lead}
Strip all headers with underscores in the name before constructing
the WSGI environ. This prevents header-spoofing based on ambiguity
between underscores and dashes both normalized to underscores in WSGI
env vars. Nginx and Apache 2.4+ both do this as well.

## WSGIRequestHandler.handle {doc}
Copy of WSGIRequestHandler, but with different ServerHandler

## WSGIRequestHandler.handle#if:not self.parse_request() {trail}
An error code has been sent, just exit

## WSGIRequestHandler.handle#assign:handler.request_handler {trail}
backpointer for logging

## run#if:threading~2/assign:httpd.daemon_threads {lead}
ThreadingMixIn.daemon_threads indicates how threads will behave on an
abrupt shutdown; like quitting the server by the user or restarting
by the auto-reloader. True means the server will not wait for thread
termination before it quits. This will make auto-reloader faster
and will prevent the need to kill the server manually if a thread
isn't terminating correctly.
