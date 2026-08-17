---
style: plain
---

## DatabaseSchemaEditor.__enter__#if:not self.connection.disable_constraint_checking() {lead}
Some SQLite schema alterations need foreign key constraints to be
disabled. Enforce it here for the duration of the schema edition.

## DatabaseSchemaEditor.quote_value#try {lead}
The backend "mostly works" without this function and there are use
cases for compiling Python without the sqlite3 libraries (e.g.
security hardening).

## DatabaseSchemaEditor.quote_value#if:isinstance(value, bool) {lead}
Manual emulation of SQLite parameter quoting

## DatabaseSchemaEditor.quote_value#if:isinstance(value, bool)/elif:isinstance(value, (bytes, bytearray, memoryview))/return {lead}
Bytes are only allowed for BLOB fields, encoded as string
literals containing hexadecimal data and preceded by a single "X"
character.

## DatabaseSchemaEditor._is_referenced_by_fk_constraint {doc}

        Return whether or not the provided table name is referenced by another
        one. If `column_name` is specified, only references pointing to that
        column are considered. If `ignore_self` is True, self-referential
        constraints are ignored.
        

## DatabaseSchemaEditor.alter_field#if:new_field.name != old_field_name and not self.connection.features.supports_atomic_references_rename and self._is_referenced_by_fk_constraint(table_name, old_column_name, ignore_self=True)/with:atomic(self.connection.alias)/with:self.connection.cursor() {lead}
Follow SQLite's documented procedure for performing changes
that don't affect the on-disk content.
https://sqlite.org/lang_altertable.html#otheralter

## DatabaseSchemaEditor.alter_field#if:new_field.name != old_field_name and not self.connection.features.supports_atomic_references_rename and self._is_referenced_by_fk_constraint(table_name, old_column_name, ignore_self=True)/with:atomic(self.connection.alias)/with:self.connection.cursor()/call:cursor.execute~5 {lead}
The integrity check will raise an exception and rollback
the transaction if the sqlite_master updates corrupt the
database.

## DatabaseSchemaEditor.alter_field#if:new_field.name != old_field_name and not self.connection.features.supports_atomic_references_rename and self._is_referenced_by_fk_constraint(table_name, old_column_name, ignore_self=True)/with:self.connection.cursor() {lead}
Perform a VACUUM to refresh the database representation from
the sqlite_master table.

## DatabaseSchemaEditor._remake_table {doc}

        Shortcut to transform a model from old_model into new_model

        This follows the correct procedure to perform non-rename or column
        addition operations based on SQLite's documentation

        https://www.sqlite.org/lang_altertable.html#caution

        The essential steps are:
          1. Create a table with the updated definition called "new__app_model"
          2. Copy the data from the existing "app_model" table to the new table
          3. Drop the "app_model" table
          4. Rename the "new__app_model" table to "app_model"
          5. Restore any index of the previous "app_model" table.
        

## DatabaseSchemaEditor._remake_table.is_self_referential {lead}
Self-referential fields must be recreated rather than copied from
the old model to ensure their remote_field.field_name doesn't refer
to an altered field.

## DatabaseSchemaEditor._remake_table#assign:body {lead}
Work out the new fields dict / mapping

## DatabaseSchemaEditor._remake_table#assign:mapping {lead}
Since mapping might mix column names and default values,
its values must be already quoted.

## DatabaseSchemaEditor._remake_table#assign:rename_mapping {lead}
This maps field names (not columns) for things like unique_together

## DatabaseSchemaEditor._remake_table#assign:restore_pk_field {lead}
If any of the new or altered fields is introducing a new PK,
remove the old one

## DatabaseSchemaEditor._remake_table#if:create_field {lead}
Add in any created fields

## DatabaseSchemaEditor._remake_table#if:create_field/if:not create_field.many_to_many and create_field.concrete {lead}
Choose a default and insert it into the copy map

## DatabaseSchemaEditor._remake_table#if:alter_field {lead}
Add in any altered fields

## DatabaseSchemaEditor._remake_table#if:delete_field~1 {lead}
Remove any deleted fields

## DatabaseSchemaEditor._remake_table#if:delete_field~1/if:delete_field.many_to_many and delete_field.remote_field.through._meta.auto_created {lead}
Remove any implicit M2M tables

## DatabaseSchemaEditor._remake_table#assign:apps {lead}
Work inside a new app registry

## DatabaseSchemaEditor._remake_table#assign:unique_together {lead}
Work out the new value of unique_together, taking renames into
account

## DatabaseSchemaEditor._remake_table#assign:index_together {lead}
Work out the new value for index_together, taking renames into
account

## DatabaseSchemaEditor._remake_table#assign:body_copy~1 {lead}
Provide isolated instances of the fields to the new model body so
that the existing model's internals aren't interfered with when
the dummy model is constructed.

## DatabaseSchemaEditor._remake_table#assign:meta_contents~1 {lead}
Construct a new model with the new fields to allow self referential
primary key to resolve to. This model won't ever be materialized as a
table and solely exists for foreign key reference resolution purposes.
This wouldn't be required if the schema editor was operating on model
states instead of rendered models.

## DatabaseSchemaEditor._remake_table#assign:body_copy~2 {lead}
Construct a model with a renamed table name.

## DatabaseSchemaEditor._remake_table#call:self.create_model {lead}
Create a new table with the updated schema.

## DatabaseSchemaEditor._remake_table#call:self.execute {lead}
Copy data from the old table into the new table

## DatabaseSchemaEditor._remake_table#call:self.delete_model {lead}
Delete the old table to make way for the new

## DatabaseSchemaEditor._remake_table#call:self.alter_db_table {lead}
Rename the new table to take way for the old

## DatabaseSchemaEditor._remake_table#for:sql in self.deferred_sql {lead}
Run deferred SQL on correct table

## DatabaseSchemaEditor._remake_table#if:restore_pk_field {lead}
Fix any PK-removed field

## DatabaseSchemaEditor.delete_model#if:handle_autom2m/else/call:self.execute {lead}
Delete the table (and only that)

## DatabaseSchemaEditor.delete_model#if:handle_autom2m/else/for:sql in list(self.deferred_sql) {lead}
Remove all deferred statements referencing the deleted table.

## DatabaseSchemaEditor.add_field {doc}

        Create a field on a model. Usually involves adding a column, but may
        involve adding a table instead (for M2M fields).
        

## DatabaseSchemaEditor.add_field#if:field.many_to_many and field.remote_field.through._meta.auto_created {lead}
Special-case implicit M2M tables

## DatabaseSchemaEditor.remove_field {doc}

        Remove a field from a model. Usually involves deleting a column,
        but for M2Ms may involve deleting a table.
        

## DatabaseSchemaEditor.remove_field#if:field.many_to_many {lead}
M2M fields are a special case

## DatabaseSchemaEditor.remove_field#if:field.many_to_many/if:field.remote_field.through._meta.auto_created {lead}
For implicit M2M tables, delete the auto-created table

## DatabaseSchemaEditor.remove_field#if:field.many_to_many/if:field.remote_field.through._meta.auto_created {post}
For explicit "through" M2M fields, do nothing

## DatabaseSchemaEditor.remove_field#if:field.many_to_many/else {lead}
For everything else, remake.

## DatabaseSchemaEditor.remove_field#if:field.many_to_many/else/if:field.db_parameters(connection=self.connection)['type'] is None {lead}
It might not actually have a column behind it

## DatabaseSchemaEditor._alter_field {doc}
Perform a "physical" (non-ManyToMany) field update.

## DatabaseSchemaEditor._alter_field#if:self.connection.features.can_alter_table_rename_column and old_field.column != new_field.column and self.column_sql(model, old_field) == self.column_sql(model, new_field) and not (old_field.remote_field and old_field.db_constraint or new_field.remote_field and new_field.db_constraint) {lead}
Use "ALTER TABLE ... RENAME COLUMN" if only the column name
changed and there aren't any constraints.

## DatabaseSchemaEditor._alter_field#call:self._remake_table {lead}
Alter by remaking table

## DatabaseSchemaEditor._alter_field#if:new_field.unique and old_type != new_type {lead}
Rebuild tables with FKs pointing to this field.

## DatabaseSchemaEditor._alter_field#if:new_field.unique and old_type != new_type/for:remote_field in opts.related_objects/if:remote_field.related_model == model {lead}
Ignore self-relationship since the table was already rebuilt.

## DatabaseSchemaEditor._alter_field#if:new_field.unique and old_type != new_type/if:new_field.primary_key/for:many_to_many in opts.many_to_many/if:many_to_many.related_model == model {lead}
Ignore self-relationship since the table was already rebuilt.

## DatabaseSchemaEditor._alter_many_to_many {doc}
Alter M2Ms to repoint their to= endpoints.

## DatabaseSchemaEditor._alter_many_to_many#if:old_field.remote_field.through._meta.db_table == new_field.remote_field.through._meta.db_table/call:self._remake_table {lead}
The field name didn't change, but some options did; we have to propagate this altering.

## DatabaseSchemaEditor._alter_many_to_many#if:old_field.remote_field.through._meta.db_table == new_field.remote_field.through._meta.db_table/call:self._remake_table/arg:alter_field/item:old_field.remote_field.through._meta.get_field(old_field.m2m_reverse_field_name()) {lead}
We need the field that points to the target model, so we can tell alter_field to change it -
this is m2m_reverse_field_name() (as opposed to m2m_field_name, which points to our model)

## DatabaseSchemaEditor._alter_many_to_many#call:self.create_model {lead}
Make a new through table

## DatabaseSchemaEditor._alter_many_to_many#call:self.execute {lead}
Copy the data across

## DatabaseSchemaEditor._alter_many_to_many#call:self.delete_model {lead}
Delete the old through table
