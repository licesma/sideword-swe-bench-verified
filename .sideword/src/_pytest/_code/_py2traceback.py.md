---
style: plain
---

## <module>#import:__future__~1 {lead}
copied from python-2.7.3's traceback.py
CHANGES:
- some_str is replaced, trying to create unicode strings


## format_exception_only {doc}
Format the exception part of a traceback.

    The arguments are the exception type and value such as given by
    sys.last_type and sys.last_value. The return value is a list of
    strings, each ending in a newline.

    Normally, the list contains a single string; however, for
    SyntaxError exceptions, it contains several lines that (when
    printed) display detailed information about where the syntax
    error occurred.

    The message indicating which exception occurred is always the last
    string in the list.

    

## format_exception_only#if:isinstance(etype, BaseException) or isinstance(etype, types.InstanceType) or etype is None or type(etype) is str {lead}
An instance should not have a meaningful value parameter, but
sometimes does, particularly for string exceptions, such as
>>> raise string1, string2  # deprecated

Clear these out first because issubtype(string1, SyntaxError)
would throw another exception and mask the original problem.

## format_exception_only#assign:lines {lead}
It was a syntax error; show exactly where the problem was found.

## format_exception_only#try/else/if:badline is not None/if:isinstance(badline, bytes) {trail}
python 2 only

## format_exception_only#try/else/if:badline is not None/if:offset is not None/assign:caretspace~2 {lead}
non-space whitespace (likes tabs) must be kept for alignment

## format_exception_only#try/else/if:badline is not None/if:offset is not None/call:lines.append {lead}
only three spaces to account for offset1 == pos 0

## _format_final_exc_line {doc}
Return a list of a single line -- normal case for format_exception_only
