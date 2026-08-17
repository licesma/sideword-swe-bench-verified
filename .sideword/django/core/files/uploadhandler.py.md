---
style: plain
---

## <module> {doc}

Base file upload handler classes, and the built-in concrete subclasses


## UploadFileException {doc}

    Any error having to do with uploading files.
    

## StopUpload {doc}

    This exception is raised when an upload must abort.
    

## StopUpload.__init__ {doc}

        If ``connection_reset`` is ``True``, Django knows will halt the upload
        without consuming the rest of the upload. This will cause the browser to
        show a "connection reset" error.
        

## SkipFile {doc}

    This exception is raised by an upload handler that wants to skip a given file.
    

## StopFutureHandlers {doc}

    Upload handlers that have handled a file and do not want future handlers to
    run should raise this exception instead of returning None.
    

## FileUploadHandler {doc}

    Base class for streaming upload handlers.
    

## FileUploadHandler.chunk_size {trail}
: The default chunk size is 64 KB.

## FileUploadHandler.handle_raw_input {doc}

        Handle the raw input from the client.

        Parameters:

            :input_data:
                An object that supports reading via .read().
            :META:
                ``request.META``.
            :content_length:
                The (integer) value of the Content-Length header from the
                client.
            :boundary: The boundary from the Content-Type header. Be sure to
                prepend two '--'.
        

## FileUploadHandler.new_file {doc}

        Signal that a new file has been started.

        Warning: As with any data from the client, you should not trust
        content_length (and sometimes won't even get it).
        

## FileUploadHandler.receive_data_chunk {doc}

        Receive data from the streamed upload parser. ``start`` is the position
        in the file of the chunk.
        

## FileUploadHandler.file_complete {doc}

        Signal that a file has completed. File size corresponds to the actual
        size accumulated by all the chunks.

        Subclasses should return a valid ``UploadedFile`` object.
        

## FileUploadHandler.upload_complete {doc}

        Signal that the upload is complete. Subclasses should perform cleanup
        that is necessary for this handler.
        

## FileUploadHandler.upload_interrupted {doc}

        Signal that the upload was interrupted. Subclasses should perform
        cleanup that is necessary for this handler.
        

## TemporaryFileUploadHandler {doc}

    Upload handler that streams data into a temporary file.
    

## TemporaryFileUploadHandler.new_file {doc}

        Create the file object to append to as data is coming in.
        

## MemoryFileUploadHandler {doc}

    File upload handler to stream uploads into memory (used for small files).
    

## MemoryFileUploadHandler.handle_raw_input {doc}

        Use the content_length to signal whether or not this handler should be
        used.
        

## MemoryFileUploadHandler.activated {lead}
Check the content-length header to see if we should
If the post is too large, we cannot use the Memory handler.

## MemoryFileUploadHandler.receive_data_chunk {doc}
Add the data to the BytesIO file.

## MemoryFileUploadHandler.file_complete {doc}
Return a file object if this handler is activated.
