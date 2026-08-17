---
style: plain
---

## CreateModel {doc}

    Create a model's table.
    

## CreateModel.__init__#call:_check_for_duplicates~1 {lead}
Sanity-check that there are no duplicated field names, bases, or
manager names

## CreateModel.references_model#assign:models_to_check {lead}
Check we didn't inherit from the model

## CreateModel.references_model#for:fname, field in self.fields {lead}
Check we have no FKs/M2Ms with it

## CreateModel.references_model#for:model in models_to_check {lead}
Now go over all the models and check against them

## CreateModel.model_to_key {doc}

        Take either a model class or an "app_label.ModelName" string
        and return (app_label, object_name).
        

## CreateModel.reduce#if:isinstance(operation, DeleteModel) and self.name_lower == operation.name_lower and not self.options.get("proxy", False)/elif:isinstance(operation, FieldOperation) and self.name_lower == operation.model_name_lower/if:isinstance(operation, AddField)/if:hasattr(operation.field, "remote_field") and operation.field.remote_field {lead}
Don't allow optimizations of FKs through models they reference

## CreateModel.reduce#if:isinstance(operation, DeleteModel) and self.name_lower == operation.name_lower and not self.options.get("proxy", False)/elif:isinstance(operation, FieldOperation) and self.name_lower == operation.model_name_lower/if:isinstance(operation, AddField)/if:hasattr(operation.field, "remote_field") and operation.field.remote_field/for:between in in_between/assign:app_label, object_name {lead}
Check that it doesn't point to the model

## CreateModel.reduce#if:isinstance(operation, DeleteModel) and self.name_lower == operation.name_lower and not self.options.get("proxy", False)/elif:isinstance(operation, FieldOperation) and self.name_lower == operation.model_name_lower/if:isinstance(operation, AddField)/if:hasattr(operation.field, "remote_field") and operation.field.remote_field/for:between in in_between/if:getattr(operation.field.remote_field, "through", None) {lead}
Check that it's not through the model

## DeleteModel {doc}

    Drops a model's table.
    

## RenameModel {doc}

    Renames a model.
    

## RenameModel.state_forwards#assign:reset_apps {lead}
In cases where state doesn't have rendered apps, prevent subsequent
reload_model() calls from rendering models for performance
reasons. This method should be refactored to avoid relying on
state.apps (#27310).

## RenameModel.state_forwards#assign:all_related_objects {lead}
Get all of the related objects we need to repoint

## RenameModel.state_forwards#assign:state.models[app_label, self.new_name_lower] {lead}
Rename the model

## RenameModel.state_forwards#for:related_object in all_related_objects {lead}
Repoint the FKs and M2Ms pointing to us

## RenameModel.state_forwards#for:related_object in all_related_objects/if:related_object.model is not model/continue {lead}
The model being renamed does not participate in this relation
directly. Rather, a superclass does.

## RenameModel.state_forwards#for:related_object in all_related_objects/if:related_object.related_model == model {lead}
Use the new related key for self referential related objects.

## RenameModel.state_forwards#assign:related_models {lead}
Repoint M2Ms with through pointing to us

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

    Renames a model's table
    

## AlterModelTable.database_forwards#if:self.allow_migrate_model(schema_editor.connection.alias, new_model)/for:(old_field, new_field) in zip(old_model._meta.local_many_to_many, new_model._meta.local_many_to_many) {lead}
Rename M2M fields whose name is based on this model's db_table

## AlterUniqueTogether {doc}

    Changes the value of unique_together to the target one.
    Input value of unique_together must be a set of tuples.
    

## AlterIndexTogether {doc}

    Changes the value of index_together to the target one.
    Input value of index_together must be a set of tuples.
    

## AlterOrderWithRespectTo {doc}

    Represents a change with the order_with_respect_to option.
    

## AlterOrderWithRespectTo.database_forwards#if:self.allow_migrate_model(schema_editor.connection.alias, to_model)/if:from_model._meta.order_with_respect_to and not to_model._meta.order_with_respect_to {lead}
Remove a field if we need to

## AlterOrderWithRespectTo.database_forwards#if:self.allow_migrate_model(schema_editor.connection.alias, to_model)/if:from_model._meta.order_with_respect_to and not to_model._meta.order_with_respect_to/elif:to_model._meta.order_with_respect_to and not from_model._meta.order_with_respect_to {lead}
Add a field if we need to (altering the column is untouched as
it's likely a rename)

## AlterModelOptions {doc}

    Sets new model options that don't directly affect the database schema
    (like verbose_name, permissions, ordering). Python code in migrations
    may still need them.
    

## AlterModelOptions.ALTER_OPTION_KEYS {lead}
Model options we want to compare and preserve in an AlterModelOptions op

## AlterModelManagers {doc}

    Alters the model's managers
    

## AddIndex {doc}

    Add an index on a model.
    

## RemoveIndex {doc}

    Remove an index from a model.
    
