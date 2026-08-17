---
style: sphinx
---

## <module> {doc}
Helpers for inspecting Python modules.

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
    Raises ValueError if given *obj* have invalid __all__.
    

## getannotations {doc}
Get __annotations__ from given *obj* safely.

## getglobals {doc}
Get __globals__ from given *obj* safely.

## getmro {doc}
Get __mro__ from given *obj* safely.

## getorigbases {doc}
Get __orig_bases__ from *obj* safely.

## getorigbases#assign:__dict__ {lead}
Get __orig_bases__ from obj.__dict__ to avoid accessing the parent's __orig_bases__.
refs: https://github.com/sphinx-doc/sphinx/issues/9607

## getslots {doc}
Get __slots__ attribute of the class as dict.

    Return None if gienv *obj* does not have __slots__.
    Raises TypeError if given *obj* is not a class.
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

## isboundmethod {doc}
Check if the method is a bound method.

## is_cython_function_or_method {doc}
Check if the object is a function or method in cython.

## isattributedescriptor {doc}
Check if the object is an attribute like descriptor.

## isattributedescriptor#if:inspect.isdatadescriptor(obj)/return {lead}
data descriptor is kind of attribute

## isattributedescriptor#if:isdescriptor(obj)/assign:unwrapped {lead}
non data descriptor

## isattributedescriptor#if:isdescriptor(obj)/if:isfunction(unwrapped) or isbuiltin(unwrapped) or inspect.ismethod(unwrapped)/return {lead}
attribute must not be either function, builtin and method

## isattributedescriptor#if:isdescriptor(obj)/if:is_cython_function_or_method(unwrapped)/return {lead}
attribute must not be either function and method (for cython)

## isattributedescriptor#if:isdescriptor(obj)/if:inspect.isclass(unwrapped)/return {lead}
attribute must not be a class

## isattributedescriptor#if:isdescriptor(obj)/if:isinstance(unwrapped, (ClassMethodDescriptorType, MethodDescriptorType, WrapperDescriptorType))/return {lead}
attribute must not be a method descriptor

## isattributedescriptor#if:isdescriptor(obj)/if:type(unwrapped).__name__ == "instancemethod"/return {lead}
attribute must not be an instancemethod (C-API)

## is_singledispatch_function {doc}
Check if the object is singledispatch function.

## is_singledispatch_method {doc}
Check if the object is singledispatch method.

## isfunction {doc}
Check if the object is function.

## isbuiltin {doc}
Check if the object is builtin.

## isroutine {doc}
Check is any kind of function or method.

## iscoroutinefunction {doc}
Check if the object is coroutine-function.

## iscoroutinefunction.iswrappedcoroutine {doc}
Check if the object is wrapped coroutine-function.

## iscoroutinefunction.iswrappedcoroutine#if:isstaticmethod(obj) or isclassmethod(obj) or ispartial(obj)/return {lead}
staticmethod, classmethod and partial method are not a wrapped coroutine-function
Note: Since 3.10, staticmethod and classmethod becomes a kind of wrappers

## isproperty {doc}
Check if the object is property.

## isgenericalias {doc}
Check if the object is GenericAlias.

## isgenericalias#if:hasattr(types, 'GenericAlias') and isinstance(obj, types.GenericAlias) {lead}
only for py39+

## isgenericalias#if:hasattr(typing, '_SpecialGenericAlias') and isinstance(obj, typing._SpecialGenericAlias) {lead}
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

## object_description {doc}
A repr() implementation that returns text safe to use in reST context.

## object_description#if:isinstance(object, dict)/try/except:Exception/pass {trail}
Cannot sort dict keys, fall back to generic repr

## object_description#if:isinstance(object, dict)/elif:isinstance(object, set)/try/except:TypeError/pass {trail}
Cannot sort set values, fall back to generic repr

## object_description#if:isinstance(object, dict)/elif:isinstance(object, frozenset)/try/except:TypeError/pass {trail}
Cannot sort frozenset values, fall back to generic repr

## object_description#assign:s {lead}
Strip non-deterministic memory addresses such as
``<__main__.A at 0x7f68cb685710>``

## DefaultValue {doc}
A simple wrapper for default value of the parameters of overload functions.

## TypeAliasForwardRef {doc}
Pseudo typing class for autodoc_type_aliases.

    This avoids the error on evaluating the type inside `get_type_hints()`.
    

## TypeAliasForwardRef.__call__#pass {lead}
Dummy method to imitate special typing classes

## TypeAliasModule {doc}
Pseudo module class for autodoc_type_aliases.

## TypeAliasModule.__getattr__#if:fullname in self.__mapping/return {lead}
exactly matched

## TypeAliasModule.__getattr__#if:fullname in self.__mapping/else/if:nested/return {lead}
sub modules or classes found

## TypeAliasModule.__getattr__#if:fullname in self.__mapping/else/if:nested/else/try {lead}
no sub modules or classes found.

## TypeAliasModule.__getattr__#if:fullname in self.__mapping/else/if:nested/else/try/return {lead}
return the real submodule if exists

## TypeAliasModule.__getattr__#if:fullname in self.__mapping/else/if:nested/else/try/except:ImportError/if:self.__module is None {lead}
return the real class

## TypeAliasNamespace {doc}
Pseudo namespace class for autodoc_type_aliases.

    This enables to look up nested modules and classes like `mod1.mod2.Class`.
    

## TypeAliasNamespace.__getitem__#if:key in self.__mapping/return {lead}
exactly matched

## TypeAliasNamespace.__getitem__#if:key in self.__mapping/else/if:nested/return {lead}
sub modules or classes found

## _should_unwrap {doc}
Check the function should be unwrapped on getting signature.

## _should_unwrap#if:__globals__.get('__name__') == 'contextlib' and __globals__.get('__file__') == contextlib.__file__/return {lead}
contextmanger should be unwrapped

## signature {doc}
Return a Signature object for the given *subject*.

    :param bound_method: Specify *subject* is a bound method or not
    

## signature#try~1/except:ValueError/assign:signature {lead}
follow built-in wrappers up (ex. functools.lru_cache)

## signature#try~2/assign:localns {lead}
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

    :param show_annotation: If enabled, show annotations on the signature
    :param show_return_annotation: If enabled, show annotation of the return value
    :param unqualified_typehints: If enabled, show annotations as unqualified
                                  (ex. io.StringIO -> StringIO)
    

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

## getdoc {doc}
Get the docstring for the object.

    This tries to obtain the docstring for some kind of objects additionally:

    * partial functions
    * inherited docstring
    * inherited decorated methods
    

## getdoc#if:ispartial(obj) and doc == obj.__class__.__doc__/elif:doc is None and allow_inherited/if:cls and name/for:basecls in getmro(cls) {lead}
Check a docstring of the attribute or method from super classes.

## getdoc#if:ispartial(obj) and doc == obj.__class__.__doc__/elif:doc is None and allow_inherited/if:cls and name/if:doc is None/for:basecls in getmro(cls) {lead}
retry using `inspect.getdoc()`
