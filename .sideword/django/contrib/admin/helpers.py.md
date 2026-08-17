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

## AdminReadonlyField.contents#try/else/if:field in self.form.fields/if:getattr(widget, 'read_only', False) {lead}
This isn't elegant but suffices for contrib.auth's
ReadOnlyPasswordHashWidget.

## InlineAdminFormSet {doc}

    A wrapper around an inline formset for use in the admin system.
    

## InlineAdminForm {doc}

    A wrapper around an inline form for use in the admin system.
    

## InlineAdminForm.needs_explicit_pk_field#return {lead~1}
Auto fields are editable, so check for auto or non-editable pk.

## InlineAdminForm.needs_explicit_pk_field#return {lead~2}
Also search any parents for an auto field. (The pk info is
propagated to child models so that does not need to be checked
in parents.)

## AdminErrorList {doc}
Store errors for the form/formsets in an add/change view.
