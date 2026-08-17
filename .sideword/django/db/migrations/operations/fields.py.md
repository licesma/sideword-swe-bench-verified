---
style: plain
---

## FieldOperation.references_field#if:model_name_lower == self.model_name_lower {lead}
Check if this operation locally references the field.

## FieldOperation.references_field#if:self.field is None {lead}
Check if this operation remotely references the field.

## AddField {doc}
Add a field to a model.

## RemoveField {doc}
Remove a field from a model.

## AlterField {doc}

    Alter a field's database column (e.g. null, max_length) to the provided
    new field.
    

## RenameField {doc}
Rename a field on the model. Might affect db_column too.

## RenameField.reduce#return {lead}
Skip `FieldOperation.reduce` as we want to run `references_field`
against self.old_name and self.new_name.
