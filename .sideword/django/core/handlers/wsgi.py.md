---
style: plain
---

## <module>#assign:ISO_8859_1, UTF_8 {lead}
encode() and decode() expect the charset to be a native string.

## LimitedStream {doc}

    LimitedStream wraps another stream in order to not allow reading from it
    past specified amount of bytes.
    

## LimitedStream.read#if:size is None/else {trail}
size >= len(self.buffer)

## LimitedStream.readline#while:b'\n' not in self.buffer and (size is None or len(self.buffer) < size)/if:size/assign:chunk {lead}
since size is not None here, len(self.buffer) < size

## WSGIRequest.__init__#if:not path_info/assign:path_info {lead}
Sometimes PATH_INFO exists, but is empty (e.g. accessing
the SCRIPT_NAME URL without a trailing slash). We really need to
operate as if they'd requested '/'. Not amazingly nice to force
the path like this, but should be harmless.

## WSGIRequest.path {lead}
be careful to only replace the first slash in the path because of
http://test/something and http://test//something being different as
stated in http://www.ietf.org/rfc/rfc2396.txt

## WSGIRequest.GET#assign:raw_query_string {lead}
The WSGI spec says 'QUERY_STRING' may be absent.

## get_path_info {doc}

    Returns the HTTP request's PATH_INFO as a unicode string.
    

## get_script_name {doc}

    Returns the equivalent of the HTTP request's SCRIPT_NAME environment
    variable. If Apache mod_rewrite has been used, returns what would have been
    the script name prior to any rewriting (so it's the script name as seen
    from the client's perspective), unless the FORCE_SCRIPT_NAME setting is
    set (to anything).
    

## get_script_name#assign:script_url {lead}
If Apache's mod_rewrite had a whack at the URL, Apache set either
SCRIPT_URL or REDIRECT_URL to the full resource URL before applying any
rewrites. Unfortunately not every Web server (lighttpd!) passes this
information through all the time, so FORCE_SCRIPT_NAME, above, is still
needed.

## get_script_name#if:script_url/if:b'//' in script_url/assign:script_url {lead}
mod_wsgi squashes multiple successive slashes in PATH_INFO,
do the same with script_url before manipulating paths (#17133).

## get_bytes_from_wsgi {doc}

    Get a value from the WSGI environ dictionary as bytes.

    key and default should be str objects. Under Python 2 they may also be
    unicode objects provided they only contain ASCII characters.
    

## get_bytes_from_wsgi#return {lead}
Under Python 3, non-ASCII values in the WSGI environ are arbitrarily
decoded with ISO-8859-1. This is wrong for Django websites where UTF-8
is the default. Re-encode to recover the original bytestring.

## get_str_from_wsgi {doc}

    Get a value from the WSGI environ dictionary as str.

    key and default should be str objects. Under Python 2 they may also be
    unicode objects provided they only contain ASCII characters.
    
