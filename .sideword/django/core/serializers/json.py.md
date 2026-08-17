---
style: plain
---

## <module> {doc}

Serialize data to/from JSON


## <module>#import:__future__ {lead}
Avoid shadowing the standard library json module

## Serializer {doc}

    Convert a queryset to JSON.
    

## Serializer._init_options#if:json.__version__.split('.') >= ['2', '1', '3']/call:self.options.update {lead}
Use JS strings to represent Python Decimal instances (ticket #16850)

## Serializer._init_options#if:self.options.get('indent')/assign:self.json_kwargs['separators'] {lead}
Prevent trailing spaces

## Serializer.end_object#assign:indent {lead}
self._current has the field data

## Serializer.getvalue#return {lead}
Grand-parent super

## Deserializer {doc}

    Deserialize a stream or string of JSON data.
    

## Deserializer#try/except:Exception/call:six.reraise {lead}
Map to deserializer error

## DjangoJSONEncoder {doc}

    JSONEncoder subclass that knows how to encode date/time, decimal types and UUIDs.
    

## DjangoJSONEncoder.default#if:isinstance(o, datetime.datetime) {lead}
See "Date Time String Format" in the ECMA-262 specification.
