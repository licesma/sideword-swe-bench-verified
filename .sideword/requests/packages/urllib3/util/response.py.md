---
style: sphinx
---

## is_fp_closed {doc}

    Checks whether a given file-like object is closed.

    :param obj:
        The file-like object to check.
    

## is_fp_closed#try~1/return {lead}
Check via the official file-like-object way.

## is_fp_closed#try~2/return {lead}
Check if the object is a container for another file-like object that
gets released on exhaustion (e.g. HTTPResponse).

## assert_header_parsing {doc}

    Asserts whether all headers have been successfully parsed.
    Extracts encountered errors from the result of parsing headers.

    Only works on Python 3.

    :param headers: Headers to verify.
    :type headers: `httplib.HTTPMessage`.

    :raises urllib3.exceptions.HeaderParsingError:
        If parsing errors are found.
    

## assert_header_parsing#if:not isinstance(headers, httplib.HTTPMessage) {lead}
This will fail silently if we pass in the wrong kind of parameter.
To make debugging easier add an explicit check.

## assert_header_parsing#if:get_payload {trail}
Platform-specific: Python 3.

## is_response_to_head {doc}

    Checks, wether a the request of a response has been a HEAD-request.
    Handles the quirks of AppEngine.

    :param conn:
    :type conn: :class:`httplib.HTTPResponse`
    

## is_response_to_head#assign:method {lead}
FIXME: Can we do this somehow without accessing private httplib _method?

## is_response_to_head#if:isinstance(method, int) {trail}
Platform-specific: Appengine
