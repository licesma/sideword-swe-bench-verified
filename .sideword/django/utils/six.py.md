---
style: plain
---

## <module> {doc}
Utilities for writing code that runs on Python 2 and 3

## <module>#import:__future__ {lead}
Copyright (c) 2010-2015 Benjamin Peterson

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

## _LazyDescr.__get__#call:setattr/arg:obj {trail}
Invokes __set__.

## _LazyDescr.__get__#try/call:delattr {lead}
This is a bit ugly, but it avoids running this again by
removing this descriptor.

## _LazyModule._moved_attributes {lead}
Subclasses should override this

## _SixMetaPathImporter {doc}

    A meta path importer to import six.moves and its submodules.

    This class implements a PEP302 finder and loader. It should be compatible
    with Python 2.5 and all existing versions of Python3
    

## _SixMetaPathImporter.load_module#try/return {lead}
in case of a reload

## _SixMetaPathImporter.is_package {doc}

        Return true, if the named module is a package.

        We need this method to get correct spec objects with
        Python 3.4 (see PEP451)
        

## _SixMetaPathImporter.get_code {doc}
Return None

        Required, if is_package is implemented

## _SixMetaPathImporter.get_code#call:self.__get_module/arg:fullname {trail}
eventually raises ImportError

## _SixMetaPathImporter.get_source {trail}
same as get_code

## _MovedItems {doc}
Lazy loading of moved objects

## _MovedItems.__path__ {trail}
mark as package

## <module>#if:sys.platform == "win32" {lead}
Add windows specific modules.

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

## Module_six_moves_urllib.__path__ {trail}
mark as package

## add_move {doc}
Add an item to six.moves.

## remove_move {doc}
Remove item from six.moves.

## b~2 {post}
Workaround for standalone backslash

## exec_ {doc}
Execute code in a namespace.

## print_~1 {doc}
The new-style print function for Python 2.4 and 2.5.

## print_.write#if:isinstance(fp, file) and isinstance(data, unicode) and fp.encoding is not None {lead}
If the file has an encoding, encode unicode with it.

## with_metaclass {doc}
Create a base class with a metaclass.

## with_metaclass.metaclass {lead}
This requires a bit of explanation: the basic idea is to make a dummy
metaclass for one level of class instantiation that replaces itself with
the actual metaclass.

## add_metaclass {doc}
Class decorator for creating a class with a metaclass.

## python_2_unicode_compatible {doc}

    A decorator that defines __unicode__ and __str__ methods under Python 2.
    Under Python 3 it does nothing.

    To support Python 2 and 3 with a single code base, define a __str__ method
    returning text and apply this decorator to the class.
    

## __path__ {lead}
Complete the moves implementation.
This code is at the end of this module to speed up module loading.
Turn this module into a package.

## __path__ {trail}
required for PEP 302 and PEP 451

## __package__ {trail}
see PEP 366 @ReservedAssignment

## <module>#if:globals().get("__spec__") is not None/assign:__spec__.submodule_search_locations {trail}
PEP 451 @UndefinedVariable

## <module>#if:sys.meta_path {lead}
Remove other six meta path importers, since they cause problems. This can
happen if six is removed from sys.modules and then reloaded. (Setuptools does
this for some reason.)

## <module>#if:sys.meta_path/for:i, importer in enumerate(sys.meta_path)/if:type(importer).__name__ == "_SixMetaPathImporter" and importer.name == __name__ {lead}
Here's some real nastiness: Another "instance" of the six module might
be floating around. Therefore, we can't use isinstance() to check for
the six meta path importer, since the other six instance will have
inserted an importer with different class.

## <module>#call:sys.meta_path.append {lead}
Finally, add the importer to the meta path import hook.

## <module>#if:PY3~7 {lead}
\## Additional customizations for Django ###

## <module>#if:PY3~7/else/if:sys.platform.startswith('java') {lead}
memoryview and buffer are not strictly equivalent, but should be fine for
django core usage (mainly BinaryField). However, Jython doesn't support
buffer (see http://bugs.jython.org/issue1521), so we have to be careful.
