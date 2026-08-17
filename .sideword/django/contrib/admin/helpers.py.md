---
style: plain
---

## Fieldline.form {trail}
A django.forms.Form instance

## AdminField.field {trail}
A django.forms.BoundField instance

## AdminField.is_first {trail}
Whether this field is first on the line

## AdminField.label_tag#return {lead}
checkboxes should not have a label suffix as the checkbox appears
to the left of the label.

## AdminReadonlyField.__init__#if:callable(field) {lead}
Make self.field look a little bit like a field. This means that
{{ field.name }} must be a useful class name to identify the field.
For convenience, store other field-related data here too.

## InlineAdminFormSet {doc}

    A wrapper around an inline formset for use in the admin system.
    

## InlineAdminForm {doc}

    A wrapper around an inline form for use in the admin system.
    

## InlineAdminForm.needs_explicit_pk_field#if:self.form._meta.model._meta.has_auto_field or not self.form._meta.model._meta.pk.editable {lead}
Auto fields are editable (oddly), so need to check for auto or non-editable pk

## InlineAdminForm.needs_explicit_pk_field#for:parent in self.form._meta.model._meta.get_parent_list() {lead}
Also search any parents for an auto field. (The pk info is propagated to child
models so that does not need to be checked in parents.)

## AdminErrorList {doc}

    Stores all errors for the form/formsets in an add/change stage view.
    
