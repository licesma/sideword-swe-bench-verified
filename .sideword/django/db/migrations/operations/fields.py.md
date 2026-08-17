---
style: plain
---

## AddField {doc}

    Adds a field to a model.
    

## AddField.state_forwards#if:not self.preserve_default {lead}
If preserve default is off, don't use the default for future state

## RemoveField {doc}

    Removes a field from a model.
    

## AlterField {doc}

    Alters a field's database column (e.g. null, max_length) to the provided new field
    

## RenameField {doc}

    Renames a field on the model. Might affect db_column too.
    

## RenameField.state_forwards#assign:state.models[app_label, self.model_name_lower].fields {lead}
Rename the field

## RenameField.state_forwards#assign:options {lead}
Fix index/unique_together to refer to the new field

## RenameField.reduce#return {lead}
Skip `FieldOperation.reduce` as we want to run `references_field`
against self.new_name.
