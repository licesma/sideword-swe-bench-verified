---
style: plain
---

## ASGIRequest {doc}

    Custom request subclass that decodes from an ASGI-standard request dict
    and wraps request body handling.
    

## ASGIRequest.body_receive_timeout {lead}
Number of seconds until a Request gives up on trying to read a request
body and aborts.

## ASGIRequest.path_info {lead}
TODO: Better is-prefix checking, slash handling?

## ASGIRequest.__init__#if:self.script_name {lead}
The Django path is different from ASGI scope path args, it should
combine with script name.

## ASGIRequest.method {lead}
HTTP basics.

## ASGIRequest.__init__#assign:query_string {lead}
Ensure query string is encoded correctly.

## ASGIRequest.META#key:wsgi.multithread {lead}
WSGI-expecting code will need these for a while

## ASGIRequest.__init__#for:name, value in self.scope.get('headers', []) {lead}
Headers go into META.

## ASGIRequest.__init__#for:name, value in self.scope.get('headers', [])/assign:value {lead}
HTTP/2 say only ASCII chars are allowed in headers, but decode
latin1 just in case.

## ASGIRequest.__init__#call:self._set_content_type_params {lead}
Pull out request encoding, if provided.

## ASGIRequest._stream {lead}
Directly assign the body file to be our stream.

## ASGIRequest.__init__#assign:self.resolver_match~2 {lead}
Other bits.

## ASGIHandler {doc}
Handler for ASGI requests.

## ASGIHandler.chunk_size {lead}
Size to chunk response bodies into for multiple response messages.

## ASGIHandler.__call__ {doc}

        Async entrypoint - parses the request and hands off to get_response.
        

## ASGIHandler.__call__#if:scope['type'] != 'http' {lead}
Serve only HTTP connections.
FIXME: Allow to override this.

## ASGIHandler.handle {doc}

        Handles the ASGI request. Called via the __call__ method.
        

## ASGIHandler.handle#try {lead}
Receive the HTTP request body as a stream object.

## ASGIHandler.handle#call:set_script_prefix {lead}
Request is complete and can be served.

## ASGIHandler.handle#assign:request, error_response {lead}
Get the request and check for basic issues.

## ASGIHandler.handle#assign:response {lead}
Get the response, using the async mode of BaseHandler.

## ASGIHandler.handle#if:isinstance(response, FileResponse) {lead}
Increase chunk size on file responses (ASGI servers handles low-level
chunking).

## ASGIHandler.handle#call:self.send_response {lead}
Send the response.

## ASGIHandler.read_body {doc}
Reads an HTTP body from an ASGI connection.

## ASGIHandler.read_body#assign:body_file {lead}
Use the tempfile that auto rolls-over to a disk file as it fills up.

## ASGIHandler.read_body#while:True/if:message['type'] == 'http.disconnect'/raise:RequestAborted {lead}
Early client disconnect.

## ASGIHandler.read_body#while:True/if:'body' in message {lead}
Add a body chunk from the message, if provided.

## ASGIHandler.read_body#while:True/if:not message.get('more_body', False) {lead}
Quit out if that's the end.

## ASGIHandler.create_request {doc}

        Create the Request object and returns either (request, None) or
        (None, response) if there is an error response.
        

## ASGIHandler.handle_uncaught_exception {doc}
Last-chance handler for exceptions.

## ASGIHandler.handle_uncaught_exception#try {lead}
There's no WSGI server to catch the exception further up
if this fails, so translate it into a plain text response.

## ASGIHandler.send_response {doc}
Encode and send a response out over ASGI.

## ASGIHandler.send_response#assign:response_headers {lead}
Collect cookies into headers. Have to preserve header case as there
are some non-RFC compliant clients that require e.g. Content-Type.

## ASGIHandler.send_response#call:send {lead}
Initial response message.

## ASGIHandler.send_response#if:response.streaming {lead}
Streaming responses need to be pinned to their iterator.

## ASGIHandler.send_response#if:response.streaming/for:part in response {lead}
Access `__iter__` and not `streaming_content` directly in case
it has been overridden in a subclass.

## ASGIHandler.send_response#if:response.streaming/for:part in response/for:chunk, _ in self.chunk_bytes(part)/call:send {lead}
Ignore "more" as there may be more parts; instead,
use an empty final closing message with False.

## ASGIHandler.send_response#if:response.streaming/call:send {lead}
Final closing message.

## ASGIHandler.send_response#if:response.streaming/else {lead}
Other responses just need chunking.

## ASGIHandler.send_response#if:response.streaming/else/for:chunk, last in self.chunk_bytes(response.content) {lead}
Yield chunks of response.

## ASGIHandler.chunk_bytes {doc}

        Chunks some data up so it can be sent in reasonable size messages.
        Yields (chunk, last_chunk) tuples.
        

## ASGIHandler.get_script_prefix {doc}

        Return the script prefix to use from either the scope or a setting.
        
