---
style: plain
---

## <module> {doc}

requests.exceptions
~~~~~~~~~~~~~~~~~~~

This module contains the set of Requests' exceptions.



## RequestException {doc}
There was an ambiguous exception that occurred while handling your
    request.

## RequestException.__init__ {doc}

        Initialize RequestException with `request` and `response` objects.
        

## HTTPError {doc}
An HTTP error occurred.

## ConnectionError {doc}
A Connection error occurred.

## ProxyError {doc}
A proxy error occurred.

## SSLError {doc}
An SSL error occurred.

## Timeout {doc}
The request timed out.

    Catching this error will catch both
    :exc:`~requests.exceptions.ConnectTimeout` and
    :exc:`~requests.exceptions.ReadTimeout` errors.
    

## ConnectTimeout {doc}
The request timed out while trying to connect to the remote server.

    Requests that produced this error are safe to retry.
    

## ReadTimeout {doc}
The server did not send any data in the allotted amount of time.

## URLRequired {doc}
A valid URL is required to make a request.

## TooManyRedirects {doc}
Too many redirects.

## MissingSchema {doc}
The URL schema (e.g. http or https) is missing.

## InvalidSchema {doc}
See defaults.py for valid schemas.

## InvalidURL {doc}
 The URL provided was somehow invalid. 

## ChunkedEncodingError {doc}
The server declared chunked encoding but sent an invalid chunk.

## ContentDecodingError {doc}
Failed to decode response content

## StreamConsumedError {doc}
The content for this response was already consumed

## RetryError {doc}
Custom retries logic failed

## RequestsWarning {lead}
Warnings

## RequestsWarning {doc}
Base warning for Requests.

## FileModeWarning {doc}

    A file was opened in text mode, but Requests determined its binary length.
    
