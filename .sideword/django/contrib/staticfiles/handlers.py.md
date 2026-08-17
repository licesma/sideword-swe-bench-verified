---
style: plain
---

## StaticFilesHandler {doc}

    WSGI middleware that intercepts calls to the static files directory, as
    defined by the STATIC_URL setting, and serves those files.
    

## StaticFilesHandler.handles_files {lead}
May be used to differentiate between handler types (e.g. in a
request_finished signal)

## StaticFilesHandler._should_handle {doc}

        Checks if the path should be handled. Ignores the path if:

        * the host is provided as part of the base_url
        * the request's path isn't under the media path (or equal)
        

## StaticFilesHandler.file_path {doc}

        Returns the relative path to the media file on disk for the given URL.
        

## StaticFilesHandler.serve {doc}

        Actually serves the request path.
        
