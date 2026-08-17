---
style: plain
---

## <module> {doc}

"Rel objects" for related fields.

"Rel objects" (for lack of a better name) carry information about the relation
modeled by a related field and provide some utility functions. They're stored
in the ``remote_field`` attribute of the field.

They also act as reverse fields for the purposes of the Meta API because
they're the closest concept currently available.


## ForeignObjectRel {doc}

    Used by ForeignObject to store information about the relation.

    ``_meta.get_fields()`` returns this class to provide access to the field
    flags for the reverse relation.
    

## ForeignObjectRel.auto_created {lead}
Field flags

## ForeignObjectRel.null {lead}
Reverse relations are always nullable (Django can't enforce that a
foreign key on the related model points to this model).

## ForeignObjectRel.hidden#decorator:cached_property {lead}
Some of the following cached_properties can't be initialized in
__init__ as the field doesn't have its model yet. Calling these methods
before field.contribute_to_class() has been called will result in
AttributeError

## ForeignObjectRel.target_field {doc}

        When filtering against this relation, return the field on the remote
        model against which the filtering should happen.
        

## ForeignObjectRel.get_choices {doc}

        Return choices with a default blank choices included, for use
        as <select> choices for this field.

        Analog of django.db.models.fields.Field.get_choices(), provided
        initially for utilization by RelatedFieldListFilter.
        

## ForeignObjectRel.is_hidden {doc}
Should the related object be hidden?

## ForeignObjectRel.set_field_name {doc}

        Set the related field's name, this is not available until later stages
        of app loading, so set_field_name is called from
        set_attributes_from_rel()
        

## ForeignObjectRel.field_name {lead}
By default foreign object doesn't relate to any remote field (for
example custom multicolumn joins currently have no remote field).

## ForeignObjectRel.get_accessor_name#assign:opts {lead}
This method encapsulates the logic that decides what name to give an
accessor descriptor that retrieves related many-to-one or
many-to-many objects. It uses the lowercased object_name + "_set",
but this can be overridden with the "related_name" option. Due to
backwards compatibility ModelForms need to be able to provide an
alternate model. See BaseInlineFormSet.get_default_prefix().

## ForeignObjectRel.get_accessor_name#if:self.multiple/if:self.symmetrical and model == self.model {lead}
If this is a symmetrical m2m relation on self, there is no reverse accessor.

## ForeignObjectRel.get_cache_name {doc}

        Return the name of the cache key to use for storing an instance of the
        forward model on the reverse model.
        

## ManyToOneRel {doc}

    Used by the ForeignKey field to store information about the relation.

    ``_meta.get_fields()`` returns this class to provide access to the field
    flags for the reverse relation.

    Note: Because we somewhat abuse the Rel objects by using them as reverse
    fields we get the funny situation where
    ``ManyToOneRel.many_to_one == False`` and
    ``ManyToOneRel.one_to_many == True``. This is unfortunate but the actual
    ManyToOneRel class is a private API and there is work underway to turn
    reverse relations into actual fields.
    

## ManyToOneRel.get_related_field {doc}

        Return the Field in the 'to' object to which this relationship is tied.
        

## OneToOneRel {doc}

    Used by OneToOneField to store information about the relation.

    ``_meta.get_fields()`` returns this class to provide access to the field
    flags for the reverse relation.
    

## ManyToManyRel {doc}

    Used by ManyToManyField to store information about the relation.

    ``_meta.get_fields()`` returns this class to provide access to the field
    flags for the reverse relation.
    

## ManyToManyRel.get_related_field {doc}

        Return the field in the 'to' object to which this relationship is tied.
        Provided for symmetry with ManyToOneRel.
        
