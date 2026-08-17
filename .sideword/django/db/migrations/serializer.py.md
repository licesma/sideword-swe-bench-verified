---
style: plain
---

## enum {lead}
No support on Python 2 if enum34 isn't installed.

## ByteTypeSerializer.serialize#if:six.PY2/assign:value_repr {lead}
Prepend the `b` prefix since we're importing unicode_literals

## FunctionTypeSerializer.serialize#if:self.value.__name__ == '<lambda>' {lead}
Further error checking

## FunctionTypeSerializer.serialize#if:getattr(self.value, "__qualname__", None) and getattr(self.value, "__module__", None) {lead}
Python 3 is a lot easier, and only uses this branch if it's not local.

## FunctionTypeSerializer.serialize#if:getattr(self.value, "__qualname__", None) and getattr(self.value, "__module__", None)/if:"<" not in self.value.__qualname__ {trail}
Qualname can include <locals>

## FunctionTypeSerializer.serialize#assign:module_name {lead}
Python 2/fallback version

## FunctionTypeSerializer.serialize#assign:module {lead}
Make sure it's actually there and not an unbound method

## FunctionTypeSerializer.serialize#if:module_name == '__builtin__' {lead}
Needed on Python 2 only

## FunctoolsPartialSerializer.serialize#assign:func_string, func_imports {lead}
Serialize functools.partial() arguments

## FunctoolsPartialSerializer.serialize#call:imports.update~1 {lead}
Add any imports needed by arguments

## IterableSerializer.serialize#assign:value {lead}
When len(strings)==0, the empty iterable should be serialized as
"()", not "(,)" because (,) is invalid Python syntax.

## OperationSerializer.serialize#return {lead}
Nested operation, trailing comma is handled in upper OperationWriter._write()

## SetSerializer._format#return {lead}
Don't use the literal "{%s}" as it doesn't support empty set

## TextTypeSerializer.serialize#if:six.PY2/assign:value_repr {lead}
Strip the `u` prefix since we're importing unicode_literals

## TupleSerializer._format#return {lead}
When len(value)==0, the empty tuple should be serialized as "()",
not "(,)" because (,) is invalid Python syntax.

## serializer_factory#if:isinstance(value, Promise)/elif:isinstance(value, LazyObject)/assign:value {lead}
The unwrapped value is returned as the first item of the arguments
tuple.

## serializer_factory#if:hasattr(value, 'deconstruct') {lead}
Anything that knows how to deconstruct itself.

## serializer_factory#if:isinstance(value, frozenset) {lead}
Unfortunately some of these are order-dependent.
