---
style: plain
---

## <module> {doc}

A Python "serializer". Doesn't do much serializing per se -- just converts to
and from basic Python data types (lists, dicts, strings, etc.). Useful as a basis for
other serializers.


## Serializer {doc}

    Serialize a QuerySet to basic Python objects.
    

## Serializer._value_from_field#return {lead}
Protected types (i.e., primitives like None, numbers, dates,
and Decimals) are passed through as is. All other values are
converted to string first.

## Deserializer {doc}

    Deserialize simple Python objects back into Django ORM instances.

    It's expected that you pass the Python objects themselves (instead of a
    stream or a string) to the constructor
    

## Deserializer#assign:field_names_cache {trail}
Model: <list of field_names>

## Deserializer#for:d in object_list/try {lead}
Look up the model and starting build a dict of data for it.

## Deserializer#for:d in object_list/for:(field_name, field_value) in d["fields"].items() {lead}
Handle each field

## Deserializer#for:d in object_list/for:(field_name, field_value) in d["fields"].items()/if:ignorenonexistent and field_name not in field_names/continue {lead}
skip fields no longer on model

## Deserializer#for:d in object_list/for:(field_name, field_value) in d["fields"].items()/if:field.remote_field and isinstance(field.remote_field, models.ManyToManyRel) {lead}
Handle M2M relations

## Deserializer#for:d in object_list/for:(field_name, field_value) in d["fields"].items()/if:field.remote_field and isinstance(field.remote_field, models.ManyToManyRel)/elif:field.remote_field and isinstance(field.remote_field, models.ManyToOneRel) {lead}
Handle FK fields

## Deserializer#for:d in object_list/for:(field_name, field_value) in d["fields"].items()/if:field.remote_field and isinstance(field.remote_field, models.ManyToManyRel)/else {lead}
Handle all other fields

## _get_model {doc}
Look up a model from an "app_label.model_name" string.
