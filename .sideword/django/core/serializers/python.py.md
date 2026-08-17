---
style: plain
---

## <module> {doc}

A Python "serializer". Doesn't do much serializing per se -- just converts to
and from basic Python data types (lists, dicts, strings, etc.). Useful as a basis for
other serializers.


## Serializer {doc}

    Serializes a QuerySet to basic Python objects.
    

## Serializer.handle_field#if:is_protected_type(value) {lead}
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

## Deserializer#for:d in object_list/for:(field_name, field_value) in six.iteritems(d["fields"]) {lead}
Handle each field

## Deserializer#for:d in object_list/for:(field_name, field_value) in six.iteritems(d["fields"])/if:ignore and field_name not in field_names/continue {lead}
skip fields no longer on model

## Deserializer#for:d in object_list/for:(field_name, field_value) in six.iteritems(d["fields"])/if:field.remote_field and isinstance(field.remote_field, models.ManyToManyRel) {lead}
Handle M2M relations

## Deserializer#for:d in object_list/for:(field_name, field_value) in six.iteritems(d["fields"])/if:field.remote_field and isinstance(field.remote_field, models.ManyToManyRel)/elif:field.remote_field and isinstance(field.remote_field, models.ManyToOneRel) {lead}
Handle FK fields

## Deserializer#for:d in object_list/for:(field_name, field_value) in six.iteritems(d["fields"])/if:field.remote_field and isinstance(field.remote_field, models.ManyToManyRel)/elif:field.remote_field and isinstance(field.remote_field, models.ManyToOneRel)/if:field_value is not None/try/if:hasattr(default_manager, 'get_by_natural_key')/if:hasattr(field_value, '__iter__') and not isinstance(field_value, six.text_type)/if:model._meta.pk.remote_field {lead}
If this is a natural foreign key to an object that
has a FK/O2O as the foreign key, use the FK value

## Deserializer#for:d in object_list/for:(field_name, field_value) in six.iteritems(d["fields"])/if:field.remote_field and isinstance(field.remote_field, models.ManyToManyRel)/else {lead}
Handle all other fields

## _get_model {doc}

    Helper to look up a model from an "app_label.model_name" string.
    
