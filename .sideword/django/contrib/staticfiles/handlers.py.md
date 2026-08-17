---
style: plain
---

## StaticFilesHandlerMixin {doc}

    Common methods used by WSGI and ASGI handlers.
    

## StaticFilesHandlerMixin.handles_files {lead}
May be used to differentiate between handler types (e.g. in a
request_finished signal)

## StaticFilesHandlerMixin.load_middleware#pass {lead}
Middleware are already loaded for self.application; no need to reload
them for self.

## StaticFilesHandlerMixin._should_handle {doc}

        Check if the path should be handled. Ignore the path if:
        * the host is provided as part of the base_url
        * the request's path isn't under the media path (or equal)
        

## StaticFilesHandlerMixin.file_path {doc}

        Return the relative path to the media file on disk for the given URL.
        

## StaticFilesHandlerMixin.serve {doc}
Serve the request path.

## StaticFilesHandler {doc}

    WSGI middleware that intercepts calls to the static files directory, as
    defined by the STATIC_URL setting, and serves those files.
    

## ASGIStaticFilesHandler {doc}

    ASGI application which wraps another and intercepts requests for static
    files, passing them off to Django's static file serving.
    

## ASGIStaticFilesHandler.__call__#if:scope['type'] == 'http' and self._should_handle(scope['path']) {lead}
Only even look at HTTP requests

## ASGIStaticFilesHandler.__call__#if:scope['type'] == 'http' and self._should_handle(scope['path'])/return {lead}
Serve static content
(the one thing super() doesn't do is __call__, apparently)

## ASGIStaticFilesHandler.__call__#return {lead}
Hand off to the main app
