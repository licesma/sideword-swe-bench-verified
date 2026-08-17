---
style: plain
---

## DatabaseValidation.check_field {doc}

        MySQL has the following field length restriction:
        No character (varchar) fields can have a length exceeding 255
        characters if they have a unique index on them.
        

## DatabaseValidation.check_field#if:getattr(field, 'remote_field', None) is None {lead}
Ignore any related fields.

## DatabaseValidation.check_field#if:getattr(field, 'remote_field', None) is None/if:field_type is None {lead}
Ignore any non-concrete fields
