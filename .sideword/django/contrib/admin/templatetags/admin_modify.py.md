---
style: plain
---

## prepopulated_fields_js {doc}

    Create a list of prepopulated_fields that should render JavaScript for
    the prepopulated fields for both the admin form and inlines.
    

## submit_row {doc}

    Display the row of buttons for delete and save.
    

## change_form_object_tools_tag {doc}
Display the row of change form object tools.

## cell_count {doc}
Return the number of cells used in a tabular inline.

## cell_count#assign:count {trail}
Hidden cell with hidden 'id' field

## cell_count#for:fieldset in inline_admin_form/for:line in fieldset {lead}
Loop through all the fields (one per cell)

## cell_count#if:inline_admin_form.formset.can_delete/assign:count {lead}
Delete checkbox
