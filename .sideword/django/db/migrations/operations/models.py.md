---
style: plain
---

## CreateModel {doc}
Create a model's table.

## CreateModel.__init__#call:_check_for_duplicates~1 {lead}
Sanity-check that there are no duplicated field names, bases, or
manager names

## CreateModel.references_model#assign:reference_model_tuple {lead}
Check we didn't inherit from the model

## CreateModel.references_model#for:_name, field in self.fields {lead}
Check we have no FKs/M2Ms with it

## DeleteModel {doc}
Drop a model's table.

## DeleteModel.references_model#return {lead}
The deleted model could be referencing the specified model through
related fields.

## RenameModel {doc}
Rename a model.

## RenameModel.database_forwards#if:self.allow_migrate_model(schema_editor.connection.alias, new_model)/call:schema_editor.alter_db_table {lead}
Move the main table

## RenameModel.database_forwards#if:self.allow_migrate_model(schema_editor.connection.alias, new_model)/for:related_object in old_model._meta.related_objects {lead}
Alter the fields pointing to us

## RenameModel.database_forwards#if:self.allow_migrate_model(schema_editor.connection.alias, new_model)/assign:fields {lead}
Rename M2M fields whose name is based on this model's name.

## RenameModel.database_forwards#if:self.allow_migrate_model(schema_editor.connection.alias, new_model)/for:(old_field, new_field) in fields/if:new_field.model == new_field.related_model or not new_field.remote_field.through._meta.auto_created {lead}
Skip self-referential fields as these are renamed above.

## RenameModel.database_forwards#if:self.allow_migrate_model(schema_editor.connection.alias, new_model)/for:(old_field, new_field) in fields/assign:old_m2m_model {lead}
Rename the M2M table that's based on this model's name.

## RenameModel.database_forwards#if:self.allow_migrate_model(schema_editor.connection.alias, new_model)/for:(old_field, new_field) in fields/call:schema_editor.alter_field {lead}
Rename the column in the M2M table that's based on this
model's name.

## RenameModel.reduce#return {lead}
Skip `ModelOperation.reduce` as we want to run `references_model`
against self.new_name.

## AlterModelTable {doc}
Rename a model's table.

## AlterModelTable.database_forwards#if:self.allow_migrate_model(schema_editor.connection.alias, new_model)/for:(old_field, new_field) in zip(old_model._meta.local_many_to_many, new_model._meta.local_many_to_many) {lead}
Rename M2M fields whose name is based on this model's db_table

## AlterUniqueTogether {doc}

    Change the value of unique_together to the target one.
    Input value of unique_together must be a set of tuples.
    

## AlterIndexTogether {doc}

    Change the value of index_together to the target one.
    Input value of index_together must be a set of tuples.
    

## AlterOrderWithRespectTo {doc}
Represent a change with the order_with_respect_to option.

## AlterOrderWithRespectTo.database_forwards#if:self.allow_migrate_model(schema_editor.connection.alias, to_model)/if:from_model._meta.order_with_respect_to and not to_model._meta.order_with_respect_to {lead}
Remove a field if we need to

## AlterOrderWithRespectTo.database_forwards#if:self.allow_migrate_model(schema_editor.connection.alias, to_model)/if:from_model._meta.order_with_respect_to and not to_model._meta.order_with_respect_to/elif:to_model._meta.order_with_respect_to and not from_model._meta.order_with_respect_to {lead}
Add a field if we need to (altering the column is untouched as
it's likely a rename)

## AlterModelOptions {doc}

    Set new model options that don't directly affect the database schema
    (like verbose_name, permissions, ordering). Python code in migrations
    may still need them.
    

## AlterModelOptions.ALTER_OPTION_KEYS {lead}
Model options we want to compare and preserve in an AlterModelOptions op

## AlterModelManagers {doc}
Alter the model's managers.

## AddIndex {doc}
Add an index on a model.

## RemoveIndex {doc}
Remove an index from a model.
