---
style: plain
---

## prepopulated_fields_js {doc}

    Creates a list of prepopulated_fields that should render Javascript for
    the prepopulated fields for both the admin form and inlines.
    

## submit_row {doc}

    Displays the row of buttons for delete and save.
    

## cell_count {doc}
Returns the number of cells used in a tabular inline

## cell_count#assign:count {trail}
Hidden cell with hidden 'id' field

## cell_count#for:fieldset in inline_admin_form/for:line in fieldset {lead}
Loop through all the fields (one per cell)

## cell_count#if:inline_admin_form.formset.can_delete/assign:count {lead}
Delete checkbox
