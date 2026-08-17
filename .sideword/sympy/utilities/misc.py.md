---
style: plain
---

## <module> {doc}
Miscellaneous stuff that does not really fit anywhere else.

## Undecidable#pass {lead}
an error to be raised when a decision cannot be made definitively
where a definitive answer is needed

## filldedent {doc}

    Strips leading and trailing empty lines from a copy of ``s``, then dedents,
    fills and returns it.

    Empty line stripping serves to deal with docstrings like this one that
    start with a newline after the initial triple quote, inserting an empty
    line at the beginning of the string.

    Additional keyword arguments will be passed to ``textwrap.fill()``.

    See Also
    ========
    strlines, rawlines

    

## strlines#if:'\\' in s {trail}
use r-string

## strlines#if:short and len(out) == 1/return {trail}
strip bounding (\n...\n)

## rawlines#if:any(li.endswith(' ') for li in lines) or '\\' in s or all(triple)/assign:trailing {lead}
add on the newlines

## HASH_RANDOMIZATION {lead}
XXX: PyPy does not support hash randomization

## debug_decorator {doc}
If SYMPY_DEBUG is True, it will print a nice execution tree with
    arguments and results of all decorated functions, else do nothing.
    

## debug_decorator.maketree#assign:r {lead}
If there is a bug and the algorithm enters an infinite loop, enable the
following lines. It will print the names and parameters of all major functions
that are called, *before* they are called
from functools import reduce
print("%s%s %s%s" % (_debug_iter, reduce(lambda x, y: x + y, \
   map(lambda x: '-', range(1, 2 + _debug_iter))), f.__name__, args))

## debug {doc}

    Print ``*args`` if SYMPY_DEBUG is True, else do nothing.
    

## find_executable {doc}
Try to find 'executable' in the directories listed in 'path' (a
    string listing directories separated by 'os.pathsep'; defaults to
    os.environ['PATH']).  Returns the complete filename or None if not
    found
    

## find_executable#if:os.name == 'os2'/if:not ext {lead}
executable files on OS/2 can have an arbitrary extension, but
.exe is automatically appended if no dot is present in the name

## ordinal {doc}
Return ordinal number string of num, e.g. 1 becomes 1st.
    

## ordinal#assign:n {lead}
modified from https://codereview.stackexchange.com/questions/41298/producing-ordinal-numbers
