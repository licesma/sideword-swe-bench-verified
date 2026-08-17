---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## SAMPSimpleXMLRPCRequestHandler {doc}

    XMLRPC handler of Standard Profile requests.
    

## SAMPSimpleXMLRPCRequestHandler.do_POST {doc}

        Handles the HTTP POST request.

        Attempts to interpret all HTTP POST requests as XML-RPC calls,
        which are forwarded to the server's ``_dispatch`` method for
        handling.
        

## SAMPSimpleXMLRPCRequestHandler.do_POST#if:not self.is_rpc_path_valid() {lead}
Check that the path is legal

## SAMPSimpleXMLRPCRequestHandler.do_POST#try/assign:max_chunk_size {lead}
Get arguments by reading body of request.
We read this in chunks to avoid straining
socket.read(); around the 10 or 15Mb mark, some platforms
begin to have problems (bug #792570).

## SAMPSimpleXMLRPCRequestHandler.do_POST#try/if:data is None/return {trail}
response has been sent

## SAMPSimpleXMLRPCRequestHandler.do_POST#try/assign:response {lead}
In previous versions of SimpleXMLRPCServer, _dispatch
could be overridden in this class, instead of in
SimpleXMLRPCDispatcher. To maintain backwards compatibility,
check to see if a subclass implements _dispatch and dispatch
using that method if present.

## SAMPSimpleXMLRPCRequestHandler.do_POST#try/except:Exception/call:self.send_response {lead}
This should only happen if the module is buggy
internal error, report as HTTP server error

## SAMPSimpleXMLRPCRequestHandler.do_POST#try/except:Exception/if:hasattr(self.server, "_send_traceback_header") and self.server._send_traceback_header {lead}
Send information about the exception if requested

## SAMPSimpleXMLRPCRequestHandler.do_POST#try/else/call:self.send_response {lead}
got a valid XML RPC response

## ThreadingXMLRPCServer {doc}

    Asynchronous multithreaded XMLRPC server.
    
