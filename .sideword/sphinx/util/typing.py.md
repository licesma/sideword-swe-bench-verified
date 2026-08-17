---
style: sphinx
---

## <module> {doc}
The composite types for Sphinx.

## INVALID_BUILTIN_CLASSES {lead}
builtin classes that have incorrect __module__

## INVALID_BUILTIN_CLASSES#key:Struct {trail}
Before Python 3.9

## is_invalid_builtin_class {doc}
Check *obj* is an invalid built-in class.

## is_invalid_builtin_class#try/except:TypeError {trail}
unhashable type

## TextlikeNode {lead}
Text like nodes which are initialized with text and rawsource

## NoneType {lead}
type of None

## PathMatcher {lead}
path matcher

## RoleFunction {lead}
common role functions

## OptionSpec {lead}
A option spec for directive

## TitleGetter {lead}
title getter functions for enumerable nodes (see sphinx.domains.std)

## InventoryItem {lead}
inventory data on memory

## InventoryItem#item:str~1 {trail}
project name

## InventoryItem#item:str~2 {trail}
project version

## InventoryItem#item:str~3 {trail}
URL

## InventoryItem#item:str~4 {trail}
display name

## get_type_hints {doc}
Return a dictionary containing type hints for a function, method, module or class
    object.

    This is a simple wrapper of `typing.get_type_hints()` that does not raise an error on
    runtime.
    

## get_type_hints#import:sphinx.util.inspect/item:safe_getattr {trail}
lazy loading

## get_type_hints#try/except:NameError/return {lead}
Failed to evaluate ForwardRef (maybe TYPE_CHECKING)

## get_type_hints#try/except:AttributeError/return {lead}
Failed to evaluate ForwardRef (maybe not runtime checkable)

## get_type_hints#try/except:TypeError/return {lead}
Invalid object is given. But try to get __annotations__ as a fallback for
the code using type union operator (PEP 604) in python 3.9 or below.

## get_type_hints#try/except:KeyError/return {lead}
a broken class found (refs: https://github.com/sphinx-doc/sphinx/issues/8084)

## is_system_TypeVar {doc}
Check *typ* is system defined TypeVar.

## restify {doc}
Convert python class to a reST reference.

    :param mode: Specify a method how annotations will be stringified.

                 'fully-qualified-except-typing'
                     Show the module name and qualified name of the annotation except
                     the "typing" module.
                 'smart'
                     Show the name of the annotation.
    

## restify#import:sphinx.ext.autodoc.mock/item:ismock {trail}
lazy loading

## restify#import:sphinx.util/item:inspect {trail}
lazy loading

## restify#try/if:cls is None or cls is NoneType/elif:inspect.isNewType(cls)/if:sys.version_info[:2] >= (3, 10)/return {lead}
newtypes have correct module info since Python 3.10+

## restify#try/if:cls is None or cls is NoneType/elif:inspect.isgenericalias(cls)/if:not hasattr(cls, '__args__')/elif:all(is_system_TypeVar(a) for a in cls.__args__)/pass {lead}
Suppress arguments if all system defined TypeVars (ex. Dict[KT, VT])

## restify#try/if:cls is None or cls is NoneType/elif:sys.version_info[:2] >= (3, 11) and cls is typing.Any/return {lead}
handle bpo-46998

## restify#try/if:cls is None or cls is NoneType/else/if:cls.__module__ == 'typing' {lead}
not a class (ex. TypeVar)

## stringify_annotation {doc}
Stringify type annotation object.

    :param annotation: The annotation to stringified.
    :param mode: Specify a method how annotations will be stringified.

                 'fully-qualified-except-typing'
                     Show the module name and qualified name of the annotation except
                     the "typing" module.
                 'smart'
                     Show the name of the annotation.
                 'fully-qualified'
                     Show the module name and qualified name of the annotation.
    

## stringify_annotation#import:sphinx.ext.autodoc.mock/item:ismock {trail}
lazy loading

## stringify_annotation#import:sphinx.util.inspect/item:isNewType {trail}
lazy loading

## stringify_annotation#if:isinstance(annotation, str)/if:annotation.startswith("'") and annotation.endswith("'")/return {lead}
might be a double Forward-ref'ed type.  Go unquoting.

## stringify_annotation#if:isinstance(annotation, str)/elif:isNewType(annotation)/if:sys.version_info[:2] >= (3, 10)/return {lead}
newtypes have correct module info since Python 3.10+

## stringify_annotation#if:isinstance(annotation, str)/elif:str(annotation).startswith('typing.Annotated') {trail}
for py310+

## stringify_annotation#if:isinstance(annotation, str)/elif:annotation_module == 'builtins' and annotation_qualname/if:hasattr(annotation, '__args__') {trail}
PEP 585 generic

## stringify_annotation#if:annotation_module_is_typing/if:annotation_forward_arg/assign:qualname {lead}
handle ForwardRefs

## stringify_annotation#if:annotation_module_is_typing/if:annotation_forward_arg/else/if:_name/else/assign:qualname/arg:'typing.' {trail}
ex. Union

## stringify_annotation#if:annotation_module_is_typing/elif:hasattr(annotation, '__origin__')/assign:qualname {lead}
instantiated generic provided by a user

## stringify_annotation#if:annotation_module_is_typing/elif:UnionType and isinstance(annotation, UnionType) {trail}
types.UnionType (for py3.10+)

## stringify_annotation#if:annotation_module_is_typing/else/return {lead}
we weren't able to extract the base type, appending arguments would
only make them appear twice

## stringify_annotation#if:annotation_args/if:not isinstance(annotation_args, (list, tuple))/pass {lead}
broken __args__ found

## stringify_annotation#if:annotation_args/if:not isinstance(annotation_args, (list, tuple))/elif:str(annotation).startswith('typing.Annotated') {trail}
for py39+

## stringify_annotation#if:annotation_args/if:not isinstance(annotation_args, (list, tuple))/elif:all(is_system_TypeVar(a) for a in annotation_args)/return {lead}
Suppress arguments if all system defined TypeVars (ex. Dict[KT, VT])

## _DEPRECATED_OBJECTS {lead}
deprecated name -> (object to return, canonical path or empty string)
