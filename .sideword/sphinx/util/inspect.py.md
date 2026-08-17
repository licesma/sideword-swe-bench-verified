---
style: sphinx
---

## <module> {doc}

    sphinx.util.inspect
    ~~~~~~~~~~~~~~~~~~~

    Helpers for inspecting Python modules.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#import:sphinx.pycode.ast~1/item:ast {trail}
for py35-37

## getargspec {lead}
Copied from the definition of inspect.getfullargspec from Python master,
and modified to remove the use of special flags that break decorated
callables and bound methods in the name of backwards compatibility. Used
under the terms of PSF license v2, which requires the above statement
and the following:

  Copyright (c) 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009,
  2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017 Python Software
  Foundation; All Rights Reserved

## getargspec {doc}
Like inspect.getfullargspec but supports bound methods, and wrapped
    methods.

## getargspec#if:not kwdefaults/assign:kwdefaults {lead}
compatibility with 'func.__kwdefaults__'

## getargspec#if:not defaults/assign:defaults {lead}
compatibility with 'func.__defaults__'

## unwrap {doc}
Get an original object from wrapped object (wrapped functions).

## unwrap#try/if:hasattr(obj, '__sphinx_mock__')/return {lead}
Skip unwrapping mock object to avoid RecursionError

## unwrap#try/except:ValueError/return {lead}
might be a mock object

## unwrap_all {doc}

    Get an original object from wrapped object (unwrapping partials, wrapped
    functions, and other decorators).
    

## getall {doc}
Get __all__ attribute of the module as dict.

    Return None if given *obj* does not have __all__.
    Raises AttributeError if given *obj* raises an error on accessing __all__.
    Raises ValueError if given *obj* have invalid __all__.
    

## getannotations {doc}
Get __annotations__ from given *obj* safely.

    Raises AttributeError if given *obj* raises an error on accessing __attribute__.
    

## getslots {doc}
Get __slots__ attribute of the class as dict.

    Return None if gienv *obj* does not have __slots__.
    Raises AttributeError if given *obj* raises an error on accessing __slots__.
    Raises ValueError if given *obj* have invalid __slots__.
    

## isNewType {doc}
Check the if object is a kind of NewType.

## isenumclass {doc}
Check if the object is subclass of enum.

## isenumattribute {doc}
Check if the object is attribute of enum.

## unpartial {doc}
Get an original object from partial object.

    This returns given object itself if not partial.
    

## ispartial {doc}
Check if the object is partial.

## isclassmethod {doc}
Check if the object is classmethod.

## isstaticmethod {doc}
Check if the object is staticmethod.

## isstaticmethod#if:isinstance(obj, staticmethod)/elif:cls and name/for:basecls in getattr(cls, '__mro__', [cls]) {lead}
trace __mro__ if the method is defined in parent class

.. note:: This only works well with new style classes.

## isdescriptor {doc}
Check if the object is some kind of descriptor.

## isabstractmethod {doc}
Check if the object is an abstractmethod.

## is_cython_function_or_method {doc}
Check if the object is a function or method in cython.

## isattributedescriptor {doc}
Check if the object is an attribute like descriptor.

## isattributedescriptor#if:inspect.isdatadescriptor(obj)/return {lead}
data descriptor is kind of attribute

## isattributedescriptor#if:inspect.isdatadescriptor(obj)/elif:isdescriptor(obj)/assign:unwrapped {lead}
non data descriptor

## isattributedescriptor#if:inspect.isdatadescriptor(obj)/elif:isdescriptor(obj)/if:isfunction(unwrapped) or isbuiltin(unwrapped) or inspect.ismethod(unwrapped)/return {lead}
attribute must not be either function, builtin and method

## isattributedescriptor#if:inspect.isdatadescriptor(obj)/elif:isdescriptor(obj)/if:isfunction(unwrapped) or isbuiltin(unwrapped) or inspect.ismethod(unwrapped)/elif:is_cython_function_or_method(unwrapped)/return {lead}
attribute must not be either function and method (for cython)

## isattributedescriptor#if:inspect.isdatadescriptor(obj)/elif:isdescriptor(obj)/if:isfunction(unwrapped) or isbuiltin(unwrapped) or inspect.ismethod(unwrapped)/elif:inspect.isclass(unwrapped)/return {lead}
attribute must not be a class

## isattributedescriptor#if:inspect.isdatadescriptor(obj)/elif:isdescriptor(obj)/if:isfunction(unwrapped) or isbuiltin(unwrapped) or inspect.ismethod(unwrapped)/elif:isinstance(unwrapped, (ClassMethodDescriptorType, MethodDescriptorType, WrapperDescriptorType))/return {lead}
attribute must not be a method descriptor

## isattributedescriptor#if:inspect.isdatadescriptor(obj)/elif:isdescriptor(obj)/if:isfunction(unwrapped) or isbuiltin(unwrapped) or inspect.ismethod(unwrapped)/elif:type(unwrapped).__name__ == "instancemethod"/return {lead}
attribute must not be an instancemethod (C-API)

## is_singledispatch_function {doc}
Check if the object is singledispatch function.

## is_singledispatch_method {doc}
Check if the object is singledispatch method.

## is_singledispatch_method#try/except:ImportError {trail}
py35-37

## isfunction {doc}
Check if the object is function.

## isbuiltin {doc}
Check if the object is builtin.

## isroutine {doc}
Check is any kind of function or method.

## iscoroutinefunction {doc}
Check if the object is coroutine-function.

## iscoroutinefunction#assign:obj {lead}
unwrap staticmethod, classmethod and partial (except wrappers)

## iscoroutinefunction#if:hasattr(obj, '__code__') and inspect.iscoroutinefunction(obj)/return {lead}
check obj.__code__ because iscoroutinefunction() crashes for custom method-like
objects (see https://github.com/sphinx-doc/sphinx/issues/6605)

## isproperty {doc}
Check if the object is property.

## isproperty#if:sys.version_info > (3, 8)/import:functools/item:cached_property {trail}
cached_property is available since py3.8

## isgenericalias {doc}
Check if the object is GenericAlias.

## isgenericalias#if:hasattr(typing, '_GenericAlias') and isinstance(obj, typing._GenericAlias) {lead}
only for py37+

## isgenericalias#if:hasattr(typing, '_GenericAlias') and isinstance(obj, typing._GenericAlias)/elif:hasattr(types, 'GenericAlias') and isinstance(obj, types.GenericAlias) {trail}
only for py39+

## isgenericalias#if:hasattr(typing, '_GenericAlias') and isinstance(obj, typing._GenericAlias)/elif:hasattr(typing, '_SpecialGenericAlias') and isinstance(obj, typing._SpecialGenericAlias) {trail}
for py39+

## safe_getattr {doc}
A getattr() that turns all exceptions into AttributeErrors.

## safe_getattr#try/except:Exception/try {lead}
sometimes accessing a property raises an exception (e.g.
NotImplementedError), so let's try to read the attribute directly

## safe_getattr#try/except:Exception/try/return {lead}
In case the object does weird things with attribute access
such that accessing `obj.__dict__` may raise an exception

## safe_getattr#try/except:Exception/if:defargs {lead}
this is a catch-all for all the weird things that some modules do
with attribute access

## safe_getmembers {doc}
A version of inspect.getmembers() that uses safe_getattr().

## object_description {doc}
A repr() implementation that returns text safe to use in reST context.

## object_description#if:isinstance(object, dict)/try/except:Exception/pass {trail}
Cannot sort dict keys, fall back to generic repr

## object_description#if:isinstance(object, set)/try/except:TypeError/pass {trail}
Cannot sort set values, fall back to generic repr

## object_description#if:isinstance(object, frozenset)/try/except:TypeError/pass {trail}
Cannot sort frozenset values, fall back to generic repr

## object_description#assign:s {lead}
Strip non-deterministic memory addresses such as
``<__main__.A at 0x7f68cb685710>``

## is_builtin_class_method#try~1/except:AttributeError/return {lead}
no __mro__, assume the object has no methods as we know them

## _should_unwrap {doc}
Check the function should be unwrapped on getting signature.

## _should_unwrap#if:safe_getattr(subject, '__globals__', None) and subject.__globals__.get('__name__') == 'contextlib' and subject.__globals__.get('__file__') == contextlib.__file__/return {lead}
contextmanger should be unwrapped

## signature {doc}
Return a Signature object for the given *subject*.

    :param bound_method: Specify *subject* is a bound method or not
    :param follow_wrapped: Same as ``inspect.signature()``.
    

## signature#try~1/try/except:ValueError/assign:signature {lead}
follow built-in wrappers up (ex. functools.lru_cache)

## signature#try~1/except:IndexError/if:hasattr(subject, '_partialmethod') {lead}
Until python 3.6.4, cpython has been crashed on inspection for
partialmethods not having any arguments.
https://bugs.python.org/issue33009

## signature#try~2/assign:annotations {lead}
Resolve annotations using ``get_type_hints()`` and type_aliases.

## signature#try~2/except:Exception/pass {lead}
``get_type_hints()`` does not support some kind of objects like partial,
ForwardRef and so on.

## signature#if:bound_method/if:inspect.ismethod(subject)/pass {lead}
``inspect.signature()`` considers the subject is a bound method and removes
first argument from signature.  Therefore no skips are needed here.

## signature#return {lead}
To allow to create signature object correctly for pure python functions,
pass an internal parameter __validate_parameters__=False to Signature

For example, this helps a function having a default value `inspect._empty`.
refs: https://github.com/sphinx-doc/sphinx/issues/7935

## evaluate_signature {doc}
Evaluate unresolved type annotations in a signature object.

## evaluate_signature.evaluate_forwardref {doc}
Evaluate a forward reference.

## evaluate_signature.evaluate {doc}
Evaluate unresolved type annotation.

## evaluate_signature.evaluate#try/if:isinstance(annotation, str)/if:isinstance(annotation, ForwardRef)/elif:isinstance(annotation, str)/assign:ref {lead}
might be a ForwardRef'ed annotation in overloaded functions

## evaluate_signature.evaluate#try/except:(NameError, TypeError)/pass {lead}
failed to evaluate type. skipped.

## stringify_signature {doc}
Stringify a Signature object.

    :param show_annotation: Show annotation in result
    

## stringify_signature#for:param in sig.parameters.values()/if:param.kind != param.POSITIONAL_ONLY and last_kind == param.POSITIONAL_ONLY/call:args.append {lead}
PEP-570: Separator for Positional Only Parameter: /

## stringify_signature#for:param in sig.parameters.values()/if:param.kind == param.KEYWORD_ONLY and last_kind in (param.POSITIONAL_OR_KEYWORD, param.POSITIONAL_ONLY, None)/call:args.append {lead}
PEP-3102: Separator for Keyword Only Parameter: *

## stringify_signature#if:last_kind == Parameter.POSITIONAL_ONLY/call:args.append {lead}
PEP-570: Separator for Positional Only Parameter: /

## signature_from_str {doc}
Create a Signature object from string.

## signature_from_ast {doc}
Create a Signature object from AST *node*.

## Signature {doc}
The Signature object represents the call signature of a callable object and
    its return annotation.
    

## Signature.__init__#if:isinstance(subject, type) and is_builtin_class_method(subject, "__new__") and is_builtin_class_method(subject, "__init__") {lead}
check subject is not a built-in class (ex. int, str)

## Signature.__init__#try~1/except:IndexError/if:hasattr(subject, '_partialmethod') {lead}
Until python 3.6.4, cpython has been crashed on inspection for
partialmethods not having any arguments.
https://bugs.python.org/issue33009

## Signature.__init__#try~2/except:Exception/assign:self.annotations {lead}
get_type_hints() does not support some kind of objects like partial,
ForwardRef and so on.  For them, it raises an exception. In that case,
we try to build annotations from argspec.

## Signature.__init__#if:bound_method/if:inspect.ismethod(subject) {lead}
client gives a hint that the subject is a bound method

## Signature.skip_first_argument {lead}
inspect.signature already considers the subject is bound method.
So it is not need to skip first argument.

## Signature.__init__#if:bound_method/else/assign:self.skip_first_argument {lead}
inspect.signature recognizes type of method properly without any hints

## Signature.format_args#for:i, param in enumerate(self.parameters.values())/if:self.skip_first_argument and i == 0 {lead}
skip first argument if subject is bound method

## Signature.format_args#for:i, param in enumerate(self.parameters.values())/if:param.kind == param.KEYWORD_ONLY and last_kind in (param.POSITIONAL_OR_KEYWORD, param.POSITIONAL_ONLY, None) {lead}
insert '*' between POSITIONAL args and KEYWORD_ONLY args::
    func(a, b, *, c, d):

## Signature.format_annotation {doc}
Return formatted representation of a type annotation.

## Signature.format_annotation_new {doc}
format_annotation() for py37+

## Signature.format_annotation_old {doc}
format_annotation() for py36 or below

## getdoc {doc}
Get the docstring for the object.

    This tries to obtain the docstring for some kind of objects additionally:

    * partial functions
    * inherited docstring
    * inherited decorated methods
    

## getdoc#if:ispartial(obj) and doc == obj.__class__.__doc__/elif:doc is None and allow_inherited/if:doc is None and cls/for:basecls in getattr(cls, '__mro__', []) {lead}
inspect.getdoc() does not support some kind of inherited and decorated methods.
This tries to obtain the docstring from super classes.
