---
style: plain
---

## <module> {doc}

    sphinx.util.typing
    ~~~~~~~~~~~~~~~~~~

    The composit types for Sphinx.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## ForwardRef {doc}
A pseudo ForwardRef class for py35 and py36.

## <module>#if:False/import:typing {lead}
For type annotation

## DirectiveOption {lead}
An entry of Directive.option_spec

## TextlikeNode {lead}
Text like nodes which are initialized with text and rawsource

## NoneType {lead}
type of None

## PathMatcher {lead}
path matcher

## RoleFunction {lead}
common role functions

## TitleGetter {lead}
title getter functions for enumerable nodes (see sphinx.domains.std)

## Inventory {lead}
inventory data on memory

## get_type_hints {doc}
Return a dictionary containing type hints for a function, method, module or class object.

    This is a simple wrapper of `typing.get_type_hints()` that does not raise an error on
    runtime.
    

## get_type_hints#import:sphinx.util.inspect/item:safe_getattr {trail}
lazy loading

## get_type_hints#try/except:NameError/return {lead}
Failed to evaluate ForwardRef (maybe TYPE_CHECKING)

## get_type_hints#try/except:KeyError/return {lead}
a broken class found (refs: https://github.com/sphinx-doc/sphinx/issues/8084)

## get_type_hints#try/except:AttributeError/return {lead}
AttributeError is raised on 3.5.2 (fixed by 3.5.3)

## is_system_TypeVar {doc}
Check *typ* is system defined TypeVar.

## restify {doc}
Convert python class to a reST reference.

## restify#import:sphinx.util/item:inspect {trail}
lazy loading

## restify#if:cls is None or cls is NoneType/else/if:sys.version_info >= (3, 7) {trail}
py37+

## _restify_py37 {doc}
Convert python class to a reST reference.

## _restify_py37#import:sphinx.util/item:inspect {trail}
lazy loading

## _restify_py37#if:inspect.isgenericalias(cls) and cls.__module__ == 'typing' and cls.__origin__ is Union/if:len(cls.__args__) > 1 and cls.__args__[-1] is NoneType {lead}
Union

## _restify_py37#if:inspect.isgenericalias(cls) and cls.__module__ == 'typing' and cls.__origin__ is Union/elif:inspect.isgenericalias(cls)/if:not hasattr(cls, '__args__')/elif:all(is_system_TypeVar(a) for a in cls.__args__)/pass {lead}
Suppress arguments if all system defined TypeVars (ex. Dict[KT, VT])

## _restify_py37#if:inspect.isgenericalias(cls) and cls.__module__ == 'typing' and cls.__origin__ is Union/elif:hasattr(cls, '_name')/if:cls.__module__ == 'typing' {lead}
SpecialForm

## _restify_py37#if:inspect.isgenericalias(cls) and cls.__module__ == 'typing' and cls.__origin__ is Union/else/return {lead}
not a class (ex. TypeVar)

## _restify_py36#if:module == 'typing'/if:getattr(cls, '_name', None)/elif:getattr(cls, '__origin__', None)/assign:qualname/arg:cls.__origin__ {trail}
ex. Union

## _restify_py36#if:isinstance(cls, typing.TupleMeta) and not hasattr(cls, '__tuple_params__') {trail}
for Python 3.6

## _restify_py36#if:isinstance(cls, typing.TupleMeta) and not hasattr(cls, '__tuple_params__')/elif:isinstance(cls, typing.GenericMeta)/if:hasattr(cls, '__args__')/if:cls.__args__ is None or len(cls.__args__) <= 2 {lead}
for Python 3.5.2+

## _restify_py36#if:isinstance(cls, typing.TupleMeta) and not hasattr(cls, '__tuple_params__')/elif:isinstance(cls, typing.GenericMeta)/if:hasattr(cls, '__args__')/if:cls.__args__ is None or len(cls.__args__) <= 2/else {trail}
typing.Callable

## _restify_py36#if:isinstance(cls, typing.TupleMeta) and not hasattr(cls, '__tuple_params__')/elif:isinstance(cls, typing.GenericMeta)/if:hasattr(cls, '__args__')/elif:hasattr(cls, '__parameters__')/assign:params {lead}
for Python 3.5.0 and 3.5.1

## _restify_py36#if:isinstance(cls, typing.TupleMeta) and not hasattr(cls, '__tuple_params__')/elif:hasattr(typing, 'UnionMeta') and isinstance(cls, typing.UnionMeta) and hasattr(cls, '__union_params__') {lead}
for Python 3.5

## _restify_py36#if:isinstance(cls, typing.TupleMeta) and not hasattr(cls, '__tuple_params__')/elif:hasattr(cls, '__origin__') and cls.__origin__ is typing.Union {lead}
for Python 3.5.2+

## _restify_py36#if:isinstance(cls, typing.TupleMeta) and not hasattr(cls, '__tuple_params__')/elif:isinstance(cls, typing.CallableMeta) and getattr(cls, '__args__', None) is not None and hasattr(cls, '__result__') {lead}
for Python 3.5

## _restify_py36#if:isinstance(cls, typing.TupleMeta) and not hasattr(cls, '__tuple_params__')/elif:isinstance(cls, typing.CallableMeta) and getattr(cls, '__args__', None) is not None and hasattr(cls, '__result__')/assign:args {lead}
Skipped in the case of plain typing.Callable

## _restify_py36#if:isinstance(cls, typing.TupleMeta) and not hasattr(cls, '__tuple_params__')/elif:isinstance(cls, typing.TupleMeta) and hasattr(cls, '__tuple_params__') and hasattr(cls, '__tuple_use_ellipsis__') {lead}
for Python 3.5

## _restify_py36#if:isinstance(cls, typing.TupleMeta) and not hasattr(cls, '__tuple_params__')/elif:hasattr(cls, '_name')/if:cls.__module__ == 'typing' {lead}
SpecialForm

## _restify_py36#if:isinstance(cls, typing.TupleMeta) and not hasattr(cls, '__tuple_params__')/elif:hasattr(cls, '__name__')/return {lead}
not a class (ex. TypeVar)

## _restify_py36#if:isinstance(cls, typing.TupleMeta) and not hasattr(cls, '__tuple_params__')/else/if:cls.__module__ == 'typing' {lead}
others (ex. Any)

## stringify {doc}
Stringify type annotation object.

## stringify#import:sphinx.util/item:inspect {trail}
lazy loading

## stringify#if:isinstance(annotation, str)/if:annotation.startswith("'") and annotation.endswith("'")/return {lead}
might be a double Forward-ref'ed type.  Go unquoting.

## stringify#if:isinstance(annotation, str)/elif:inspect.isNewType(annotation)/return {lead}
Could not get the module where it defiend

## stringify#if:sys.version_info >= (3, 7) {trail}
py37+

## _stringify_py37 {doc}
stringify() for py37+.

## _stringify_py37#if:module == 'typing'/if:getattr(annotation, '_name', None)/else/assign:qualname/arg:annotation.__origin__ {trail}
ex. Union

## _stringify_py37#if:module == 'typing'/elif:hasattr(annotation, '__origin__')/assign:qualname {lead}
instantiated generic provided by a user

## _stringify_py37#if:module == 'typing'/else/return {lead}
we weren't able to extract the base type, appending arguments would
only make them appear twice

## _stringify_py37#if:getattr(annotation, '__args__', None)/if:not isinstance(annotation.__args__, (list, tuple))/pass {lead}
broken __args__ found

## _stringify_py37#if:getattr(annotation, '__args__', None)/if:not isinstance(annotation.__args__, (list, tuple))/elif:str(annotation).startswith('typing.Annotated') {trail}
for py39+

## _stringify_py37#if:getattr(annotation, '__args__', None)/if:not isinstance(annotation.__args__, (list, tuple))/elif:all(is_system_TypeVar(a) for a in annotation.__args__)/return {lead}
Suppress arguments if all system defined TypeVars (ex. Dict[KT, VT])

## _stringify_py36 {doc}
stringify() for py35 and py36.

## _stringify_py36#if:module == 'typing'/if:getattr(annotation, '_name', None)/elif:getattr(annotation, '__origin__', None)/assign:qualname/arg:annotation.__origin__ {trail}
ex. Union

## _stringify_py36#if:isinstance(annotation, typing.TupleMeta) and not hasattr(annotation, '__tuple_params__') {trail}
for Python 3.6

## _stringify_py36#if:isinstance(annotation, typing.TupleMeta) and not hasattr(annotation, '__tuple_params__')/elif:isinstance(annotation, typing.GenericMeta)/if:hasattr(annotation, '__args__')/if:annotation.__args__ is None or len(annotation.__args__) <= 2 {lead}
for Python 3.5.2+

## _stringify_py36#if:isinstance(annotation, typing.TupleMeta) and not hasattr(annotation, '__tuple_params__')/elif:isinstance(annotation, typing.GenericMeta)/if:hasattr(annotation, '__args__')/if:annotation.__args__ is None or len(annotation.__args__) <= 2/else {trail}
typing.Callable

## _stringify_py36#if:isinstance(annotation, typing.TupleMeta) and not hasattr(annotation, '__tuple_params__')/elif:isinstance(annotation, typing.GenericMeta)/if:hasattr(annotation, '__args__')/elif:hasattr(annotation, '__parameters__')/assign:params {lead}
for Python 3.5.0 and 3.5.1

## _stringify_py36#if:isinstance(annotation, typing.TupleMeta) and not hasattr(annotation, '__tuple_params__')/elif:hasattr(typing, 'UnionMeta') and isinstance(annotation, typing.UnionMeta) and hasattr(annotation, '__union_params__') {lead}
for Python 3.5

## _stringify_py36#if:isinstance(annotation, typing.TupleMeta) and not hasattr(annotation, '__tuple_params__')/elif:hasattr(annotation, '__origin__') and annotation.__origin__ is typing.Union {lead}
for Python 3.5.2+

## _stringify_py36#if:isinstance(annotation, typing.TupleMeta) and not hasattr(annotation, '__tuple_params__')/elif:isinstance(annotation, typing.CallableMeta) and getattr(annotation, '__args__', None) is not None and hasattr(annotation, '__result__') {lead}
for Python 3.5

## _stringify_py36#if:isinstance(annotation, typing.TupleMeta) and not hasattr(annotation, '__tuple_params__')/elif:isinstance(annotation, typing.CallableMeta) and getattr(annotation, '__args__', None) is not None and hasattr(annotation, '__result__')/assign:args {lead}
Skipped in the case of plain typing.Callable

## _stringify_py36#if:isinstance(annotation, typing.TupleMeta) and not hasattr(annotation, '__tuple_params__')/elif:isinstance(annotation, typing.TupleMeta) and hasattr(annotation, '__tuple_params__') and hasattr(annotation, '__tuple_use_ellipsis__') {lead}
for Python 3.5
