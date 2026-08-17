---
style: plain
---

## resolve_relation {doc}

    Turn a model class or model reference string and return a model tuple.

    app_label and model_name are used to resolve the scope of recursive and
    unscoped model relationship.
    

## field_references {doc}

    Return either False or a FieldReference if `field` references provided
    context.

    False positives can be returned if `reference_field_name` is provided
    without `reference_field` because of the introspection limitation it
    incurs. This should not be an issue when this function is used to determine
    whether or not an optimization can take place.
    

## field_references#if:resolve_relation(remote_field.model, *model_tuple) == reference_model_tuple/if:reference_field_name is None or to_fields is None or (None in to_fields and (reference_field is None or reference_field.primary_key)) or reference_field_name in to_fields/assign:references_to {lead~1}
Unspecified to_field(s).

## field_references#if:resolve_relation(remote_field.model, *model_tuple) == reference_model_tuple/if:reference_field_name is None or to_fields is None or (None in to_fields and (reference_field is None or reference_field.primary_key)) or reference_field_name in to_fields/assign:references_to {lead~2}
Reference to primary key.

## field_references#if:resolve_relation(remote_field.model, *model_tuple) == reference_model_tuple/if:reference_field_name is None or to_fields is None or (None in to_fields and (reference_field is None or reference_field.primary_key)) or reference_field_name in to_fields/assign:references_to {lead~3}
Reference to field.

## field_references#if:through and resolve_relation(through, *model_tuple) == reference_model_tuple/if:reference_field_name is None or through_fields is None or reference_field_name in through_fields/assign:references_through {lead~1}
Unspecified through_fields.

## field_references#if:through and resolve_relation(through, *model_tuple) == reference_model_tuple/if:reference_field_name is None or through_fields is None or reference_field_name in through_fields/assign:references_through {lead~2}
Reference to field.

## get_references {doc}

    Generator of (model_state, name, field, reference) referencing
    provided context.

    If field_tuple is provided only references to this particular field of
    model_tuple will be generated.
    

## field_is_referenced {doc}
Return whether `field_tuple` is referenced by any state models.
