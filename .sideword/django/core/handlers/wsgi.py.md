---
style: plain
---

## LimitedStream {doc}
Wrap another stream to disallow reading it past a number of bytes.

## LimitedStream.read#if:size is None/else {trail}
size >= len(self.buffer)

## LimitedStream.readline#while:b'\n' not in self.buffer and (size is None or len(self.buffer) < size)/if:size/assign:chunk {lead}
since size is not None here, len(self.buffer) < size

## WSGIRequest.__init__#assign:path_info {lead}
If PATH_INFO is empty (e.g. accessing the SCRIPT_NAME URL without a
trailing slash), operate as if '/' was requested.

## WSGIRequest.path {lead}
be careful to only replace the first slash in the path because of
http://test/something and http://test//something being different as
stated in https://www.ietf.org/rfc/rfc2396.txt

## WSGIRequest.__init__#call:self._set_content_type_params {lead}
Set content_type, content_params, and encoding.

## WSGIRequest.GET#assign:raw_query_string {lead}
The WSGI spec says 'QUERY_STRING' may be absent.

## WSGIHandler.__call__#if:getattr(response, 'file_to_stream', None) is not None and environ.get('wsgi.file_wrapper')/assign:response.file_to_stream.close {lead}
If `wsgi.file_wrapper` is used the WSGI server does not call
.close on the response, but on the file wrapper. Patch it to use
response.close instead which takes care of closing all files.

## get_path_info {doc}
Return the HTTP request's PATH_INFO as a string.

## get_script_name {doc}

    Return the equivalent of the HTTP request's SCRIPT_NAME environment
    variable. If Apache mod_rewrite is used, return what would have been
    the script name prior to any rewriting (so it's the script name as seen
    from the client's perspective), unless the FORCE_SCRIPT_NAME setting is
    set (to anything).
    

## get_script_name#assign:script_url {lead}
If Apache's mod_rewrite had a whack at the URL, Apache set either
SCRIPT_URL or REDIRECT_URL to the full resource URL before applying any
rewrites. Unfortunately not every web server (lighttpd!) passes this
information through all the time, so FORCE_SCRIPT_NAME, above, is still
needed.

## get_script_name#if:script_url/if:b'//' in script_url/assign:script_url {lead}
mod_wsgi squashes multiple successive slashes in PATH_INFO,
do the same with script_url before manipulating paths (#17133).

## get_bytes_from_wsgi {doc}

    Get a value from the WSGI environ dictionary as bytes.

    key and default should be strings.
    

## get_bytes_from_wsgi#return {lead}
Non-ASCII values in the WSGI environ are arbitrarily decoded with
ISO-8859-1. This is wrong for Django websites where UTF-8 is the default.
Re-encode to recover the original bytestring.

## get_str_from_wsgi {doc}

    Get a value from the WSGI environ dictionary as str.

    key and default should be str objects.
    
