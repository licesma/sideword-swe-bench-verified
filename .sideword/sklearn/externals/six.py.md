---
style: plain
---

## <module> {doc}
Utilities for writing code that runs on Python 2 and 3

## <module>#import:operator {lead}
Copyright (c) 2010-2013 Benjamin Peterson

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## PY2 {lead}
Useful for very coarse version differentiation.

## <module>#if:PY3~1/else/if:sys.platform.startswith("java")/assign:MAXSIZE {lead}
Jython always uses 32 bits.

## X {lead}
It's possible to have sizeof(long) != sizeof(Py_ssize_t).

## <module>#if:PY3~1/else/if:sys.platform.startswith("java")/else/try/except:OverflowError/assign:MAXSIZE {lead}
32-bit

## <module>#if:PY3~1/else/if:sys.platform.startswith("java")/else/try/else/assign:MAXSIZE {lead}
64-bit

## _add_doc {doc}
Add documentation to a function.

## _import_module {doc}
Import module, returning the module after the last dot.

## _LazyDescr.__get__#call:delattr {lead}
This is a bit ugly, but it avoids running this again.

## _MovedItems {doc}
Lazy loading of moved objects

## Module_six_moves_urllib_parse {doc}
Lazy loading of moved objects in six.moves.urllib_parse

## Module_six_moves_urllib_error {doc}
Lazy loading of moved objects in six.moves.urllib_error

## Module_six_moves_urllib_request {doc}
Lazy loading of moved objects in six.moves.urllib_request

## Module_six_moves_urllib_response {doc}
Lazy loading of moved objects in six.moves.urllib_response

## Module_six_moves_urllib_robotparser {doc}
Lazy loading of moved objects in six.moves.urllib_robotparser

## Module_six_moves_urllib {doc}
Create a six.moves.urllib namespace that resembles the Python 3 namespace

## add_move {doc}
Add an item to six.moves.

## remove_move {doc}
Remove item from six.moves.

## iterkeys {doc}
Return an iterator over the keys of a dictionary.

## itervalues {doc}
Return an iterator over the values of a dictionary.

## iteritems {doc}
Return an iterator over the (key, value) pairs of a dictionary.

## iterlists {doc}
Return an iterator over the (key, [values]) pairs of a dictionary.

## <module>#if:PY3~4/if:sys.version_info[1] <= 1/else/assign:int2byte {lead}
This is about 2x faster than the implementation above on 3.2+

## exec_ {doc}
Execute code in a namespace.

## print_ {doc}
The new-style print function.

## with_metaclass {doc}
Create a base class with a metaclass.

## add_metaclass {doc}
Class decorator for creating a class with a metaclass.
