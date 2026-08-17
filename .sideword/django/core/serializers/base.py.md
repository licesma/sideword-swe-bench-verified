---
style: plain
---

## <module> {doc}

Module for abstract serializer/unserializer base classes.


## PickleSerializer {doc}

    Simple wrapper around pickle to be used in signing.dumps()/loads() and
    cache backends.
    

## SerializerDoesNotExist {doc}
The requested serializer was not found.

## SerializationError {doc}
Something bad happened during serialization.

## DeserializationError {doc}
Something bad happened during deserialization.

## DeserializationError.WithData {doc}

        Factory method for creating a deserialization error which has a more
        explanatory message.
        

## M2MDeserializationError {doc}
Something bad happened during deserialization of a ManyToManyField.

## Serializer {doc}

    Abstract serializer base class.
    

## Serializer.internal_use_only {lead}
Indicates if the implemented serializer is only available for
internal Django use.

## Serializer.serialize {doc}

        Serialize a queryset.
        

## Serializer.serialize#for:count, obj in enumerate(queryset, start=1)/assign:concrete_model {lead}
Use the concrete parent class' _meta instead of the object's _meta
This is to avoid local_fields problems for proxy models. Refs #17717.

## Serializer.serialize#for:count, obj in enumerate(queryset, start=1)/if:self.use_natural_primary_keys {lead}
When using natural primary keys, retrieve the pk field of the
parent for multi-table inheritance child models. That field must
be serialized, otherwise deserialization isn't possible.

## Serializer.start_serialization {doc}

        Called when serializing of the queryset starts.
        

## Serializer.end_serialization {doc}

        Called when serializing of the queryset ends.
        

## Serializer.start_object {doc}

        Called when serializing of an object starts.
        

## Serializer.end_object {doc}

        Called when serializing of an object ends.
        

## Serializer.handle_field {doc}

        Called to handle each individual (non-relational) field on an object.
        

## Serializer.handle_fk_field {doc}

        Called to handle a ForeignKey field.
        

## Serializer.handle_m2m_field {doc}

        Called to handle a ManyToManyField.
        

## Serializer.getvalue {doc}

        Return the fully serialized queryset (or None if the output stream is
        not seekable).
        

## Deserializer {doc}

    Abstract base deserializer class.
    

## Deserializer.__init__ {doc}

        Init this serializer given a stream or a string
        

## Deserializer.__next__ {doc}
Iteration interface -- return the next item in the stream

## DeserializedObject {doc}

    A deserialized model.

    Basically a container for holding the pre-saved deserialized data along
    with the many-to-many data saved with the object.

    Call ``save()`` to save the object (with the many-to-many data) to the
    database; call ``save(save_m2m=False)`` to save just the object fields
    (and not touch the many-to-many stuff.)
    

## DeserializedObject.save#call:models.Model.save_base {lead}
Call save on the Model baseclass directly. This bypasses any
model-defined save. The save is also forced to be raw.
raw=True is passed to any pre/post_save signals.

## DeserializedObject.save#assign:self.m2m_data {lead}
prevent a second (possibly accidental) call to save() from saving
the m2m data twice.

## build_instance {doc}

    Build a model instance.

    If the model instance doesn't have a primary key and the model supports
    natural keys, try to retrieve it from the database.
    

## deserialize_fk_value#if:hasattr(default_manager, 'get_by_natural_key') and hasattr(field_value, '__iter__') and not isinstance(field_value, str)/if:model._meta.pk.remote_field {lead}
If this is a natural foreign key to an object that has a FK/O2O as
the foreign key, use the FK value.
