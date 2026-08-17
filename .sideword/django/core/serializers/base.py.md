---
style: plain
---

## <module> {doc}

Module for abstract serializer/unserializer base classes.


## SerializerDoesNotExist {doc}
The requested serializer was not found.

## SerializationError {doc}
Something bad happened during serialization.

## DeserializationError {doc}
Something bad happened during deserialization.

## DeserializationError.WithData {doc}

        Factory method for creating a deserialization error which has a more
        explanatory message.
        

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
Iteration iterface -- return the next item in the stream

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
    
