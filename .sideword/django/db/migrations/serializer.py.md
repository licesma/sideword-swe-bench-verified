---
style: plain
---

## DateTimeSerializer {doc}
For datetime.*, except datetime.datetime.

## DatetimeDatetimeSerializer {doc}
For datetime.datetime.

## FunctionTypeSerializer.serialize#if:self.value.__name__ == '<lambda>' {lead}
Further error checking

## FunctionTypeSerializer.serialize#if:'<' not in self.value.__qualname__ {trail}
Qualname can include <locals>

## FunctoolsPartialSerializer.serialize#assign:func_string, func_imports {lead}
Serialize functools.partial() arguments

## FunctoolsPartialSerializer.serialize#assign:imports {lead}
Add any imports needed by arguments

## IterableSerializer.serialize#assign:value {lead}
When len(strings)==0, the empty iterable should be serialized as
"()", not "(,)" because (,) is invalid Python syntax.

## OperationSerializer.serialize#return {lead}
Nested operation, trailing comma is handled in upper OperationWriter._write()

## PathSerializer.serialize#assign:prefix {lead}
Convert concrete paths to pure paths to avoid issues with migrations
generated on one platform being used on a different platform.

## RegexSerializer.serialize#assign:flags {lead}
Turn off default implicit flags (e.g. re.U) because regexes with the
same implicit and explicit flags aren't equal.

## SetSerializer._format#return {lead}
Serialize as a set literal except when value is empty because {}
is an empty dict.

## TupleSerializer._format#return {lead}
When len(value)==0, the empty tuple should be serialized as "()",
not "(,)" because (,) is invalid Python syntax.

## Serializer._registry#key:frozenset {lead}
Some of these are order-dependent.

## serializer_factory#if:isinstance(value, Promise)/elif:isinstance(value, LazyObject)/assign:value {lead}
The unwrapped value is returned as the first item of the arguments
tuple.

## serializer_factory#if:hasattr(value, 'deconstruct') {lead}
Anything that knows how to deconstruct itself.
