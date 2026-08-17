---
style: plain
---

## <module> {doc}

YAML serializer.

Requires PyYaml (http://pyyaml.org/), but that's checked for in __init__.


## <module>#try {lead}
Use the C (faster) implementation if possible

## Serializer {doc}

    Convert a queryset to YAML.
    

## Serializer.handle_field#if:isinstance(field, models.TimeField) and getattr(obj, field.name) is not None {lead}
A nasty special case: base YAML doesn't support serialization of time
types (as opposed to dates or datetimes, which it does support). Since
we want to use the "safe" serializer for better interoperability, we
need to do something with those pesky times. Converting 'em to strings
isn't perfect, but it's better than a "!!python/time" type which would
halt deserialization under any other language.

## Serializer.getvalue#return {lead}
Grand-parent super

## Deserializer {doc}

    Deserialize a stream or string of YAML data.
    

## Deserializer#try/except:Exception/call:six.reraise {lead}
Map to deserializer error
