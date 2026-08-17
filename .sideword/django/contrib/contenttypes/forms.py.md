---
style: plain
---

## BaseGenericInlineFormSet {doc}

    A formset for generic inline objects to a parent.
    

## generic_inlineformset_factory {doc}

    Returns a ``GenericInlineFormSet`` for the given kwargs.

    You must provide ``ct_field`` and ``fk_field`` if they are different from
    the defaults ``content_type`` and ``object_id`` respectively.
    

## generic_inlineformset_factory#assign:ct_field {lead}
if there is no field called `ct_field` let the exception propagate

## generic_inlineformset_factory#assign:fk_field/arg:fk_field {trail}
let the exception propagate
