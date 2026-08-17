---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}
Utilities for generating new Python code at runtime.

## make_function_with_signature {doc}

    Make a new function from an existing function but with the desired
    signature.

    The desired signature must of course be compatible with the arguments
    actually accepted by the input function.

    The ``args`` are strings that should be the names of the positional
    arguments.  ``kwargs`` can map names of keyword arguments to their
    default values.  It may be either a ``dict`` or a list of ``(keyword,
    default)`` tuples.

    If ``varargs`` is a string it is added to the positional arguments as
    ``*<varargs>``.  Likewise ``varkwargs`` can be the name for a variable
    keyword argument placeholder like ``**<varkwargs>``.

    If not specified the name of the new function is taken from the original
    function.  Otherwise, the ``name`` argument can be used to specify a new
    name.

    Note, the names may only be valid Python variable names.
    

## make_function_with_signature#for:item in itertools.chain(args, iter_kwargs) {lead}
Check that all the argument names are valid

## make_function_with_signature#for:idx, item in enumerate(key_args) {lead}
Make local variables to handle setting the default args

## make_function_with_signature#assign:lineno {lead}
Subtract 2 from the line number since the length of the template itself
is two lines.  Therefore we have to subtract those off in order for the
pointer in tracebacks from __{name}__func to point to the right spot.

## make_function_with_signature#assign:template {lead}
The lstrip is in case there were *no* positional arguments (a rare case)
in any context this will actually be used...
