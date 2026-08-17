---
style: plain
---

## <module> {doc}

Serialize data to/from JSON


## Serializer {doc}
Convert a queryset to JSON.

## Serializer._init_options#if:self.options.get('indent')/assign:self.json_kwargs['separators'] {lead}
Prevent trailing spaces

## Serializer.end_object#assign:indent {lead}
self._current has the field data

## Serializer.getvalue#return {lead}
Grandparent super

## Deserializer {doc}
Deserialize a stream or string of JSON data.

## DjangoJSONEncoder {doc}

    JSONEncoder subclass that knows how to encode date/time, decimal types, and
    UUIDs.
    

## DjangoJSONEncoder.default#if:isinstance(o, datetime.datetime) {lead}
See "Date Time String Format" in the ECMA-262 specification.
